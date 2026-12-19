"""Free code-made video effects on top of a finished stickman short (no credits).

usage: python3 ESPANOL/stickman_fx.py <short_dir>
needs: final.mp4 + plan.json + vo/ (from stickman_build.py) and fx.json:
  {"punch":   [[shot, "word" | seconds]],          quick zoom-in on a word
   "shake":   [[shot, seconds, duration]],          camera shake (impacts)
   "flash":   [shot, ...],                          white flash on that shot's cut
   "lines":   [shot, ...],                          speed lines on that shot's cut
   "sticker": [[shot, seconds|"word", duration, "text"|"img.png", x%, y%]]}   pop-in sticker; "hook_secs": how long the hook title stays (default 2.8)
Times are seconds into the shot, like sfx.json. Rewrites final.mp4 (audio copied).
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".claude", "skills", "stickman-story-shorts", "scripts"))
from fftools import speech_bounds  # noqa: E402

d = sys.argv[1]
plan = json.load(open(f"{d}/plan.json"))
fx = json.load(open(f"{d}/fx.json"))
W, H = 1080, 1920
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

# same timeline as assemble.py / stickman_sfx.py
starts, offs, t = [], [], 0.0
for s in plan["shots"]:
    vs, ve, _ = speech_bounds(os.path.join(d, s["vo"]))
    starts.append(t)
    offs.append(max(0, vs - 0.03) - 0.05)
    t += round(max(0.4, ve - vs) + 0.1 + float(s.get("tail", 0.0)), 3)


def at(shot, when):
    if isinstance(when, str):  # a word of that shot's line
        w = next(w for w in plan["shots"][shot - 1]["words"] if w[0].strip("¡!¿?.,:").lower() == when.lower())
        return starts[shot - 1] + w[1] - offs[shot - 1]
    return starts[shot - 1] + when


def sticker(text, path):
    """Bold text with a thick outline; emoji drawn with the colour emoji font."""
    if text.endswith(".png"):  # an image sticker, e.g. canal/stickman/zzz.png
        Image.open(text).convert("RGBA").save(path)
        return
    is_emoji = all(ord(c) > 0x2000 for c in text.replace(" ", ""))
    if is_emoji:
        f = ImageFont.truetype(EMOJI, 109)  # the only size this bitmap font has
        im = Image.new("RGBA", (160 * len(text), 160), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((10, 10), text, font=f, embedded_color=True)
        im = im.crop(im.getbbox()).resize((int(im.getbbox()[2] * 1.6), int(im.getbbox()[3] * 1.6)))
    else:
        f = ImageFont.truetype(BOLD, 120)
        dr = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
        l, tp, r, b = dr.textbbox((0, 0), text, font=f, stroke_width=12)
        im = Image.new("RGBA", (r - l + 20, b - tp + 20), (0, 0, 0, 0))
        col = (255, 70, 70, 255) if text.startswith("-") else (255, 210, 31, 255)
        ImageDraw.Draw(im).text((10 - l, 10 - tp), text, font=f, fill=col, stroke_width=12, stroke_fill=(0, 0, 0, 255))
    im.save(path)


def speed_lines(path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    rng = np.random.default_rng(3)
    for a in rng.uniform(0, 2 * np.pi, 70):
        r0 = rng.uniform(560, 760)
        c, s_ = np.cos(a), np.sin(a)
        dr.line([(W / 2 + c * r0, H / 2 + s_ * r0 * 1.5), (W / 2 + c * 1600, H / 2 + s_ * 2400)], fill=(255, 255, 255, 170), width=int(rng.uniform(4, 12)))
    im.save(path)


def bump(t0, dur):  # 1 at t0, linearly down to 0 after dur
    return f"between(t,{t0:.3f},{t0 + dur:.3f})*(1-(t-{t0:.3f})/{dur})"


punch = "+".join(f"0.09*{bump(at(s, w), 0.35)}" for s, w in fx.get("punch", [])) or "0"
shake = "+".join(f"12*{bump(at(s, a), du)}" for s, a, du in fx.get("shake", [])) or "0"  # 12 px: 16 was too much, 9 too calm (user, 2026-12-19)
flash = "+".join(f"0.45*{bump(starts[s - 1], 0.14)}" for s in fx.get("flash", [])) or "0"
z = f"(1.035+{punch})"  # small constant zoom leaves room to shake
v = [f"[0:v]scale=w='2*trunc({W}*{z}/2)':h='2*trunc({H}*{z}/2)':eval=frame,"
     f"crop={W}:{H}:x='(iw-{W})/2+({shake})*sin(t*71)':y='(ih-{H})/2+({shake})*cos(t*53)',"
     f"eq=brightness='{flash}':eval=frame[b0]"]
ins, last, k = ["-i", f"{d}/final.mp4"], "b0", 1
tmp = f"{d}/vo"
if fx.get("lines"):
    speed_lines(f"{tmp}/fx_lines.png")
    ins += ["-loop", "1", "-framerate", "30", "-i", f"{tmp}/fx_lines.png"]
    en = "+".join(f"between(t,{starts[s - 1]:.3f},{starts[s - 1] + 0.3:.3f})" for s in fx["lines"])
    v.append(f"[{last}][{k}:v]overlay=0:0:shortest=1:enable='{en}'[b{k}]")
    last, k = f"b{k}", k + 1
for j, (s, a, du, text, xp, yp) in enumerate(fx.get("sticker", [])):
    if all(ord(c) > 0x2000 for c in text.replace(" ", "")):
        continue  # user decision 2026-12-14: no emoji stickers, text stickers only
    sticker(text, f"{tmp}/fx_st{j}.png")
    t0 = at(s, a)
    sc = f"min(1,(t-{t0:.3f})/0.12+0.05)*(1+0.18*exp(-max(0,t-{t0 + 0.12:.3f})*14))"
    ins += ["-loop", "1", "-framerate", "30", "-i", f"{tmp}/fx_st{j}.png"]
    v.append(f"[{k}:v]scale=w='2*trunc(max(2,iw*{sc})/2)':h='2*trunc(max(2,ih*{sc})/2)':eval=frame[s{k}];"
             f"[{last}][s{k}]overlay=x='{W * xp / 100}-w/2':y='{H * yp / 100}-h/2':shortest=1:enable='between(t,{t0:.3f},{t0 + du:.3f})'[b{k}]")
    last, k = f"b{k}", k + 1
out = f"{d}/final_fx.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(v), "-map", f"[{last}]", "-map", "0:a",
                "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "copy", "-movflags", "+faststart", out], check=True)
os.replace(out, f"{d}/final.mp4")
print("fx:", f"{d}/final.mp4", f"{len(fx.get('sticker', []))} stickers")
