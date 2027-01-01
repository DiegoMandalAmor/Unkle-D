"""Music and sound effects, all synthesized. 80 BPM, so a bar is one 3-second picture."""
import json, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "../../../.claude/skills/shorts-animados-claude/ejemplos/motor_sonido"))
from dsp import *
import instruments as I, sfx_gen as X
V = json.load(open(H + "/video.json")); starts = np.cumsum([0] + [s["dur"] for s in V["shots"]])
T = float(starts[-1]); N = ns(T); r = rng(7); B = .75
mus = np.zeros((2, N)); fx = np.zeros((2, N)); bed = np.zeros((2, N))
# ---- music: banjo-like roll, low bass, brush, small melody
CH = [(55, (67, 71, 74)), (52, (64, 71, 76)), (48, (67, 72, 76)), (50, (66, 69, 74)),
      (55, (67, 71, 74)), (48, (67, 72, 76)), (52, (67, 71, 76)), (50, (66, 69, 74)), (55, (67, 71, 79))]
ROLL = [0, 1, 2, 1, 0, 2, 1, 2]
MEL = {0: [(0, 79), (1.5, 78), (2, 76), (3, 74)], 2: [(0, 76), (1, 79), (2, 76), (3, 72)], 4: [(0, 79), (1, 83), (2, 81), (3, 79)],
       5: [(0, 84), (1, 83), (2, 79)], 6: [(0, 76), (1.5, 74), (2, 71)], 7: [(0, 74), (1, 78), (2, 81), (3, 78)], 8: [(0, 79), (1, 83), (2, 86)]}
for k, (root, tri) in enumerate(CH):
    t0 = starts[k] if k < 8 else starts[8]
    n8 = int(round((starts[k + 1] - t0) / (B / 2)))
    if k == 8: n8 = 6
    for e in range(n8):
        t = t0 + e * B / 2 + (.02 if e % 2 else 0)
        place(mus, pan(I.pluck(I.m2f(tri[ROLL[e % 8]]), .42 + .1 * (e % 4 == 0), r, 1.0, bright=.85, pos=.1), -.25), t)
        if e % 4 == 0: place(mus, I.pluck(I.m2f((root if e % 8 == 0 else root + 7) - 12), .75, r, 1.5, bright=.2), t)
        if e % 4 == 2: place(mus, pan(I.brush(.35, r), .3), t)
    for b, m in MEL.get(k, []):
        place(mus, pan(I.pluck(I.m2f(m), .5, r, 1.6, bright=.45, pos=.3), .25), t0 + b * B)
te = starts[8] + 3 * B
for j, m in enumerate((43, 55, 62, 67, 71, 74, 79)): place(mus, pan(I.pluck(I.m2f(m), .5, r, 1.7, bright=.6), (j - 3) * .12), te + j * .028)
# ---- effects
def ev(x, t, lufs, p=0.): place(fx, norm_to(pan(x, p) if np.ndim(x) == 1 else x, lufs), t)
def amb(x, k, lufs):
    x = st(x); n = ns(V["shots"][k]["dur"]); x = x[:, :n] * np.clip(np.minimum(np.arange(n), n - np.arange(n)) / ns(.12), 0, 1); place(bed, norm_to(x, lufs, "integrated"), starts[k])
def pop(f): t = tt(.12); return np.sin(phase(f * (1 + 1.2 * np.exp(-t / .012)))) * np.exp(-t / .03)
def thud(f, d=.4): t = tt(d); return fades(np.exp(-t / .07) * np.sin(phase(f * (1 + .5 * np.exp(-t / .015)))) + lp(r.standard_normal(len(t)), 900) * np.exp(-t / .02) * .5, 0, .05)
for t in starts[1:-1]: ev(X.whoosh(.34, r, peak=.55), t - .19, -27)
s = starts
ev(pop(620), .35, -24); ev(pop(930), .5, -22, .2)
def fly(d, f, sd):
    t = tt(d); q = rng(sd); m = 1 + .09 * np.sin(TAU * .9 * t + sd) + .05 * np.sin(TAU * 2.3 * t)
    return np.tanh(3 * np.sin(phase(f * m))) * (.45 + .55 * np.sin(TAU * .6 * t + sd) ** 2) * .5
TAU = 2 * np.pi
amb(pan(bp(fly(3, 205, 1), 200, 3000), -.5) + pan(bp(fly(3, 238, 2), 200, 3000), .5), 1, -33)
for k, l in ((2, -32), (3, -38)): amb(X.breeze(3, r), k, l)
def rasp(d, up):
    n = ns(d); q = r.standard_normal(n); e = np.sin(np.pi * np.linspace(0, 1, n)) ** .7; t = np.arange(n) / SR
    teeth = .35 + .65 * (np.sin(TAU * (38 if up else 46) * t) > 0)
    return fades((bp(q, 1100, 6500) + .5 * bp(q, 300, 900)) * lp(teeth, 400) * e, .01, .03)
for i in range(7): ev(rasp(.34, i % 2), s[3] + .12 + i * .39, -22 if i % 2 else -24, .1)
for i, t in enumerate((1.35, 1.9)): ev(rasp(.45, i), s[2] + t, -29, -.2)
def block(f): return thud(f) + .5 * np.pad(X.clink(r, 2300), (0, ns(.4) - len(X.clink(r, 2300))))[:ns(.4)]
for t, f in ((.3, 84), (.95, 74), (1.6, 92)): ev(block(f), s[4] + t, -22, -.4)
for t in (.6, 1.25, 2.0): ev(bp(r.standard_normal(ns(.3)), 2500, 9000) * np.hanning(ns(.3)), s[4] + t, -31, -.3)
amb(X.bird_chirps(3, r, .9), 5, -31); ev(pop(740), s[5] + .2, -24)
ev(X.creak(.8, r), s[6] + .15, -27, -.2); ev(X.clink(r, 2100), s[6] + 1.3, -28, .4)
for t in (.9, 1.9, 2.7):
    d = tt(.2); ev(np.sin(phase(900 + 900 * np.minimum(d / .05, 1))) * np.exp(-d / .035), s[7] + t, -28, .2)
ev(I.glock(1568, .5, r), s[8] + 1.5, -24); ev(I.glock(2093, .5, r), s[8] + 1.62, -24)
mix = norm_to(mus, -19, "integrated") + fx * 1.15 + bed
wet = convolve_st(mix, make_ir(.9, 3))[:, :N]; mix = mix + .07 * wet
mix[:, -ns(.5):] *= np.linspace(1, 0, ns(.5))
mix = norm_to(mix, -15, "integrated"); pk = 10 ** (-3.5 / 20); mix = np.where(np.abs(mix) > pk * .7, np.sign(mix) * (pk * .7 + pk * .3 * np.tanh((np.abs(mix) - pk * .7) / (pk * .3))), mix)
write_wav(sys.argv[1], mix, 16); print("LUFS", round(float(integrated(mix)), 1), "peak", round(float(np.max(true_peak(mix))), 1))
