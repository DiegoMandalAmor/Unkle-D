"""Synthesized SFX track for a stickman short (no third-party sounds, no credits).

usage: python3 ESPANOL/stickman_sfx.py <short_dir>
needs: plan.json + vo/ (from stickman_build.py) and sfx.json: {"<shot 1-15>": [[seconds_into_shot, "fx"], ...]}
writes: <short_dir>/sfx.wav, same timeline as assemble.py (shot = its line's speech + 0.1 s + tail).
A soft whoosh is added on every cut.
"""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "tierra-gira-short", "sound"))
sys.path.insert(0, os.path.join(HERE, "..", ".claude", "skills", "stickman-story-shorts", "scripts"))
from dsp import SR, ns, tt, rng, lp, bp, fades, place, pan, phase, modal, write_wav  # noqa: E402
import instruments as I  # noqa: E402
import sfx_gen as G  # noqa: E402
from fftools import speech_bounds  # noqa: E402

d = sys.argv[1]
plan = json.load(open(f"{d}/plan.json"))
cues = json.load(open(f"{d}/sfx.json"))
r = rng(5)


def pop(f=900, k=0.6):
    t = tt(0.12)
    return fades(np.sin(phase(f * (1 + 1.2 * np.exp(-t / 0.012)))) * np.exp(-t / 0.03) * k, 0.0005, 0.02)


def boing(f0=180, k=0.6):
    t = tt(0.55)
    f = f0 * (1 + 0.35 * np.sin(2 * np.pi * 9 * t) * np.exp(-t / 0.25)) * (1 + 0.6 * np.exp(-t / 0.05))
    return fades(np.sin(phase(f)) * np.exp(-t / 0.2) * k, 0.001, 0.05)


def slide(f0, f1, dur=0.6, k=0.45):
    t = tt(dur)
    f = f0 * (f1 / f0) ** (t / dur)
    return fades((np.sin(phase(f)) + 0.3 * np.sin(phase(2 * f))) * np.sin(np.pi * t / dur) ** 0.6 * k, 0.005, 0.05)


def thud(f=70, k=1.0):
    t = tt(0.35)
    body = np.exp(-t / 0.07) * np.sin(phase(f * (1 + 0.5 * np.exp(-t / 0.015))))
    return fades((body + lp(r.standard_normal(len(t)), 900) * np.exp(-t / 0.02) * 0.6) * k, 0.0, 0.05)


def tick(k=0.3):
    return modal(0.05, [(3200, 1.0, 0.006), (5100, 0.5, 0.004)], r) * k


def sizzle(dur=1.6, k=0.25):
    t = tt(dur)
    return fades(bp(r.standard_normal(len(t)), 3000, 9000, 1) * (0.6 + 0.4 * r.random(len(t))) * k, 0.1, 0.4)


def sparkle():
    buf = np.zeros((2, ns(1.4)))
    for i, f in enumerate([1568, 1976, 2349, 3136]):
        place(buf, I.glock(f, vel=0.3, r=r, dur=0.9), 0.06 * i)
    return buf


FX = {
    "pop": lambda: pop(), "pop_hi": lambda: pop(1400, 0.5), "boing": lambda: boing(),
    "up": lambda: slide(300, 900), "down": lambda: slide(700, 180, 0.8),
    "ding": lambda: I.glock(1760, vel=0.45, r=r, dur=1.2),
    "sparkle": lambda: sparkle(),
    "thud": lambda: thud(), "tick": lambda: tick(), "sizzle": lambda: sizzle(),
    "whoosh": lambda: G.whoosh(0.5, r, peak=0.25),
    "bubbles": lambda: G.bubbles(1.5, r, 14),
    "rattle": lambda: G.rattle(1.0, r) * 0.6,
    "clink": lambda: G.clink(r),
    "step": lambda: G.stroll_step(r),
    "splash": lambda: G.splash_big(r) * 0.5,
}

t, starts = 0.0, []
for s in plan["shots"]:
    vs, ve, _ = speech_bounds(os.path.join(d, s["vo"]))
    starts.append(t)
    t += round(max(0.4, ve - vs) + 0.1 + float(s.get("tail", 0.0)), 3)
out = np.zeros((2, ns(t + 2)))
for i, t0 in enumerate(starts):
    if i:
        place(out, pan(G.whoosh(0.35, r, peak=0.18), 0.2 * (-1) ** i), max(0, t0 - 0.2), 0.35)
    for at, name in cues.get(str(i + 1), []):
        x = FX[name]()
        place(out, pan(x, 0.15 * np.sin(i + at)) if np.ndim(x) == 1 else x, t0 + at, 0.7)
out = out[:, :ns(t)]
out *= 0.5 / max(1e-9, np.abs(out).max())
write_wav(f"{d}/sfx.wav", out)
print(f"{d}/sfx.wav", round(t, 2), "s,", sum(len(v) for v in cues.values()), "cues")
