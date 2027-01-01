"""Pop scan: busca "saltos raros" cuadro a cuadro en un video (un dibujo que aparece de golpe, un parpadeo, un muneco
que se teletransporta). Idea tomada del metodo cut-out: cada salto tiene que ser un corte o un cambio que querias.

Uso:
  PY popscan.py video.mp4 [canal/<escena>.json] [--umbral 2.2] [--todo]
Con el json de la escena, los cortes de plano (out "cut") y los cambios de plano se marcan como "esperado".
Imprime los segundos sospechosos para revisarlos; no cambia nada."""
import json, subprocess, sys
import numpy as np

a = sys.argv[1:]
if not a:
    print(__doc__); sys.exit(1)
video = a[0]
scene = next((x for x in a[1:] if x.endswith(".json")), None)
thr = float(a[a.index("--umbral") + 1]) if "--umbral" in a else 2.2

W, H = 135, 240
cmd = ["ffmpeg", "-loglevel", "error", "-i", video, "-vf", f"scale={W}:{H},boxblur=2:1,format=gray", "-f", "rawvideo", "-"]
raw = subprocess.run(cmd, capture_output=True, check=True).stdout
fps = 30.0
try:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                        "-of", "csv=p=0", video], capture_output=True, text=True).stdout.strip()
    n, d = r.split("/"); fps = float(n) / float(d)
except Exception:
    pass
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
diff = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))           # diff[i] = change from frame i to i+1

expected = []
if scene:
    sc = json.load(open(scene, encoding="utf-8"))
    for s in sc.get("shots", []):
        if isinstance(s.get("start"), (int, float)):
            expected.append(float(s["start"]))

flags = []
half = int(fps)                                                 # 1 s window each side
for i in range(len(diff)):
    lo, hi = max(0, i - half), min(len(diff), i + half + 1)
    med = np.median(diff[lo:hi]) + 0.15
    if diff[i] > thr * med and diff[i] > 3.0:
        t = (i + 1) / fps
        why = "esperado (cambio de plano)" if any(-0.45 < t - e < 0.7 for e in expected) else "REVISAR"
        flags.append((t, diff[i], med, why))

# merge flags closer than 0.2 s
merged = []
for f in flags:
    if merged and f[0] - merged[-1][0] < 0.2:
        if f[1] > merged[-1][1]:
            merged[-1] = f
        continue
    merged.append(f)

todo = [f for f in merged if f[3] == "REVISAR"]
print(f"{len(fr)} cuadros a {fps:.0f} fps, {len(merged)} saltos ({len(todo)} para revisar)")
for t, v, m, why in (todo if "--todo" not in a else merged):
    print(f"  {t:6.2f}s  salto {v:5.1f} (normal {m:4.1f})  {why}")
if not todo:
    print("sin saltos raros")
