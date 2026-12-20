"""Mundo propio del short "¿Qué pasaría si la Tierra dejara de girar?" (Brain Snack).
Dibuja con PIL la utilería (carteles sin texto), los stickers, el gancho y el remate final.
Uso: python3 make_world.py   -> canal/tierra-gira/cards/*.png y stickers/ hook_es.png outro_es.png aquí."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CARDS = os.path.join(ROOT, "canal", "tierra-gira", "cards")
STK = os.path.join(HERE, "stickers")
os.makedirs(CARDS, exist_ok=True); os.makedirs(STK, exist_ok=True)
INK = (39, 25, 37, 255)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
K = 2  # se dibuja al doble y se reduce (bordes suaves)


def new(w, h):
    im = Image.new("RGBA", (w * K, h * K), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def P(pts):
    return [(x * K, y * K) for x, y in pts]


def B(b):
    return [v * K for v in b]


def save(im, name, w, h, folder=CARDS):
    im.resize((w, h), Image.LANCZOS).save(os.path.join(folder, name))


LW = 7 * K  # grosor de linea

# ---------------------------------------------------------------- palmera
im, d = new(700, 1200)
trunk = []
for i in range(13):
    t = i / 12
    trunk.append((350 + 90 * math.sin(t * 2.2) - 60 * t, 1180 - t * 820))
for i in range(12):
    (x0, y0), (x1, y1) = trunk[i], trunk[i + 1]
    w0, w1 = 46 - i * 1.6, 46 - (i + 1) * 1.6
    seg = [(x0 - w0, y0), (x0 + w0, y0), (x1 + w1, y1 - 6), (x1 - w1, y1 - 6)]
    d.polygon(P(seg), fill=(176, 118, 64, 255), outline=INK, width=LW // 2)
    d.line(P([(x1 - w1, y1 + 4), (x1 + w1, y1 + 4)]), fill=(120, 76, 40, 255), width=K * 4)
tx, ty = trunk[-1]
for ang in [-170, -135, -100, -60, -25, 10]:
    a = math.radians(ang)
    L = 330
    ex, ey = tx + L * math.cos(a), ty + L * math.sin(a) * 0.55 + 120
    mx, my = tx + L * 0.5 * math.cos(a), ty - 70 + L * 0.5 * math.sin(a) * 0.4
    nx, ny = -(ey - ty), (ex - tx)
    n = math.hypot(nx, ny); nx, ny = nx / n * 105, ny / n * 105
    leaf = [(tx, ty), (mx + nx, my + ny), (ex, ey), (mx - nx * 0.4, my - ny * 0.4)]
    d.polygon(P(leaf), fill=(72, 170, 76, 255), outline=INK, width=LW)
    d.line(P([(tx, ty), (mx, my), (ex, ey)]), fill=(40, 120, 50, 255), width=K * 4)
for cx, cy in [(tx - 22, ty + 26), (tx + 20, ty + 30), (tx, ty + 52)]:
    d.ellipse(B([cx - 24, cy - 24, cx + 24, cy + 24]), fill=(122, 78, 42, 255), outline=INK, width=LW // 2)
save(im, "palm.png", 700, 1200)

# ---------------------------------------------------------------- auto rojo
im, d = new(800, 420)
d.rounded_rectangle(B([40, 170, 760, 330]), 50 * K, fill=(232, 56, 52, 255), outline=INK, width=LW)
d.polygon(P([(190, 175), (260, 60), (540, 60), (630, 175)]), fill=(232, 56, 52, 255), outline=INK, width=LW)
d.polygon(P([(230, 170), (285, 85), (395, 85), (395, 170)]), fill=(170, 220, 250, 255), outline=INK, width=LW // 2)
d.polygon(P([(420, 170), (420, 85), (525, 85), (590, 170)]), fill=(170, 220, 250, 255), outline=INK, width=LW // 2)
for cx in (210, 600):
    d.ellipse(B([cx - 75, 255, cx + 75, 405]), fill=(50, 40, 48, 255), outline=INK, width=LW)
    d.ellipse(B([cx - 32, 298, cx + 32, 362]), fill=(200, 200, 210, 255), outline=INK, width=LW // 2)
d.ellipse(B([715, 205, 750, 240]), fill=(255, 230, 120, 255), outline=INK, width=K * 3)
save(im, "car.png", 800, 420)

# ---------------------------------------------------------------- vaca
im, d = new(760, 560)
d.ellipse(B([120, 140, 600, 420]), fill=(250, 250, 248, 255), outline=INK, width=LW)
for x, y, r in [(260, 230, 60), (430, 300, 50), (520, 210, 40)]:
    d.ellipse(B([x - r, y - r * 0.8, x + r, y + r * 0.8]), fill=(50, 40, 48, 255))
for x in (200, 300, 430, 520):
    d.rounded_rectangle(B([x - 22, 380, x + 22, 520]), 10 * K, fill=(250, 250, 248, 255), outline=INK, width=LW // 2)
    d.rectangle(B([x - 22, 495, x + 22, 525]), fill=(70, 55, 60, 255), outline=INK, width=K * 3)
d.ellipse(B([560, 110, 740, 280]), fill=(250, 250, 248, 255), outline=INK, width=LW)
d.ellipse(B([590, 210, 740, 300]), fill=(255, 182, 196, 255), outline=INK, width=LW // 2)
for x in (625, 700):
    d.ellipse(B([x - 26, 150, x + 26, 202]), fill=(255, 255, 255, 255), outline=INK, width=K * 3)
    d.ellipse(B([x - 8, 168, x + 12, 190]), fill=INK)
d.polygon(P([(580, 120), (560, 60), (610, 105)]), fill=(240, 220, 170, 255), outline=INK, width=K * 3)
d.polygon(P([(720, 120), (745, 60), (700, 105)]), fill=(240, 220, 170, 255), outline=INK, width=K * 3)
save(im, "cow.png", 760, 560)

# ---------------------------------------------------------------- báscula
im, d = new(640, 300)
d.rounded_rectangle(B([20, 60, 620, 280]), 40 * K, fill=(245, 245, 250, 255), outline=INK, width=LW)
d.rounded_rectangle(B([220, 95, 420, 175]), 18 * K, fill=(40, 60, 70, 255), outline=INK, width=LW // 2)
d.line(P([(320, 165), (360, 112)]), fill=(255, 90, 80, 255), width=K * 6)
save(im, "scale.png", 640, 300)

# ---------------------------------------------------------------- cielo de estrellas (pared del espacio)
W, H = 2400, 1200
im = Image.new("RGBA", (W, H), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(18 + 20 * t), int(22 + 18 * t), int(64 + 40 * t), 255))
rnd = random.Random(7)
for _ in range(420):
    x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.choice([1.5, 2, 2.5, 3.5])
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 220, 255))
for _ in range(14):
    x, y, s = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(9, 16)
    d.polygon([(x, y - s), (x + s * 0.25, y - s * 0.25), (x + s, y), (x + s * 0.25, y + s * 0.25), (x, y + s),
               (x - s * 0.25, y + s * 0.25), (x - s, y), (x - s * 0.25, y - s * 0.25)], fill=(255, 236, 140, 255))
im.convert("RGB").save(os.path.join(CARDS, "stars.jpg"), quality=92)

# ---------------------------------------------------------------- planeta sin giro: océanos en los polos, continente en el centro
im, d = new(900, 900)
cx, cy, R = 450, 450, 400
mask = Image.new("L", (900 * K, 900 * K), 0)
ImageDraw.Draw(mask).ellipse(B([cx - R, cy - R, cx + R, cy + R]), fill=255)
layer = Image.new("RGBA", (900 * K, 900 * K), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
ld.rectangle(B([0, 0, 900, 900]), fill=(60, 140, 225, 255))               # océano
band = []
for i in range(41):
    x = cx - R - 20 + i * (2 * R + 40) / 40
    band.append((x, cy - 150 + 34 * math.sin(i * 0.9)))
for i in range(40, -1, -1):
    x = cx - R - 20 + i * (2 * R + 40) / 40
    band.append((x, cy + 150 + 30 * math.cos(i * 0.8)))
ld.polygon(P(band), fill=(110, 180, 80, 255), outline=INK, width=LW // 2)   # megacontinente
for x, y, r in [(330, 430, 60), (560, 470, 80), (450, 400, 40)]:
    ld.ellipse(B([x - r, y - r * 0.6, x + r, y + r * 0.6]), fill=(170, 140, 80, 255))  # desierto
ld.ellipse(B([cx - 120, cy - R - 10, cx + 120, cy - R + 45]), fill=(240, 248, 255, 255))
ld.ellipse(B([cx - 120, cy + R - 45, cx + 120, cy + R + 10]), fill=(240, 248, 255, 255))
im.paste(layer, (0, 0), mask)
d.ellipse(B([cx - R, cy - R, cx + R, cy + R]), outline=INK, width=LW * 2)
d.line(P([(cx - R - 40, cy), (cx + R + 40, cy)]), fill=(255, 214, 64, 255), width=K * 8)  # ecuador
save(im, "earth_nospin.png", 900, 900)

# ---------------------------------------------------------------- textos (gancho, stickers, remate)
YEL, WHITE = (255, 214, 64, 255), (255, 255, 255, 255)


def text_png(lines, size, out, colors=None, stroke=None, folder=HERE):
    font = ImageFont.truetype(FONT, size)
    lh = int(size * 1.18)
    stroke = stroke or max(6, size // 10)
    W = int(max(font.getlength(l) for l in lines)) + 2 * stroke + 40
    im = Image.new("RGBA", (W, lh * len(lines) + 2 * stroke + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for k, ln in enumerate(lines):
        col = (colors or [WHITE] * (len(lines) - 1) + [YEL])[k]
        d.text(((W - font.getlength(ln)) / 2, stroke + 10 + k * lh), ln, font=font, fill=col,
               stroke_width=stroke, stroke_fill=INK)
    im.save(os.path.join(folder, out))
    return im.size


def badge(name, big, small=None, w=560):
    fb = ImageFont.truetype(FONT, 86)
    fs = ImageFont.truetype(FONT, 40)
    h = 200 if small else 150
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, w - 6, h - 6], 36, fill=(255, 255, 255, 240), outline=INK, width=8)
    y = 18
    if small:
        d.text(((w - fs.getlength(small)) / 2, y), small, font=fs, fill=INK); y += 52
    d.text(((w - fb.getlength(big)) / 2, y), big, font=fb, fill=(255, 196, 0, 255), stroke_width=6, stroke_fill=INK)
    im.save(os.path.join(STK, name))


text_png(["¿Y SI LA TIERRA", "DEJA DE GIRAR?"], 78, "hook_es.png")
text_png(["¡¿ESPERA…", "QUÉ?!"], 120, "outro_es.png")
badge("speed.png", "1.670 km/h", "TU VELOCIDAD AHORA", 640)
badge("tornado.png", "×3", "EL PEOR TORNADO")
badge("continent.png", "¡NUEVO!", "CONTINENTE")
badge("weight.png", "+0,3 %", "TU PESO")
badge("day.png", "365 DÍAS", "1 DÍA =")
print("mundo listo:", sorted(os.listdir(CARDS)), sorted(os.listdir(STK)))
