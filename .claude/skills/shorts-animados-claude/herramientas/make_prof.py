import json, os, shutil, sys, colorsys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))  # carpeta del canal
import numpy as np
from PIL import Image, ImageDraw

SRC = os.path.join(ROOT, "canal", "puppets", sys.argv[1] if len(sys.argv) > 1 else "hero")  # tu mascota
DST = os.path.join(ROOT, "canal", "puppets", "prof")
os.makedirs(DST + "\\faces", exist_ok=True)
rig = json.load(open(SRC + "\\rig.json"))
for k in ["legL", "legR", "armL", "armR"]:
    shutil.copy(SRC + "\\" + rig["layers"][k]["file"], DST)

# body: green jacket -> grey-brown tweed, red scarf -> dark navy tie colour
b = np.array(Image.open(SRC + "\\body.png").convert("RGBA")).astype(np.float32) / 255
r, g, bl, a = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
mx = np.maximum(np.maximum(r, g), bl); mn = np.minimum(np.minimum(r, g), bl)
sat = (mx - mn) / np.maximum(mx, 1e-4)
green = (g > r + 0.04) & (sat > 0.15)
red = (r > g + 0.2) & (r > bl + 0.2)
lum = 0.3 * r + 0.59 * g + 0.11 * bl
out = b.copy()
tweed = np.array([0.55, 0.47, 0.40]); navy = np.array([0.22, 0.27, 0.45])
for m, c, k in [(green, tweed, 1.35), (red, navy, 1.6)]:
    for i in range(3):
        out[..., i] = np.where(m, np.clip(c[i] * lum / lum[m].mean() * 1.0, 0, 1), out[..., i])
Image.fromarray((out * 255).astype(np.uint8)).save(DST + "\\body.png")

S = 4
W, H = 496, 452
CX, CY, D = 220, 252, 384
LINE = (26, 20, 24, 255)
LW = 12

def head(expr):
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    s = lambda v: int(v * S)
    R = D / 2
    d.ellipse([s(CX - R), s(CY - R), s(CX + R), s(CY + R)], fill=(241, 237, 228, 255))
    # cel shadow on the left
    sh = Image.new("L", im.size, 0); ds = ImageDraw.Draw(sh)
    ds.ellipse([s(CX - R), s(CY - R), s(CX + R), s(CY + R)], fill=255)
    ds.ellipse([s(CX - R + 60), s(CY - R - 10), s(CX + R + 70), s(CY + R - 20)], fill=0)
    im.paste((176, 180, 190, 255), mask=sh)
    # grey hair tufts on both sides, bald top
    for sx in (-1, 1):
        x0 = CX + sx * (R - 20)
        for dx, dy, rr in ((0, -40, 34), (sx * 14, -5, 38), (0, 30, 32)):
            d.ellipse([s(x0 + dx - rr), s(CY + dy - rr), s(x0 + dx + rr), s(CY + dy + rr)], fill=(214, 214, 220, 255), outline=LINE, width=s(7))
    d.ellipse([s(CX - R), s(CY - R), s(CX + R), s(CY + R)], outline=LINE, width=s(LW))
    ey = CY - 5
    # glasses
    for sx in (-1, 1):
        ex = CX + sx * 62
        d.ellipse([s(ex - 44), s(ey - 40), s(ex + 44), s(ey + 40)], fill=(225, 238, 245, 255), outline=LINE, width=s(9))
    d.line([s(CX - 18), s(ey - 6), s(CX + 18), s(ey - 6)], fill=LINE, width=s(8))
    if expr == "happy":
        for sx in (-1, 1):
            ex = CX + sx * 62
            d.arc([s(ex - 20), s(ey - 8), s(ex + 20), s(ey + 22)], 200, 340, fill=LINE, width=s(9))
            d.line([s(ex - 30), s(ey - 70 - 6), s(ex + 30), s(ey - 74 - 6)], fill=LINE, width=s(11))
        d.chord([s(CX - 70), s(CY + 60), s(CX + 70), s(CY + 170)], 0, 180, fill=LINE)
        d.chord([s(CX - 40), s(CY + 120), s(CX + 40), s(CY + 168)], 0, 180, fill=(214, 92, 98, 255))
    else:
        for sx in (-1, 1):
            ex = CX + sx * 62
            d.ellipse([s(ex - 10), s(ey - 14), s(ex + 10), s(ey + 14)], fill=LINE)
            d.line([s(ex - 30), s(ey - 58 + (8 if sx < 0 else 0)), s(ex + 30), s(ey - 58 + (0 if sx < 0 else 8))], fill=LINE, width=s(12))
        d.line([s(CX - 26), s(CY + 128), s(CX + 26), s(CY + 128)], fill=LINE, width=s(8))
    # big mustache
    for sx in (-1, 1):
        d.chord([s(CX + (sx - 1) * 55 + (0 if sx < 0 else 0)), s(CY + 62), s(CX + (sx + 1) * 55), s(CY + 122)], 180, 360, fill=(120, 116, 122, 255), outline=LINE, width=s(7))
    return im.resize((W, H), Image.LANCZOS)

head("neutral").save(DST + "\\head.png")
faces = {}
for e in ["neutral", "happy"]:
    head(e).save(DST + "\\faces\\" + e + ".png")
    faces[e] = {"file": "faces/" + e + ".png", "size": [W, H], "pivot": [252.5, 411.0], "center": [CX, CY], "diameter": D}
rig["name"] = "prof"
rig["head"] = {"center": [CX + 2, CY], "diameter": D}
rig["layers"]["head"] = {"file": "head.png", "box": [2, 0, W, H], "pivot": [254.5, 411.0]}
rig["faces"] = faces
json.dump(rig, open(DST + "\\rig.json", "w"), indent=1)

# preview
prev = Image.new("RGBA", (500, 1000), (150, 150, 160, 255))
for k in rig["order"]:
    L = rig["layers"][k]; im = Image.open(DST + "\\" + L["file"]).convert("RGBA")
    prev.alpha_composite(im, (L["box"][0], L["box"][1]))
hp = Image.open(DST + "\\faces\\happy.png")
p2 = prev.copy(); p2.alpha_composite(hp, (2, 0))
sheet = Image.new("RGBA", (1000, 1000)); sheet.paste(prev, (0, 0)); sheet.paste(p2, (500, 0))
sheet.convert("RGB").save(DST + "\\preview.png")
print("prof ok")
