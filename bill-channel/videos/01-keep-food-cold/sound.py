"""python3 sound.py <narration.wav> <mix.wav>: soft banjo-style music (lower while the narrator talks) and light effects. All synthesized."""
import json, os, sys
import numpy as np
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "../../../.claude/skills/shorts-animados-claude/ejemplos/motor_sonido"))
from dsp import *
import instruments as I, sfx_gen as X
V = json.load(open(H + "/shots.json")); T = V["end"]; N = ns(T); r = rng(5); at = {}
for s in V["shots"]: at.setdefault(s[0][3:], s[1])
end = {s[0][3:]: (V["shots"][i + 1][1] if i + 1 < len(V["shots"]) else T) for i, s in enumerate(V["shots"])}
sr, v = wavfile.read(sys.argv[1]); v = v.astype(np.float64) / (32768 if v.dtype == np.int16 else 1)
v = v if v.ndim == 1 else v.mean(1)
if sr != SR:
    from scipy.signal import resample_poly
    v = resample_poly(v, SR, sr)
v = np.pad(v[:N], (0, max(0, N - len(v)))); mus = np.zeros((2, N)); fx = np.zeros((2, N))
B = .7; ROLL = [0, 1, 2, 1, 0, 2, 1, 2]
CH = [(55, (67, 71, 74)), (52, (64, 71, 76)), (48, (67, 72, 76)), (50, (66, 69, 74)), (55, (67, 71, 74)), (48, (67, 72, 76)), (50, (66, 69, 74)), (55, (67, 71, 74))]
for b in range(int(T / (4 * B))):
    root, tri = CH[b % 8]; t0 = b * 4 * B
    for e in range(8):
        t = t0 + e * B / 2
        if t > T - 1.6: break
        place(mus, pan(I.pluck(I.m2f(tri[ROLL[e]]), .34 + .08 * (e % 4 == 0), r, 1.0, bright=.55, pos=.15), -.25), t)
        if e % 4 == 0: place(mus, I.pluck(I.m2f((root if e == 0 else root + 7) - 12), .6, r, 1.5, bright=.2), t)
        if e % 4 == 2: place(mus, pan(I.brush(.22, r), .3), t)
for j, m in enumerate((43, 55, 62, 67, 71, 74)): place(mus, pan(I.pluck(I.m2f(m), .5, r, 1.5, bright=.5), (j - 3) * .12), T - 1.5 + j * .03)
def ev(x, t, l, p=0.): place(fx, norm_to(pan(x, p) if np.ndim(x) == 1 else x, l), max(0, t))
def amb(x, k, l): x = st(x); n = min(x.shape[1], ns(end[k] - at[k])); w = np.clip(np.minimum(np.arange(n), n - np.arange(n)) / ns(.25), 0, 1); place(fx, norm_to(x[:, :n] * w, l, "integrated"), at[k])
def pop(f): t = tt(.12); return np.sin(phase(f * (1 + 1.2 * np.exp(-t / .012)))) * np.exp(-t / .03)
def thud(f): t = tt(.4); return fades(np.exp(-t / .07) * np.sin(phase(f * (1 + .5 * np.exp(-t / .015)))) + lp(r.standard_normal(len(t)), 900) * np.exp(-t / .02) * .5, 0, .05)
amb(X.breeze(4, r), "harbor", -36); amb(X.breeze(3, r), "hot", -35); amb(X.bird_chirps(3.5, r, .9), "fresh", -34); amb(X.bird_chirps(6, r, .9), "stream", -35)
ev(thud(78), at["hold"] + .05, -25); ev(thud(70), at["nofridge"] + .12, -24); ev(thud(64), at["nopower"] + .12, -24)
for k, f in (("just1", 520), ("just2", 620), ("dbl1", 560), ("dbl2", 700), ("dbl3", 860)): ev(pop(f), at[k] + .03, -26)
ev(I.glock(1568, .5, r), at["just3"] + .15, -28); ev(I.glock(2093, .5, r), at["just3"] + .27, -28)
for k in ("map1", "hot", "how", "bill", "why", "town", "race", "stream"): ev(X.whoosh(.34, r, peak=.55), at[k] - .19, -32)
ev(pop(740), at["bill"] + .2, -26); ev(X.creak(.8, r), at["boot"] + .1, -32, -.2)
for i in range(11): ev(thud(95 if i % 2 else 80), at["race"] + .1 + i * .3, -31, .2 if i % 2 else -.2)
env = np.sqrt(uniform_filter1d(v ** 2, ns(.35))); talk = np.clip(env / .03, 0, 1); duck = uniform_filter1d(1 - .5 * talk, ns(.3))
mix = np.vstack([v, v]) * 1.0
mus = norm_to(mus, -28, "integrated") * duck * 1.25; mix = mix + mus + fx
mix[:, -ns(.6):] *= np.linspace(1, 0, ns(.6)); mix = norm_to(mix, -15, "integrated")
pk = 10 ** (-2.5 / 20); a = np.abs(mix); mix = np.where(a > pk * .7, np.sign(mix) * (pk * .7 + pk * .3 * np.tanh((a - pk * .7) / (pk * .3))), mix)
write_wav(sys.argv[2], mix, 16); print("LUFS", round(float(integrated(mix)), 1), "peak", round(float(np.max(true_peak(mix))), 1))
