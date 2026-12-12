"""Crea sound/ del short de la Tierra y la mezcla (voz + música + efectos, -15 LUFS).
Copia el motor de sonido de la skill y cambia tiempos, secciones, stingers y efectos.
Uso: python3 make_sound.py"""
import os, shutil, subprocess, sys
from beats import beats, word_time, ROOT, HERE

SRC = os.path.join(ROOT, "_kit", "motor_sonido")
TOTAL = 1832                      # cuadros del render (61,05 s a 30 fps)
B = beats()
NIGHT = round(word_time("seis", 2) - 0.05, 2)
T = {k: round(word_time(*k) if isinstance(k, tuple) else word_time(k), 2)
     for k in ["tornado", "disparados", "continente", "gravedad", ("más", 2), "año", "noche", "moverte", ("setenta", 2)]}


def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]


dst = os.path.join(HERE, "sound")
os.makedirs(dst, exist_ok=True)
for f in ("dsp.py", "instruments.py", "sfx_gen.py", "sound.py"):
    shutil.copy(os.path.join(SRC, f), dst)
p = os.path.join(dst, "sound.py")
s = open(p, encoding="utf-8").read()
s = s.replace("FPS, TOTAL = 30, 1890", f"FPS, TOTAL = 30, {TOTAL}")
s = between(s, "SHOT_T = [", "fr = lambda", f"B = {B}\nSHOT_T = B\nSHOT_A = [round(t * 30) for t in SHOT_T]\nTW = {T!r}\n")
i = s.index("SECT = ["); j = s.index("]\n", i) + 1
s = s[:i] + f"""SECT = [
    (0.0, B[2], "hook"), (B[2], B[4], "bounce"), (B[4], B[5], "deadpan"), (B[5], B[8], "arcade"),
    (B[8], B[9], "warm"), (B[9], B[12], "bounce2"), (B[12], {NIGHT}, "warm"), ({NIGHT}, B[13], "night"),
    (B[13], B[14], "bounce"), (B[14], 99.0, "warm"),
]""" + s[j:]
s = between(s, "    # stingers", "    ir = make_ir", """    # stingers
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
""")
sfx = """def sfx():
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
    beach(B[12], {NIGHT})
    add({NIGHT}, G.crickets(B[13] - {NIGHT}, r), -22, 0, "night crickets")
    add({NIGHT}, slide(r, 500, 200, 0.6, 0.4), -16, 0, "lights out")
    # 13 vuelta al cuadro 0
    beach(B[13], B[14] + 3.9)
    add(TW[("setenta", 2)], G.whoosh(0.9, r, peak=0.3, f_lo=300, f_hi=3000, tail=0.3), -14, 0.3, "1670 whoosh")
    add(TW["moverte"] + 0.3, pop(r, 1100, 0.1, 0.5), -14, 0, "stands still")
    # 14 remate
    add(B[14] + 0.05, thud(r, 60, 0.4, 0.9), -10, 0, "wait what hit")
    add(B[14] + 0.1, boing(r, 220, 0.5, 0.6), -13, 0, "shocked boing")
    add(B[14] + 2.6, ding(r, 2093, 0.4, 0.8), -15, 0.2, "button")
    return out[:, :N], cues


""".replace("{NIGHT}", str(NIGHT))
s = between(s, "def sfx():", "# ------------------------------------------------------------------ mix", sfx)
open(p, "w", encoding="utf-8").write(s)
res = subprocess.run([sys.executable, "sound.py"], cwd=dst, capture_output=True, text=True)
print(res.stdout.strip() if res.returncode == 0 else res.stderr[-2500:])
