"""Une imagen + sonido + gancho + stickers (iconos que salen cuando la voz los nombra).
Uso: python make_final.py es   -> <carpeta>/<Titulo>.mp4
Cada sticker se ata a una palabra del guion (se busca en orden en words_raw.json)."""
import os, subprocess, sys
from beats import words, norm, FOLDER, SCENE, ROOT

LANG = sys.argv[1] if len(sys.argv) > 1 else "es"
HERE = os.path.dirname(os.path.abspath(__file__))
STK = os.path.join(HERE, "stickers")
SUF = {"es": "", "en": "_en", "fr": "_fr"}[LANG]
TITLE = {"es": "Que_pasaria_si_mataras_a_todos_los_mosquitos_ES.mp4"}[LANG]
HOOK = os.path.join(ROOT, FOLDER[LANG], f"hook_{LANG}.png")

# (palabra es, en, fr) -> sticker, segundos en pantalla
STICKERS = [
    (("naturaleza", None, None), "sleepy", 2.0),
    (("10", None, None), "shark10", 1.6),
    (("malaria", None, None), "malaria", 1.9),
    (("600000", None, None), "deaths" + SUF, 1.5),
    (("abejas", None, None), "bee", 1.2),
    (("2021", None, None), "florida2021", 2.0),
]
li = {"es": 0, "en": 1, "fr": 2}[LANG]
W = words(LANG)
items, i = [], 0
for keys, name, dur in STICKERS:
    k = keys[li]
    while i < len(W) and norm(W[i]["w"]) != k:
        i += 1
    if i >= len(W):
        raise SystemExit(f"no encuentro '{k}'")
    items.append((max(0.0, W[i]["s"] - 0.05), os.path.join(STK, name + ".png"), dur))
    i += 1

pic = os.path.join(ROOT, "canal", SCENE[LANG], "out", "picture.mp4")
mix = os.path.join(ROOT, FOLDER[LANG], "sound", "mix.wav")
out = os.path.join(ROOT, FOLDER[LANG], TITLE)
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", pic, "-i", mix, "-loop", "1", "-t", "2.6", "-i", HOOK]
for t, png, dur in items:
    cmd += ["-loop", "1", "-t", f"{dur:.2f}", "-i", png]
f = ["[2:v]format=rgba,fade=t=out:st=2.2:d=0.35:alpha=1[h]", "[0:v][h]overlay=x=(W-w)/2:y=230:eof_action=pass[v0]"]
for k, (t, png, dur) in enumerate(items):
    n = k + 3
    # pop-in: grows from 70 % to 100 % in 0.18 s, fades out at the end
    f.append(f"[{n}:v]format=rgba,scale=w='iw*min(1,0.7+t/0.6)':h=-1:eval=frame,"
             f"fade=t=in:st=0:d=0.12:alpha=1,fade=t=out:st={dur - 0.2:.2f}:d=0.2:alpha=1,setpts=PTS+{t:.2f}/TB[s{k}]")
    f.append(f"[v{k}][s{k}]overlay=x='(W-w)/2':y=150:eof_action=pass[v{k + 1}]")
cmd += ["-filter_complex", ";".join(f), "-map", f"[v{len(items)}]", "-map", "1:a:0",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", out]
subprocess.run(cmd, check=True)
for t, png, dur in items:
    print(f"{t:6.2f}s  {os.path.basename(png)}")
print("->", out)
