"""Light, original music bed for a stickman short (synthesized, no third-party rights).

usage: python3 ESPANOL/stickman_music.py <out.wav> <seconds> <root_midi> <bpm> <style: lab|sea>
Reuses the instruments of the tierra-gira-short sound engine. assemble.py loops/trims it and keeps it under the voice.
"""
import os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tierra-gira-short", "sound"))
from dsp import SR, ns, rng, place, pan, make_ir, convolve_st, write_wav  # noqa: E402
import instruments as I  # noqa: E402

out_path, DUR, ROOT, BPM, STYLE = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
Q, F = 60 / BPM, I.m2f
BAR = 4 * Q
# I - vi - IV - V in the given key (our own progression and motifs)
PROG = [[0, 4, 7], [-3, 0, 4], [-7, -3, 0], [-5, -1, 2]]
SCALE = [0, 2, 4, 5, 7, 9, 11]
MOTIFS = [[(0, 4), (.5, 2), (1, 0), (2, 1), (2.5, 2), (3, 4)],
          [(0, 5), (.5, 4), (1, 2), (1.5, 4), (2, 7), (3.5, 6)]]
r = rng(11)
out = np.zeros((2, ns(DUR + 3)))
for b in range(int(np.ceil(DUR / BAR))):
    t0 = b * BAR
    ch = [ROOT + n for n in PROG[b % 4]]
    place(out, I.pad([F(n) for n in ch], BAR * 0.98, vel=0.16, r=r, att=0.4, rel=0.6, warm=900 if STYLE == "sea" else 1200), t0)
    for k in range(4):
        tb = t0 + k * Q
        if k % 2 == 0:
            place(out, pan(I.pluck(F(ch[0] - 12 - (5 if k else 0)), vel=0.5, r=r, dur=0.8, bright=0.35), -0.15), tb)
        else:
            for j, n in enumerate(ch):
                place(out, pan(I.pluck(F(n + 12), vel=0.2, r=r, dur=0.4, bright=0.6), 0.25), tb + 0.008 * j)
        if STYLE == "lab":
            place(out, pan(I.brush(0.3 if k % 2 else 0.18, r), 0.1), tb)
            place(out, pan(I.brush(0.1, r), 0.1), tb + Q / 2)
    if b % 2 == 0:  # melody every other bar leaves room for the voice
        inst = I.glock if STYLE == "lab" else I.vibes
        for ob, dg in MOTIFS[(b // 2) % 2]:
            o, i = divmod(dg, 7)
            place(out, pan(inst(F(ROOT + 12 + 12 * o + SCALE[i]), vel=0.3, r=r, dur=1.3), 0.3 * np.sin(b + ob)), t0 + ob * Q)
y = out + 0.25 * convolve_st(out, make_ir(1.8 if STYLE == "sea" else 1.2, 3, hf=0.6))[:, :out.shape[1]]
y = y[:, :ns(DUR)]
y *= 0.5 / max(1e-9, np.abs(y).max())
write_wav(out_path, y)
print(out_path, round(DUR, 1), "s")
