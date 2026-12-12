"""Crea la carpeta sound/ de cada idioma (es/en/fr) del short de los mosquitos y la mezcla.
Copia el motor de sonido de Dantzig y cambia los tiempos por los beats de cada voz.
Uso: python make_sound.py es en fr"""
import os, shutil, subprocess, sys
from beats import beats, duration, FOLDER, ROOT

SRC = os.path.join(ROOT, "_kit", "motor_sonido")  # motor de sonido de la skill
PY = sys.executable


def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]


def build(lang):
    b = beats(lang)
    dur = duration(lang)
    dst = os.path.join(ROOT, FOLDER[lang], "sound")
    os.makedirs(dst, exist_ok=True)
    for f in ("dsp.py", "instruments.py", "sfx_gen.py", "sound.py"):
        shutil.copy(os.path.join(SRC, f), dst)
    p = os.path.join(dst, "sound.py")
    s = open(p, encoding="utf-8").read()
    s = s.replace('# Sound for "El estudiante que llego tarde" (Dantzig)', f'# Sound for the mosquito short ({lang})')
    s = s.replace("FPS, TOTAL = 30, 1890", f"FPS, TOTAL = 30, {round(dur * 30)}")
    s = between(s, "SHOT_T = [", "fr = lambda", f"B = {b}\nSHOT_T = B\nSHOT_A = [round(t * 30) for t in SHOT_T]\n")
    i = s.index("SECT = ["); j = s.index("]\n", i) + 1
    s = s[:i] + """SECT = [
    (0.0, B[3], "hook"), (B[3], B[4], "deadpan"), (B[4], B[9], "bounce"), (B[9], B[16], "arcade"),
    (B[16], B[19], "night"), (B[19], B[24], "bounce2"), (B[24], 99.0, "warm"),
]""" + s[j:]
    s = between(s, "    # stingers", "    ir = make_ir", """    # stingers
    def rise(t, ns_, v=0.42):
        for i, n in enumerate(ns_):
            place(out, pan(I.glock(F(n), vel=v, r=r, dur=1.0), -0.3 + 0.15 * i), t + i * 0.06)
    def low(t, ns_, v=0.65):
        for n in ns_:
            place(out, pan(I.pluck(F(n), vel=v, r=r, dur=0.7, bright=0.5), 0), t)
    rise(B[1] + 0.1, [72, 76, 79, 84])              # lives saved
    rise(B[3] + 0.06, [84, 79, 76, 72], 0.35)       # step by step
    low(B[5] + 0.1, [36, 43, 48])                   # deadliest animal
    low(B[7] + 0.1, [38, 45, 50])                   # malaria
    rise(B[11] + 0.1, [77, 81, 84])                 # like bees
    low(B[16] + 0.2, [41, 48, 53])                  # Arctic
    rise(B[19] + 0.06, [72, 76, 79, 84, 88])        # craziest part
    low(B[23] + 0.1, [36, 43, 48])                  # daughters die
    rise(B[24] + 0.1, [72, 76, 79, 84, 88, 91])     # 600.000
""")
    sfx = """def sfx():
    r = rng(29)
    out = np.zeros((2, N + ns(3)))
    cues = []

    def add(t, x, g_db=0.0, p=0.0, what=""):
        x = np.asarray(x)
        place(out, x if x.ndim == 2 else pan(x, p), t, dbg(g_db))
        cues.append((t, what, g_db))

    def buzz(dur, f=640, k=0.35):
        t = tt(dur)
        ph = phase(f * (1 + 0.04 * np.sin(2 * np.pi * 7 * t)) * (1 + 0.02 * np.sin(2 * np.pi * 1.3 * t)))
        y = 0.55 * np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)
        env = np.minimum(1, t / 0.12) * np.minimum(1, (dur - t) / 0.08) * (0.75 + 0.25 * np.sin(2 * np.pi * 2.1 * t))
        return y * env * k

    for t in SHOT_T[1:]:
        add(t - 0.22, G.whoosh(0.6, r, peak=0.22, f_lo=300, f_hi=2600, tail=0.2), -15, 0.0, "shot whoosh")
    add(0.0, buzz(1.05), -14, 0.3, "buzz")
    add(1.05, thud(r, 110, 0.3, 1.0), -8, 0, "slap")
    add(1.05, pop(r, 1400, 0.08, 0.7), -10, 0, "slap crack")
    add(1.95, boing(r, 200, 0.4, 0.5), -14, 0, "hop")
    add(B[1] + 0.1, G.applause(2.4, r, people=12), -18, 0, "crowd")
    add(B[2], G.bird_chirps(B[4] - B[2], r, density=0.35), -24, 0.2, "park birds")
    for k in range(3):
        add(B[3] + 0.1 + 0.4 * k, tick(r, 0.3), -16, 0, "step")
    add(B[4] + 0.15, buzz(1.6, 600), -17, -0.3, "buzz poster")
    add(B[5] + 0.05, thud(r, 60, 0.4, 0.8), -12, 0, "deadly hit")
    add(B[6] + 0.1, slide(r, 300, 120, 0.6, 0.5), -15, 0, "shark")
    add(B[7] + 0.1, G.breeze(B[9] - B[7], r, level=0.4), -26, 0, "hospital air")
    add(B[8] + 0.1, boing(r, 180, 0.5, 0.5), -13, 0, "nurse shock")
    add(B[9] + 0.15, buzz(1.4, 700), -17, 0.3, "female buzz")
    add(B[9] + 0.3, ding(r, 2093, 0.3, 0.6), -18, 0, "bow")
    add(B[10], G.bird_chirps(B[12] - B[10], r, density=0.3), -24, -0.2, "flowers")
    add(B[11] + 0.1, pop(r, 800, 0.1, 0.5), -14, 0, "huh")
    add(B[12], G.breeze(B[14] - B[12], r, level=0.4), -25, 0, "park air")
    add(B[13] + 0.1, slide(r, 700, 350, 0.5, 0.4), -15, 0, "sad fish")
    add(B[14] + 0.1, pop(r, 950, 0.1, 0.5), -14, 0, "nod")
    add(B[14] + 0.5, pop(r, 1050, 0.1, 0.5), -14, 0, "nod")
    add(B[15] + 0.1, buzz(1.2, 260, 0.3), -18, 0.2, "beetle drone")
    add(B[16], G.breeze(B[19] - B[16], r, level=1.0, bright=1400), -19, 0, "arctic wind")
    for k in range(3):
        add(B[17] + 0.1 + 0.45 * k, buzz(1.6, 560 + 70 * k, 0.3), -15, -0.4 + 0.4 * k, "swarm")
    add(B[18] + 0.2, tick(r, 0.25), -18, 0, "snow step")
    add(B[18] + 0.6, tick(r, 0.25), -18, 0, "snow step")
    add(B[19] + 0.05, thud(r, 70, 0.4, 0.8), -11, 0, "craziest hit")
    add(B[20] + 0.1, pop(r, 1000, 0.12, 0.5), -13, 0, "hop")
    add(B[21] + 0.1, G.bird_chirps(B[23] - B[21], r, density=0.3), -24, 0.2, "Florida birds")
    add(B[22] + 0.1, paper(r, 0.35), -13, 0, "box opens")
    add(B[22] + 0.25, buzz(1.3, 720, 0.3), -16, 0.2, "released")
    add(B[23] + 0.1, slide(r, 900, 200, 0.6, 0.4), -14, 0, "dies")
    add(B[24] + 0.1, ding(r, 2349, 0.5, 1.0), -12, 0, "number")
    add(B[24] + 0.1, thud(r, 60, 0.4, 0.8), -12, 0, "number hit")
    add(B[25] + 0.1, G.applause(2.6, r, people=14), -17, 0, "applause")
    add(B[25] + 2.4, ding(r, 2093, 0.4, 0.8), -15, 0.2, "button")
    return out[:, :N], cues


"""
    s = between(s, "def sfx():", "# ------------------------------------------------------------------ mix", sfx)
    open(p, "w", encoding="utf-8").write(s)
    res = subprocess.run([PY, "sound.py"], cwd=dst, capture_output=True, text=True)
    print(f"[{lang}]", res.stdout.strip().splitlines()[-2:] if res.returncode == 0 else res.stderr[-1500:])


for lg in sys.argv[1:] or ["es", "en", "fr"]:
    build(lg)
