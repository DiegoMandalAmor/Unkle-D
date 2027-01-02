"""python3 voice_join.py <workdir with N.json word times> <out.wav>
Compares the recording with voice.txt, then joins the chapters with longer pauses
between paragraphs. Writes words.json (every script word with its time in the final audio)."""
import json, re, subprocess as sp, sys, difflib, os
import numpy as np
from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); W, OUT = sys.argv[1:3]; SR = 48000
PARA, CHAP, HEAD, TAIL = .62, 2.6, .25, 1.5      # seconds
md = open(H + "/SCRIPT.md").read().split("\n---\n")[0]
chapters = []
for c in re.split(r"(?m)^## ", md)[1:]:
    L = c.strip().split("\n\n"); chapters.append((L[0].split("\n")[0], L[1:]))
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
out = [np.zeros(int(HEAD * SR))]; t = HEAD; words = []; marks = []; diffs = 0
for n, (title, paras) in enumerate(chapters, 1):
    raw = sp.run(f"ffmpeg -v error -i {H}/voice/{n}.mp3 -ac 1 -ar {SR} -f f32le -".split(), capture_output=True).stdout
    a = np.frombuffer(raw, np.float32).copy(); rec = json.load(open(f"{W}/{n}.json"))
    sw = [(w, p) for p, x in enumerate(paras) for w in re.sub(r"-", "- ", x).split() if norm(w)]
    rw = []
    for w, s, e in rec:
        bits = [b for b in re.split(r"[-\s]", w) if norm(b)]
        for k, b in enumerate(bits): rw.append((b, s + (e - s) * k / len(bits), s + (e - s) * (k + 1) / len(bits)))
    times = [None] * len(sw)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [norm(w) for w, _ in sw], [norm(w) for w, *_ in rw], autojunk=False).get_opcodes():
        if op != "equal":
            diffs += 1; print(f"  ch{n} {op}: script {' '.join(w for w, _ in sw[i1:i2])!r}  heard {' '.join(w for w, *_ in rw[j1:j2])!r}")
        if i2 > i1 and j2 > j1:
            s, e = rw[j1][1], rw[j2 - 1][2]
            for k in range(i1, i2):
                times[k] = rw[j1 + k - i1][1:] if op == "equal" else (s + (e - s) * (k - i1) / (i2 - i1), s + (e - s) * (k - i1 + 1) / (i2 - i1))
    for k in range(len(times)):
        if times[k] is None: p = times[k - 1][1] if k else 0; times[k] = (p, p + .05)
    # quietest 20 ms in the gap between two paragraphs is where the pause goes
    cuts = []
    for k in range(1, len(sw)):
        if sw[k][1] != sw[k - 1][1]:
            lo, hi = times[k - 1][1] - .12, times[k][0] + .12; h = int(.02 * SR); best = min(range(int(lo * SR), max(int(lo * SR) + 1, int(hi * SR) - h), h // 2), key=lambda i: float(np.sum(a[i:i + h] ** 2)))
            cuts.append((best + h // 2, k))
    marks.append((t, title)); pos = 0; kk = 0
    for c, k2 in cuts + [(len(a), len(sw))]:
        seg = a[pos:c].copy(); f = int(.008 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        for k in range(kk, k2): words.append([sw[k][0], round(t + times[k][0] - pos / SR, 3), round(t + times[k][1] - pos / SR, 3), n, sw[k][1]])
        out.append(seg); t += len(seg) / SR
        gap = PARA if c < len(a) else (CHAP if n < len(chapters) else TAIL)
        out.append(np.zeros(int(gap * SR))); t += int(gap * SR) / SR; pos, kk = c, k2
x = np.concatenate(out); wavfile.write(W + "/join.wav", SR, x)
sp.run(["ffmpeg", "-v", "error", "-y", "-i", W + "/join.wav", "-af", "highpass=f=60,acompressor=threshold=-24dB:ratio=2:attack=8:release=120:makeup=3dB,loudnorm=I=-16:TP=-2:LRA=8", "-ar", str(SR), "-c:a", "pcm_s16le", OUT], check=True)
json.dump({"chapters": [[round(a, 2), b] for a, b in marks], "duration": round(t, 2), "words": words}, open(H + "/words.json", "w"))
print("differences:", diffs, " words:", len(words), " length: %d:%02d" % divmod(round(t), 60)); [print("%d:%02d %s" % (*divmod(int(a), 60), b)) for a, b in marks]
