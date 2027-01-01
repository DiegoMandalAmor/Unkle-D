"""Mundo tropical nuevo para el short de los mosquitos (gratis, todo con PIL/numpy).
Crea:  canal/bg/jungle.jpg (fondo de selva con volcan, se repite sin costuras)
       canal/textures/sand.jpg (suelo de tierra/arena)
       canal/mosquito/cards/{palm,banana,net,bee,fruit,window}.png
       ESPANOL/mosquito-short/stickers/*.png (iconos que aparecen cuando la voz los nombra)"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CANAL = os.path.join(ROOT, "canal")
CARDS = os.path.join(CANAL, "mosquito", "cards")
STK = os.path.join(HERE, "stickers")
os.makedirs(STK, exist_ok=True)
LINE = (39, 25, 37, 255)
S = 2
rnd = random.Random(5)


def new(w, h):
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def P(pts):
    return [(x * S, y * S) for x, y in pts]


def B(b):
    return [v * S for v in b]


def save(im, path, w, h):
    im.resize((w, h), Image.LANCZOS).save(path)


# ---------------------------------------------------------------- backdrop: jungle + volcano, seamless
W, H = 2048, 868
x = np.arange(W)
img = np.zeros((H, W, 3), np.float32)
top, hor = np.array([70, 170, 225]), np.array([255, 226, 170])
for y in range(H):
    k = min(1, y / (H * 0.62))
    img[y] = top * (1 - k) + hor * k
bg = Image.fromarray(img.astype(np.uint8)).convert("RGBA")
d = ImageDraw.Draw(bg)


def ridge(base, amps, col, outline=True):
    yv = base + sum(a * np.sin(2 * np.pi * (n * x / W) + ph) for n, a, ph in amps)
    pts = [(0, H)] + [(int(i), float(yv[i])) for i in range(0, W, 4)] + [(W, float(yv[-1])), (W, H)]
    d.polygon(pts, fill=col)
    if outline:
        d.line(pts[1:-1], fill=(60, 60, 70, 255), width=3)
    return yv


# volcano (twice around the panorama so it wraps)
for cx in (520, 1544):
    d.polygon([(cx - 330, 600), (cx - 70, 300), (cx + 70, 300), (cx + 330, 600)], fill=(120, 140, 170, 255), outline=(60, 60, 70, 255))
    d.polygon([(cx - 70, 300), (cx + 70, 300), (cx + 40, 340), (cx, 320), (cx - 40, 345)], fill=(235, 240, 250, 255))
    for k in range(3):
        d.ellipse([cx - 40 + k * 30, 230 - k * 45, cx + 30 + k * 30, 290 - k * 45], fill=(240, 240, 245, 200))
ridge(560, [(3, 30, 0.3), (7, 14, 1.1), (13, 6, 2.0)], (95, 150, 140, 255))
ridge(620, [(2, 25, 1.7), (5, 18, 0.4), (11, 8, 2.6)], (70, 140, 90, 255))
yv = ridge(690, [(4, 20, 0.9), (9, 12, 2.2), (17, 6, 0.1)], (45, 115, 60, 255))
# palm silhouettes on the front ridge
for i in range(26):
    px = int((i + 0.5) * W / 26 + rnd.uniform(-20, 20)) % W
    py = float(yv[px])
    h = rnd.uniform(70, 120)
    d.line([(px, py), (px + 8, py - h)], fill=(40, 80, 45, 255), width=7)
    for a in range(0, 360, 50):
        r = math.radians(a + rnd.uniform(-10, 10))
        d.line([(px + 8, py - h), (px + 8 + 45 * math.cos(r), py - h + 25 * math.sin(r) + 10)], fill=(40, 90, 45, 255), width=8)
bg.convert("RGB").save(os.path.join(CANAL, "bg", "jungle.jpg"), quality=92)

# ---------------------------------------------------------------- ground texture (earth + sand, tileable)
T = 512
rng = np.random.default_rng(3)
n = rng.random((T, T)).astype(np.float32)
for _ in range(3):
    n = (n + np.roll(n, 1, 0) + np.roll(n, -1, 0) + np.roll(n, 1, 1) + np.roll(n, -1, 1)) / 5
n = (n - n.min()) / (n.max() - n.min())
base = np.array([214, 178, 128], np.float32)
dark = np.array([176, 132, 88], np.float32)
tex = base[None, None] * (1 - n[..., None] * 0.5) + dark[None, None] * (n[..., None] * 0.5)
tex += rng.normal(0, 6, (T, T, 1))
im = Image.fromarray(np.clip(tex, 0, 255).astype(np.uint8))
dd = ImageDraw.Draw(im)
for _ in range(160):
    px, py, r = rng.integers(0, T), rng.integers(0, T), rng.integers(2, 5)
    c = tuple(int(v) for v in rng.integers(120, 200, 3))
    for ox in (-T, 0, T):
        for oy in (-T, 0, T):
            dd.ellipse([px - r + ox, py - r + oy, px + r + ox, py + r + oy], fill=c)
im.save(os.path.join(CANAL, "textures", "sand.jpg"), quality=92)

# ---------------------------------------------------------------- cards
# palm tree (bottom of the image = ground)
im, d = new(700, 1200)
pts = [(350 + 40 * math.sin(t / 10 * 1.2) - t * 4, 1190 - t * 100) for t in range(11)]
for i in range(10):
    (x0, y0), (x1, y1) = pts[i], pts[i + 1]
    wdt = 58 - i * 3
    d.line(P([(x0, y0), (x1, y1)]), fill=LINE, width=(wdt + 12) * S)
    d.line(P([(x0, y0), (x1, y1)]), fill=(150, 105, 65, 255), width=wdt * S)
    d.line(P([(x0 - wdt / 2 + 6, y0 - 4), (x0 + wdt / 2 - 6, y0 - 12)]), fill=(110, 75, 45, 255), width=4 * S)
cx, cy = pts[-1]
for a in (-170, -140, -110, -70, -40, -10, 200, 230):
    r = math.radians(a)
    L = 340
    tip = (cx + L * math.cos(r), cy + L * math.sin(r) * 0.55 + 120)
    mid = (cx + L * 0.5 * math.cos(r), cy + L * 0.5 * math.sin(r) * 0.55 - 30)
    leaf = [(cx, cy), mid, tip]
    d.line(P(leaf), fill=LINE, width=64 * S, joint="curve")
    d.line(P(leaf), fill=(70, 160, 70, 255), width=50 * S, joint="curve")
    d.line(P(leaf), fill=(40, 110, 50, 255), width=5 * S, joint="curve")
for k in (-1, 0, 1):
    d.ellipse(B([cx - 22 + k * 30, cy + 10, cx + 22 + k * 30, cy + 54]), fill=(120, 80, 40, 255), outline=LINE, width=5 * S)
save(im, os.path.join(CARDS, "palm.png"), 700, 1200)

# banana plant
im, d = new(700, 760)
for a in (-150, -120, -95, -70, -40, -20):
    r = math.radians(a)
    tip = (350 + 320 * math.cos(r), 520 + 380 * math.sin(r) + (60 if abs(a + 90) > 40 else 0))
    poly = [(350, 520)]
    for t in range(1, 11):
        f = t / 10
        bx = 350 + (tip[0] - 350) * f
        by = 520 + (tip[1] - 520) * f
        poly.append((bx - 55 * math.sin(math.pi * f) * math.sin(r), by + 55 * math.sin(math.pi * f) * math.cos(r)))
    for t in range(10, 0, -1):
        f = t / 10
        bx = 350 + (tip[0] - 350) * f
        by = 520 + (tip[1] - 520) * f
        poly.append((bx + 55 * math.sin(math.pi * f) * math.sin(r), by - 55 * math.sin(math.pi * f) * math.cos(r)))
    d.polygon(P(poly), fill=(95, 185, 80, 255), outline=LINE, width=8 * S)
    d.line(P([(350, 520), tip]), fill=(60, 130, 60, 255), width=5 * S)
d.polygon(P([(320, 760), (330, 500), (370, 500), (380, 760)]), fill=(120, 150, 70, 255), outline=LINE, width=8 * S)
save(im, os.path.join(CARDS, "banana.png"), 700, 760)

# mosquito net over the bed (translucent tent)
im, d = new(800, 760)
d.polygon(P([(400, 20), (60, 720), (740, 720)]), fill=(255, 255, 255, 105), outline=LINE, width=8 * S)
for k in range(1, 8):
    xk = 60 + k * 85
    d.line(P([(400, 20), (xk, 720)]), fill=(255, 255, 255, 140), width=3 * S)
d.ellipse(B([385, 5, 415, 35]), fill=(200, 200, 210, 255), outline=LINE, width=4 * S)
save(im, os.path.join(CARDS, "net.png"), 800, 760)

# happy bee
im, d = new(520, 420)
d.ellipse(B([150, 60, 290, 170]), fill=(215, 235, 250, 160), outline=LINE, width=5 * S)
d.ellipse(B([250, 50, 390, 160]), fill=(215, 235, 250, 160), outline=LINE, width=5 * S)
d.ellipse(B([90, 140, 430, 370]), fill=(255, 205, 50, 255), outline=LINE, width=10 * S)
for xs in (230, 300, 370):
    d.chord(B([xs - 26, 142, xs + 26, 368]), 0, 360, fill=LINE)
d.polygon(P([(430, 255), (480, 245), (432, 275)]), fill=LINE)
for dx in (-30, 15):
    d.ellipse(B([140 + dx, 200, 168 + dx, 228]), fill=(255, 255, 255, 255), outline=LINE, width=4 * S)
    d.ellipse(B([148 + dx, 208, 160 + dx, 220]), fill=LINE)
d.arc(B([110, 230, 170, 280]), 20, 160, fill=LINE, width=6 * S)
save(im, os.path.join(CARDS, "bee.png"), 520, 420)

# fruit crate (market)
im, d = new(600, 360)
d.rectangle(B([40, 160, 560, 350]), fill=(180, 120, 70, 255), outline=LINE, width=10 * S)
for k in range(3):
    d.line(P([(40, 210 + k * 50), (560, 210 + k * 50)]), fill=LINE, width=5 * S)
for i in range(14):
    fx, fy = 80 + (i % 7) * 70 + (i // 7) * 30, 150 - (i // 7) * 45
    col = rnd.choice([(255, 140, 40, 255), (250, 210, 60, 255), (230, 60, 60, 255), (120, 200, 70, 255)])
    d.ellipse(B([fx - 34, fy - 34, fx + 34, fy + 34]), fill=col, outline=LINE, width=6 * S)
save(im, os.path.join(CARDS, "fruit.png"), 600, 360)

# window with night jungle (for the hut bedroom)
im, d = new(600, 600)
d.rectangle(B([20, 20, 580, 580]), fill=(25, 40, 90, 255), outline=LINE, width=16 * S)
d.ellipse(B([380, 70, 480, 170]), fill=(250, 245, 210, 255))
for k in range(6):
    px = 60 + k * 95
    d.polygon(P([(px - 70, 580), (px, 300 + (k % 2) * 60), (px + 70, 580)]), fill=(25, 70, 50, 255))
d.line(P([(300, 20), (300, 580)]), fill=(140, 95, 55, 255), width=18 * S)
d.line(P([(20, 300), (580, 300)]), fill=(140, 95, 55, 255), width=18 * S)
save(im, os.path.join(CARDS, "window.png"), 600, 600)


# ---------------------------------------------------------------- stickers (top-of-frame pop-ups, 1080 px video)
FONT = "C:/Windows/Fonts/arialbd.ttf"


def badge(name, draw_icon, txt=None, w=520, h=330, col=(255, 255, 255, 255), tcol=(255, 214, 64, 255)):
    if txt:
        f0 = ImageFont.truetype(FONT, 118)
        w = int(h - 10 + f0.getlength(txt) + 50)
    im, d = new(w, h)
    d.rounded_rectangle(B([12, 12, w - 12, h - 12]), 46 * S, fill=col, outline=LINE, width=12 * S)
    if txt:
        draw_icon(d, 30, 30, h - 60)
        font = ImageFont.truetype(FONT, 118 * S)
        tx = h - 10
        l, t, r, b = font.getbbox(txt)
        d.text((tx * S, (h * S - (b - t)) / 2 - t), txt, font=font, fill=tcol, stroke_width=9 * S, stroke_fill=LINE)
    else:
        draw_icon(d, (w - (h - 60)) / 2, 30, h - 60)
    save(im, os.path.join(STK, name), w, h)


def heart(d, x, y, s):
    d.polygon(P([(x + s / 2, y + s * 0.92), (x + s * 0.05, y + s * 0.42), (x + s * 0.95, y + s * 0.42)]), fill=(230, 60, 80, 255))
    d.ellipse(B([x, y + s * 0.08, x + s * 0.52, y + s * 0.58]), fill=(230, 60, 80, 255))
    d.ellipse(B([x + s * 0.48, y + s * 0.08, x + s, y + s * 0.58]), fill=(230, 60, 80, 255))


def skull_cross(d, x, y, s):  # grave cross (deaths), no letters
    d.rounded_rectangle(B([x + s * 0.4, y + s * 0.05, x + s * 0.6, y + s * 0.95]), 8 * S, fill=(120, 120, 135, 255), outline=LINE, width=6 * S)
    d.rounded_rectangle(B([x + s * 0.15, y + s * 0.25, x + s * 0.85, y + s * 0.42]), 8 * S, fill=(120, 120, 135, 255), outline=LINE, width=6 * S)


def paste_card(name):
    def f(d, x, y, s):
        c = Image.open(os.path.join(CARDS, name)).convert("RGBA")
        c.thumbnail((int(s * S * 1.15), int(s * S)))
        d._image.alpha_composite(c, (int(x * S), int(y * S + (s * S - c.height) / 2)))
    return f


def sleepy_tree(d, x, y, s):
    d.rectangle(B([x + s * 0.42, y + s * 0.55, x + s * 0.58, y + s]), fill=(150, 105, 65, 255), outline=LINE, width=5 * S)
    d.ellipse(B([x + s * 0.05, y, x + s * 0.95, y + s * 0.7]), fill=(80, 170, 80, 255), outline=LINE, width=7 * S)
    for dx in (-0.15, 0.15):
        d.arc(B([x + s * (0.42 + dx), y + s * 0.3, x + s * (0.58 + dx), y + s * 0.4]), 20, 160, fill=LINE, width=5 * S)
    font = ImageFont.truetype(FONT, int(s * 0.28) * S)
    d.text(((x + s * 0.8) * S, (y - s * 0.02) * S), "z", font=font, fill=(255, 255, 255, 255), stroke_width=5 * S, stroke_fill=LINE)
    d.text(((x + s * 0.95) * S, (y - s * 0.2) * S), "z", font=font, fill=(255, 255, 255, 255), stroke_width=5 * S, stroke_fill=LINE)


def sick(d, x, y, s):
    d.ellipse(B([x + s * 0.05, y + s * 0.05, x + s * 0.95, y + s * 0.95]), fill=(170, 220, 120, 255), outline=LINE, width=8 * S)
    for dx in (0.32, 0.62):
        d.line(P([(x + s * (dx - 0.07), y + s * 0.36), (x + s * (dx + 0.07), y + s * 0.42)]), fill=LINE, width=6 * S)
    d.arc(B([x + s * 0.3, y + s * 0.58, x + s * 0.7, y + s * 0.8]), 200, 340, fill=LINE, width=7 * S)
    d.line(P([(x + s * 0.55, y + s * 0.62), (x + s * 0.95, y + s * 0.4)]), fill=LINE, width=20 * S)
    d.line(P([(x + s * 0.55, y + s * 0.62), (x + s * 0.95, y + s * 0.4)]), fill=(240, 240, 245, 255), width=12 * S)
    d.ellipse(B([x + s * 0.5, y + s * 0.57, x + s * 0.6, y + s * 0.67]), fill=(220, 40, 40, 255))


def florida(d, x, y, s):
    pts = [(0.05, 0.1), (0.55, 0.1), (0.6, 0.2), (0.75, 0.25), (0.85, 0.55), (0.9, 0.85), (0.8, 0.95), (0.65, 0.75), (0.55, 0.45), (0.4, 0.3), (0.1, 0.25)]
    d.polygon(P([(x + s * a, y + s * b) for a, b in pts]), fill=(250, 170, 80, 255), outline=LINE, width=8 * S)
    d.ellipse(B([x + s * 0.76, y + s * 0.85, x + s * 0.86, y + s * 0.95]), fill=(220, 50, 60, 255), outline=LINE, width=4 * S)


badge("lives.png", heart, "600.000")
badge("lives_en.png", heart, "600,000")
badge("lives_fr.png", heart, "600 000")
badge("deaths.png", paste_card("mosquito.png"), "600.000", tcol=(240, 70, 70, 255))
badge("deaths_en.png", paste_card("mosquito.png"), "600,000", tcol=(240, 70, 70, 255))
badge("deaths_fr.png", paste_card("mosquito.png"), "600 000", tcol=(240, 70, 70, 255))
badge("shark10.png", paste_card("shark.png"), "10", w=520)
badge("sleepy.png", sleepy_tree, w=340)
badge("malaria.png", sick, w=340)
badge("bee.png", paste_card("bee.png"), w=380)
badge("nature_fish.png", paste_card("fish_bird.png"), w=420)
badge("florida2021.png", florida, "2021", w=560)
print("world ok", sorted(os.listdir(STK)))
