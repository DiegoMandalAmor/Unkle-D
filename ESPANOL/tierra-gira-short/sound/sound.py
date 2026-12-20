# Motor de sonido original (musica y efectos sintetizados en codigo, sin derechos de terceros). Se adapta por short: SHOT_T, SECT, stingers y sfx().
# music box + vibes + soft pad + brushes), synthesized SFX timed to the picture (story.ts frames / words.json), and the
# final mix: voice unchanged, music ducked under speech (+3 dB house standard), SFX -6 dB, master -15 LUFS / -1 dBTP.
# Usage: python sound.py  (writes mix.wav, music.wav, sfx.wav, cues.md next to this file)
import json, os, sys
import numpy as np
from dsp import (SR, ns, tt, rng, lp, hp, bp, peq, colored, fades, place, pan, st, make_ir, convolve_st, integrated,
                 true_peak, read_wav, write_wav, dbg, phase, modal)
import instruments as I
import sfx_gen as G

HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = os.path.join(HERE, "..", "voice", "voice_sr.wav")
WORDS = os.path.join(HERE, "..", "voice", "words_raw.json")
FPS, TOTAL = 30, 1832
DUR = TOTAL / FPS
N = ns(DUR)
F = I.m2f

# ------------------------------------------------------------------ picture timeline (mirrors story.ts)
B = [0.0, 4.2, 8.2, 11.88, 14.86, 18.36, 23.44, 26.64, 31.46, 37.04, 40.76, 42.98, 46.84, 50.26, 57.15]
SHOT_T = B
SHOT_A = [round(t * 30) for t in SHOT_T]
TW = {'tornado': 21.66, 'disparados': 25.52, 'continente': 35.28, 'gravedad': 39.36, ('más', 2): 42.2, 'año': 46.2, 'noche': 49.66, 'moverte': 56.34, ('setenta', 2): 54.1}
fr = lambda f: f / FPS


# ------------------------------------------------------------------ music
BPM = 96
Q = 60 / BPM            # 0.625 s
BAR = 4 * Q             # 2.5 s -> 35.2 bars
# chord per bar (F major, quirky lullaby turns); night sections lean to Dm / Bbmaj7
CH = {
    "F": [53, 57, 60], "C": [48, 52, 55], "Dm": [50, 53, 57], "Bb": [46, 50, 53], "Gm": [55, 58, 62], "C7": [48, 52, 58],
    "Am": [57, 60, 64], "Bbm": [46, 49, 53], "A7": [45, 49, 55], "Fmaj7": [53, 57, 60, 64], "Bbmaj7": [46, 50, 53, 57],
}
PROG = ["F", "C", "Dm", "Bb", "F", "C", "Bb", "C7"]
NIGHT = ["Dm", "Bbmaj7", "F", "C", "Dm", "Bbmaj7", "Gm", "A7"]
# sections: (start s, end s, mode)
SECT = [
    (0.0, B[2], "hook"), (B[2], B[4], "bounce"), (B[4], B[5], "deadpan"), (B[5], B[8], "arcade"),
    (B[8], B[9], "warm"), (B[9], B[12], "bounce2"), (B[12], 48.87, "warm"), (48.87, B[13], "night"),
    (B[13], B[14], "bounce"), (B[14], 99.0, "warm"),
]
# melody motif (beat offset, length beats, scale degree index in F major, octave shift); our own tune
SCALE = [0, 2, 4, 5, 7, 9, 11]
MOTIF_A = [(0, .5, 4, 0), (.5, .5, 2, 0), (1, 1, 0, 0), (2, .5, 1, 0), (2.5, .5, 2, 0), (3, 1, 4, 0)]
MOTIF_B = [(0, .5, 5, 0), (.5, .5, 4, 0), (1, .5, 2, 0), (1.5, .5, 4, 0), (2, 1.5, 0, 1), (3.5, .5, 6, 0)]
MOTIF_C = [(0, 1, 2, 0), (1, .5, 1, 0), (1.5, .5, 0, 0), (2, 2, 4, -1)]


def deg(d, octv=0, root=65):
    o, i = divmod(d, 7)
    return root + 12 * (o + octv) + SCALE[i]


def mode_at(t):
    for a, b, m in SECT:
        if a <= t < b:
            return m
    return "night_end"


def music():
    r = rng(7)
    out = np.zeros((2, N + ns(4)))
    nb = int(np.ceil(DUR / BAR)) + 1
    for b in range(nb):
        t0 = b * BAR
        if t0 >= DUR:
            break
        m = mode_at(t0 + 0.01)
        night = m in ("night", "night_end")
        ch = (NIGHT if night else PROG)[b % 8]
        notes = CH[ch]
        # pad (always, quieter by day)
        pv = {"night": 0.26, "night_end": 0.26, "warm": 0.3, "drowsy": 0.24}.get(m, 0.12)
        if m not in ("deadpan", "stabs"):
            place(out, I.pad([F(n) for n in notes], BAR * 0.98, vel=pv, r=r, att=0.4, rel=0.6, warm=700 if night else 1100), t0)
        for k in range(4):
            tb = t0 + k * Q
            if tb >= DUR:
                break
            mk = mode_at(tb)
            if mk in ("deadpan",):
                continue
            # pizzicato bass on 1 and 3, chord pluck on 2 and 4 (bouncy modes)
            if mk in ("hook", "bounce", "bounce2", "arcade", "warm"):
                if k % 2 == 0:
                    bn = notes[0] - 12 if k == 0 else notes[0] - 5
                    place(out, pan(I.pluck(F(bn), vel=0.55, r=r, dur=0.8, bright=0.35), -0.15), tb)
                else:
                    for j, n in enumerate(notes[:3]):
                        place(out, pan(I.pluck(F(n + 12), vel=0.22, r=r, dur=0.4, bright=0.6), 0.25), tb + 0.008 * j)
                if mk in ("bounce", "bounce2", "arcade"):
                    place(out, pan(I.brush(0.35 if k % 2 else 0.2, r), 0.1), tb)
                    place(out, pan(I.brush(0.12, r), 0.1), tb + Q / 2)
            if mk == "drowsy" and k == 0:
                place(out, pan(I.pluck(F(notes[0] - 12), vel=0.4, r=r, dur=1.4, bright=0.2), -0.1), tb)
            if mk in ("night", "night_end") and k in (0, 2):
                place(out, pan(I.pluck(F(notes[0] - 12), vel=0.35, r=r, dur=1.3, bright=0.2), -0.1), tb)
        # melody: music box / glock by mode
        if m in ("deadpan", "stabs"):
            continue
        motif = [MOTIF_A, MOTIF_B, MOTIF_A, MOTIF_C][b % 4]
        inst = I.glock if m in ("arcade", "bounce", "bounce2", "hook") else I.musicbox
        mv = 0.38 if inst is I.glock else 0.5
        if m == "drowsy":
            mv *= 0.6
        for (ob, ln, dg, oc) in motif:
            tn = t0 + ob * Q
            if tn >= DUR or mode_at(tn) in ("deadpan", "stabs"):
                continue
            n = deg(dg, oc + (1 if inst is I.glock else 1))
            if night and dg == 2:
                n -= 1  # minor colour (Ab over Dm/Bb) at night
            place(out, pan(inst(F(n), vel=mv, r=r, dur=1.4 if inst is I.musicbox else 1.2), 0.3 * np.sin(b + ob)), tn)
        if m in ("warm", "night", "night_end"):
            # vibes counter-line on beat 3
            place(out, pan(I.vibes(F(notes[1] + 12), vel=0.22, r=r, dur=1.8), -0.3), t0 + 2 * Q)
    # stingers
    def rise(t, ns_, v=0.42):
        for i, n in enumerate(ns_):
            place(out, pan(I.glock(F(n), vel=v, r=r, dur=1.0), -0.3 + 0.15 * i), t + i * 0.06)
    def low(t, ns_, v=0.65):
        for n in ns_:
            place(out, pan(I.pluck(F(n), vel=v, r=r, dur=0.7, bright=0.5), 0), t)
    rise(B[1] + 0.1, [72, 76, 79, 84])               # sales volando
    rise(B[3] + 0.06, [84, 79, 76, 72], 0.35)        # pero el suelo va contigo
    low(B[4] + 0.1, [36, 43, 48])                    # el planeta frena
    low(TW["tornado"], [38, 45, 50])                 # peor tornado
    rise(TW["continente"], [72, 77, 81, 84])         # continente gigante
    rise(TW[("más", 2)], [77, 81, 84])                    # pesarías más
    low(B[11] + 0.1, [36, 43, 48])                   # lo peor es el reloj
    low(TW["noche"], [41, 48, 53])                   # seis meses de noche
    rise(TW[("setenta", 2)], [72, 76, 79, 84, 88])   # 1.670 km/h
    rise(B[14] + 0.1, [72, 76, 79, 84, 88, 91])      # ¡¿ESPERA... QUÉ?!
    ir = make_ir(1.6, 3, hf=0.6)
    wet = convolve_st(out, ir)[:, :out.shape[1]]
    y = out + 0.22 * wet
    t = np.arange(y.shape[1]) / SR
    g = np.clip((DUR - t) / 0.35, 0, 1)
    return (y * g[None, :])[:, :N]


# ------------------------------------------------------------------ SFX
def thud(r, f=70, dur=0.35, k=1.0):
    t = tt(dur)
    body = np.exp(-t / 0.07) * np.sin(phase(f * (1 + 0.5 * np.exp(-t / 0.015))))
    nz = lp(r.standard_normal(len(t)), 900) * np.exp(-t / 0.02) * 0.6
    return fades((body + nz) * k, 0.0, 0.05)


def pop(r, f=900, dur=0.12, k=0.6):
    t = tt(dur)
    y = np.sin(phase(f * (1 + 1.2 * np.exp(-t / 0.012)))) * np.exp(-t / 0.03)
    return fades(y * k, 0.0005, 0.02)


def boing(r, f0=180, dur=0.55, k=0.6):
    t = tt(dur)
    f = f0 * (1 + 0.35 * np.sin(2 * np.pi * 9 * t) * np.exp(-t / 0.25)) * (1 + 0.6 * np.exp(-t / 0.05))
    return fades(np.sin(phase(f)) * np.exp(-t / 0.2) * k, 0.001, 0.05)


def slide(r, f0, f1, dur, k=0.5):
    t = tt(dur)
    f = f0 * (f1 / f0) ** (t / dur)
    y = np.sin(phase(f)) + 0.3 * np.sin(phase(2 * f))
    return fades(y * np.sin(np.pi * t / dur) ** 0.6 * k, 0.005, 0.05)


def ding(r, f=1760, k=0.5, dur=1.2):
    return I.glock(f, vel=k, r=r, dur=dur)


def tick(r, k=0.25):
    t = tt(0.05)
    return modal(0.05, [(3200, 1.0, 0.006), (5100, 0.5, 0.004)], r) * k


def engine(r, dur, f=38, k=1.0, door=None):
    """diesel rumble: pulsed low harmonics + filtered noise; door = (t_pass, v m/s, d0 m) for a doppler pass-by"""
    n = ns(dur)
    t = np.arange(n) / SR
    if door:
        tp, v, d0 = door
        dist = np.sqrt(d0 ** 2 + (v * (t - tp)) ** 2)
        vr = v * v * (t - tp) / np.maximum(dist, 0.1)
        dop = 343 / (343 + vr)
        amp = 1 / np.maximum(dist, 1.5) * 6
    else:
        dop, amp = np.ones(n), np.ones(n)
    ph = phase(f * dop)
    y = sum((1 / h) * np.sin(h * ph) for h in range(1, 9)) * (0.6 + 0.4 * np.sin(phase(f / 2 * dop)) ** 2)
    nz = bp(r.standard_normal(n), 60, 900, 1) * 0.35
    return fades((lp(y, 600) + nz) * amp * k, 0.2, 0.3)


def paper(r, k=0.35):
    t = tt(0.25)
    nz = bp(r.standard_normal(len(t)), 1500, 8000, 1)
    e = np.exp(-t / 0.06) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 40 * t)))
    return nz * e * k


def snore(r, dur=1.4, k=0.4, base=95):
    t = tt(dur)
    f = base * (1 + 0.1 * np.sin(np.pi * t / dur))
    y = lp(np.sign(np.sin(phase(f))) * 0.4 + r.standard_normal(len(t)) * 0.5, 700)
    return fades(y * np.sin(np.pi * t / dur) ** 1.5 * k, 0.02, 0.1)


def sfx():
    r = rng(31)
    out = np.zeros((2, N + ns(3)))
    cues = []

    def add(t, x, g_db=0.0, p=0.0, what=""):
        x = np.asarray(x)
        place(out, x if x.ndim == 2 else pan(x, p), t, dbg(g_db))
        cues.append((t, what, g_db))

    def beach(a, b, birds=True):
        add(a, G.water_bed(b - a, r, close=0.5), -24, 0, "waves")
        if birds:
            add(a, G.bird_chirps(b - a, r, density=0.3), -26, 0.2, "beach birds")

    for t in SHOT_T[1:]:
        add(t - 0.22, G.whoosh(0.6, r, peak=0.22, f_lo=300, f_hi=2600, tail=0.2), -16, 0.0, "shot whoosh")
    # 0 playa tranquila
    beach(0.0, B[1] + 0.3)
    add(0.4, ding(r, 2093, 0.3, 0.8), -20, 0.2, "sun glint")
    # 1 sale volando de lado
    add(B[1] + 0.05, G.whoosh(1.3, r, peak=0.15, f_lo=250, f_hi=3200, tail=0.4), -9, 0.4, "fly sideways")
    add(B[1] + 0.1, G.whoa(r), -12, 0.3, "whoa")
    add(B[1] + 1.1, boing(r, 160, 0.5, 0.6), -14, 0.5, "sneakers stay")
    # 2 espacio: la Tierra gira feliz
    add(B[2] + 0.2, ding(r, 1568, 0.3, 1.0), -20, -0.2, "space twinkle")
    add(B[2] + 0.9, ding(r, 2349, 0.3, 1.0), -22, 0.2, "space twinkle")
    # 3 playa, todo normal
    beach(B[3], B[4] + 0.3)
    add(B[3] + 0.4, pop(r, 1000, 0.1, 0.5), -15, 0, "wave hello")
    # 4 la Tierra frena (derrape)
    add(B[4] + 0.05, slide(r, 1200, 300, 1.1, 0.5), -11, 0, "brake screech")
    add(B[4] + 1.15, thud(r, 60, 0.45, 1.0), -9, 0, "brake stop")
    # 5-6 viento y pueblo
    add(B[5], G.breeze(B[7] - B[5] + 0.3, r, level=1.0, gust=0.35, bright=1600), -14, 0, "hurricane wind")
    add(TW["tornado"], G.whoosh(1.2, r, peak=0.4, f_lo=200, f_hi=1800, tail=0.4), -12, -0.3, "gust")
    add(B[5] + 0.5, G.creak(1.4, r), -20, 0.3, "palm creak")
    add(B[6] + 0.2, G.wood_crack(r), -13, -0.2, "house rips")
    for k in range(4):
        add(B[6] + 0.5 + 0.45 * k, G.whoosh(0.7, r, peak=0.2, f_lo=300, f_hi=2600, tail=0.2), -15, -0.6 + 0.4 * k, "flying stuff")
    add(B[6] + 1.6, G.oof(r, "oof"), -15, 0.3, "neighbour")
    add(TW["disparados"], boing(r, 200, 0.4, 0.5), -15, 0.2, "cow boing")
    # 7 el mar se va
    add(B[7], G.water_bed(2.2, r, close=1.0, slosh_rate=1.5), -16, 0, "sea rushes out")
    add(B[7] + 0.3, slide(r, 600, 150, 1.2, 0.4), -18, 0, "sea drains")
    add(B[7] + 1.6, G.bubbles(0.8, r, 6), -18, 0, "fish gasp")
    add(B[7] + 2.4, pop(r, 900, 0.1, 0.5), -14, 0, "fish blink")
    # 8 espacio: continente gigante
    add(B[8] + 0.2, G.water_bed(2.4, r, close=0.4), -22, 0, "oceans slide")
    add(TW["continente"], thud(r, 55, 0.5, 1.0), -11, 0, "continent")
    # 9 salta y no flota
    beach(B[9], B[10] + 0.2)
    add(TW["gravedad"] - 0.6, boing(r, 180, 0.5, 0.6), -13, 0, "jump")
    add(TW["gravedad"] + 0.2, thud(r, 90, 0.3, 0.8), -13, 0, "lands")
    # 10 báscula
    add(B[10] + 0.25, thud(r, 110, 0.2, 0.6), -15, 0, "steps on scale")
    for k in range(4):
        add(B[10] + 0.5 + 0.12 * k, tick(r, 0.25), -17, 0, "scale needle")
    add(TW[("más", 2)] + 0.1, ding(r, 1760, 0.4, 0.8), -14, 0, "a bit more")
    # 11 espacio: la Tierra suda
    add(B[11] + 0.3, slide(r, 800, 400, 0.4, 0.4), -16, 0, "sweat drop")
    add(B[11] + 1.2, tick(r, 0.3), -14, 0, "clock tick")
    add(B[11] + 1.7, tick(r, 0.3), -14, 0, "clock tock")
    # 12 sol... y noche
    beach(B[12], 48.87)
    add(48.87, G.crickets(B[13] - 48.87, r), -22, 0, "night crickets")
    add(48.87, slide(r, 500, 200, 0.6, 0.4), -16, 0, "lights out")
    # 13 vuelta al cuadro 0
    beach(B[13], B[14] + 3.9)
    add(TW[("setenta", 2)], G.whoosh(0.9, r, peak=0.3, f_lo=300, f_hi=3000, tail=0.3), -14, 0.3, "1670 whoosh")
    add(TW["moverte"] + 0.3, pop(r, 1100, 0.1, 0.5), -14, 0, "stands still")
    # 14 remate
    add(B[14] + 0.05, thud(r, 60, 0.4, 0.9), -10, 0, "wait what hit")
    add(B[14] + 0.1, boing(r, 220, 0.5, 0.6), -13, 0, "shocked boing")
    add(B[14] + 2.6, ding(r, 2093, 0.4, 0.8), -15, 0.2, "button")
    return out[:, :N], cues


# ------------------------------------------------------------------ mix
def speech_env(words):
    t = np.arange(N) / SR
    on = np.zeros(N, bool)
    for w in words:
        a, b = ns(max(0, w["s"] - 0.08)), ns(w["e"] + 0.15)
        on[a:b] = True
    # smooth to a gain curve (attack 70 ms, release 450 ms)
    g = on.astype(float)
    a, rl = np.exp(-1 / (0.07 * SR)), np.exp(-1 / (0.45 * SR))
    y = np.zeros(N)
    v = 0.0
    for i in range(0, N, 48):  # control rate 1 kHz
        x = g[i]
        v = x + (v - x) * (a if x > v else rl) ** 48
        y[i:i + 48] = v
    return y


def main():
    v, sr = read_wav(VOICE)
    assert sr == SR, sr
    v = st(v)
    v = v[:, :N] if v.shape[1] >= N else np.pad(v, ((0, 0), (0, N - v.shape[1])))
    words = json.load(open(WORDS, encoding="utf-8"))
    Lv = integrated(v)
    print(f"voice {Lv:.2f} LUFS")
    m = music()
    s, cues = sfx()
    # music: -16 LU under the voice while speaking, -9 LU in the gaps, then the house +3 dB
    sp = speech_env(words)
    Lm = integrated(m)
    m *= dbg(Lv - 16 - Lm + 3)
    m *= dbg(7 * (1 - sp))[None, :] * 1.0
    # SFX: normalise to -10 LU under the voice, then the house -6 dB
    Ls = integrated(s)
    s *= dbg(Lv - 10 - Ls - 6)
    mix = v + m + s
    G0 = -15.0 - integrated(mix)
    y = mix * dbg(G0)
    # soft limiter at -1 dBTP
    peak = np.max(np.abs(y))
    ceil = dbg(-1.2)
    if peak > ceil:
        env = np.maximum(np.abs(y).max(axis=0), 1e-9)
        gr = np.minimum(1, ceil / env)
        k = ns(0.004)
        from scipy.ndimage import minimum_filter1d, uniform_filter1d
        gr = uniform_filter1d(minimum_filter1d(gr, k * 2), k)
        y = y * gr[None, :]
    print(f"mix {integrated(y):.2f} LUFS, TP {true_peak(y):.2f} dBTP; music {integrated(m * dbg(G0)):.1f}, sfx {integrated(s * dbg(G0)):.1f}, voice {integrated(v * dbg(G0)):.1f}")
    write_wav(os.path.join(HERE, "mix.wav"), y)
    write_wav(os.path.join(HERE, "music.wav"), m * dbg(G0))
    write_wav(os.path.join(HERE, "sfx.wav"), s * dbg(G0))
    with open(os.path.join(HERE, "cues.md"), "w", encoding="utf-8") as fh:
        fh.write("# Sound cues (time s, what, dB)\n\n")
        for t, w, g in sorted(cues):
            fh.write(f"- {t:6.2f} s (f{int(round(t * FPS))}) {w} {g:+.0f} dB\n")
    print("done", len(cues), "cues")


if __name__ == "__main__":
    main()
