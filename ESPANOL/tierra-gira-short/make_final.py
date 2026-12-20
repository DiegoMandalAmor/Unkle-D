"""Une imagen + sonido + gancho + stickers + remate final.
Uso: python3 make_final.py  -> ESPANOL/tierra-gira-short/Que_pasaria_si_la_Tierra_dejara_de_girar_ES.mp4
Cada sticker se ata a una palabra del guion (se busca en orden en words_raw.json)."""
import os, subprocess
from beats import words, norm, beats, ROOT, HERE

STK = os.path.join(HERE, "stickers")
OUT = os.path.join(HERE, "Que_pasaria_si_la_Tierra_dejara_de_girar_ES.mp4")
HOOK = os.path.join(HERE, "hook_es.png")
OUTRO = os.path.join(HERE, "outro_es.png")
END = 1832 / 30
OUTRO_T = beats()[-1] + 0.05

# palabra -> sticker, segundos en pantalla (en orden del guion)
STICKERS = [("setenta", "speed", 2.0), ("tornado", "tornado", 1.8), ("continente", "continent", 2.0),
            ("más", "weight", 1.8), ("año", "day", 2.2), ("setenta", "speed", 2.0)]
W = words()
items, i = [], 0
for k, name, dur in STICKERS:
    if k == "más":                       # el de "un poquito más", no el de "más rápido"
        i = max(i, next(j for j, w in enumerate(W) if norm(w["w"]) == "poquito"))
    while i < len(W) and norm(W[i]["w"]) != k:
        i += 1
    if i >= len(W):
        raise SystemExit(f"no encuentro '{k}'")
    items.append((max(0.0, W[i]["s"] - 0.05), os.path.join(STK, name + ".png"), dur))
    i += 1

pic = os.path.join(ROOT, "canal", "tierra-gira", "out", "picture.mp4")
mix = os.path.join(HERE, "sound", "mix.wav")
od = END - OUTRO_T
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", pic, "-i", mix, "-loop", "1", "-t", "2.6", "-i", HOOK,
       "-loop", "1", "-t", f"{od:.2f}", "-i", OUTRO]
for t, png, dur in items:
    cmd += ["-loop", "1", "-t", f"{dur:.2f}", "-i", png]
f = ["[2:v]format=rgba,fade=t=out:st=2.2:d=0.35:alpha=1[h]",
     "[0:v][h]overlay=x=(W-w)/2:y=230:eof_action=pass[va]",
     f"[3:v]format=rgba,scale=w='iw*min(1,0.6+t/0.5)':h=-1:eval=frame,fade=t=in:st=0:d=0.12:alpha=1,setpts=PTS+{OUTRO_T:.2f}/TB[o]",
     "[va][o]overlay=x='(W-w)/2':y=230:eof_action=pass[v0]"]
for k, (t, png, dur) in enumerate(items):
    n = k + 4
    f.append(f"[{n}:v]format=rgba,scale=w='iw*min(1,0.7+t/0.6)':h=-1:eval=frame,"
             f"fade=t=in:st=0:d=0.12:alpha=1,fade=t=out:st={dur - 0.2:.2f}:d=0.2:alpha=1,setpts=PTS+{t:.2f}/TB[s{k}]")
    f.append(f"[v{k}][s{k}]overlay=x='(W-w)/2':y=150:eof_action=pass[v{k + 1}]")
cmd += ["-filter_complex", ";".join(f), "-map", f"[v{len(items)}]", "-map", "1:a:0",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", "-shortest", OUT]
subprocess.run(cmd, check=True)
for t, png, dur in items:
    print(f"{t:6.2f}s  {os.path.basename(png)}")
print(f"{OUTRO_T:6.2f}s  outro")
print("->", OUT)
