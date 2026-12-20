import math, random, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))  # carpeta del canal
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(ROOT, "canal", "ejemplo", "cards")  # cambia "ejemplo" por el nombre de tu escena
os.makedirs(OUT, exist_ok=True)
LINE = (39, 25, 37, 255)
S = 2
def font(sz, bold=True):
    for f in (r"C:\Windows\Fonts\ariblk.ttf" if bold else r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\arialbd.ttf"):
        if os.path.exists(f): return ImageFont.truetype(f, sz)
    return ImageFont.load_default()

def new(w, h): im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def save(im, name, w, h): im.resize((w, h), Image.LANCZOS).save(os.path.join(OUT, name))
def rr(d, box, r, fill, lw=14): d.rounded_rectangle([v * S for v in box], r * S, fill=fill, outline=LINE, width=lw * S)

def scribble(d, x0, y0, w, rnd, col, lw=6, n=None):
    x = x0
    n = n or rnd.randint(4, 7)
    for _ in range(n):
        kind = rnd.random(); seg = rnd.randint(30, 70)
        if x + seg > x0 + w: break
        if kind < 0.35:
            pts = [(x + i * seg / 8, y0 + 14 * math.sin(i * 1.6 + rnd.random())) for i in range(9)]
            d.line([(px * S, py * S) for px, py in pts], fill=col, width=lw * S, joint="curve")
        elif kind < 0.55:
            d.line([((x) * S, (y0 - 18) * S), ((x + seg * .6) * S, (y0 - 18) * S)], fill=col, width=lw * S)
            d.line([((x) * S, (y0 + 18) * S), ((x + seg * .6) * S, (y0 + 18) * S)], fill=col, width=lw * S)
        elif kind < 0.75:
            d.arc([(x) * S, (y0 - 22) * S, (x + seg * .7) * S, (y0 + 22) * S], 30, 330, fill=col, width=lw * S)
        else:
            d.line([((x + seg * .3) * S, (y0 - 22) * S), ((x + seg * .3) * S, (y0 + 22) * S)], fill=col, width=lw * S)
            d.line([((x) * S, (y0) * S), ((x + seg * .6) * S, (y0) * S)], fill=col, width=lw * S)
        x += seg + 18

# 1 blackboard with two "problems"
im, d = new(1200, 660)
rr(d, (10, 10, 1190, 650), 30, (128, 84, 52, 255), 16)
rr(d, (50, 50, 1150, 610), 14, (44, 74, 62, 255), 10)
chalk = (236, 238, 226, 255); rnd = random.Random(3)
f = font(64)
d.text((90 * S, 80 * S), "1.", font=font(64 * S), fill=chalk)
d.text((90 * S, 340 * S), "2.", font=font(64 * S), fill=chalk)
for i, y in enumerate((130, 210, 290)):
    scribble(d, 190, y, 900, rnd, chalk, 7)
for y in (390, 470, 550):
    scribble(d, 190, y, 900, rnd, chalk, 7)
d.line([(560 * S, 330 * S), (1100 * S, 330 * S)], fill=(200, 205, 195, 160), width=3 * S)
save(im, "board.png", 1200, 660)

# 2 wall clock showing late
im, d = new(400, 400)
d.ellipse([20 * S, 20 * S, 380 * S, 380 * S], fill=(250, 246, 232, 255), outline=LINE, width=18 * S)
for k in range(12):
    a = math.radians(k * 30)
    d.line([((200 + 140 * math.sin(a)) * S, (200 - 140 * math.cos(a)) * S), ((200 + 160 * math.sin(a)) * S, (200 - 160 * math.cos(a)) * S)], fill=LINE, width=10 * S)
for ang, ln, lw in ((math.radians(9 * 30 + 10), 95, 16), (math.radians(4 * 30), 140, 10)):
    d.line([(200 * S, 200 * S), ((200 + ln * math.sin(ang)) * S, (200 - ln * math.cos(ang)) * S)], fill=(200, 50, 60, 255) if lw == 10 else LINE, width=lw * S)
d.ellipse([186 * S, 186 * S, 214 * S, 214 * S], fill=LINE)
save(im, "clock.png", 400, 400)

# 3 paper sheet with scribbles (pencil)
def paper(name, seed, crumpled=False):
    im, d = new(500, 640); rnd = random.Random(seed)
    pts = [(20, 20), (480, 30), (470, 620), (30, 610)] if not crumpled else [(30, 40), (250, 15), (470, 45), (455, 330), (480, 600), (240, 625), (25, 595), (45, 320)]
    d.polygon([(x * S, y * S) for x, y in pts], fill=(250, 248, 238, 255), outline=LINE, width=12 * S)
    for y in range(100, 580, 70):
        scribble(d, 60, y, 380, rnd, (60, 60, 90, 255), 5)
    save(im, name, 500, 640)
paper("paper.png", 7)
paper("paper2.png", 11)
paper("paper3.png", 19, True)

# 4 messy paper pile
im, d = new(900, 700); rnd = random.Random(5)
for i in range(14):
    cx, cy = 450 + rnd.randint(-260, 260), 640 - i * 38 - rnd.randint(0, 20)
    w, h = rnd.randint(320, 420), 70
    a = math.radians(rnd.uniform(-9, 9))
    pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    pts = [(cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)) for x, y in pts]
    col = rnd.choice([(250, 248, 238, 255), (240, 232, 205, 255), (236, 240, 248, 255)])
    d.polygon([(x * S, y * S) for x, y in pts], fill=col, outline=LINE, width=9 * S)
save(im, "pile.png", 900, 700)

# 5 night window
im, d = new(600, 700)
rr(d, (10, 10, 590, 690), 16, (120, 82, 58, 255), 16)
rr(d, (50, 50, 550, 650), 6, (30, 38, 92, 255), 10)
d.ellipse([360 * S, 100 * S, 470 * S, 210 * S], fill=(250, 240, 200, 255))
d.ellipse([395 * S, 90 * S, 495 * S, 200 * S], fill=(30, 38, 92, 255))
rnd = random.Random(2)
for _ in range(22):
    x, y = rnd.randint(70, 530), rnd.randint(70, 630); r = rnd.randint(3, 6)
    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=(240, 240, 210, 255))
d.line([(300 * S, 50 * S), (300 * S, 650 * S)], fill=LINE, width=14 * S)
d.line([(50 * S, 350 * S), (550 * S, 350 * S)], fill=LINE, width=14 * S)
save(im, "window.png", 600, 700)

# 6 binder labelled TESIS
im, d = new(560, 700)
rr(d, (20, 20, 540, 680), 26, (52, 92, 160, 255), 16)
d.rectangle([20 * S, 20 * S, 110 * S, 680 * S], fill=(36, 66, 120, 255))
d.line([(110 * S, 20 * S), (110 * S, 680 * S)], fill=LINE, width=12 * S)
rr(d, (170, 230, 500, 380), 10, (250, 246, 232, 255), 10)
ft = font(84 * S)
tw = d.textlength("TESIS", font=ft)
d.text(((335) * S - tw / 2, 250 * S), "TESIS", font=ft, fill=LINE)
save(im, "binder.png", 560, 700)

# 7 diploma
im, d = new(800, 560)
rr(d, (20, 20, 780, 540), 14, (250, 244, 222, 255), 14)
d.rectangle([60 * S, 60 * S, 740 * S, 500 * S], outline=(196, 160, 70, 255), width=8 * S)
ft = font(96 * S); tw = d.textlength("Ph.D.", font=ft)
d.text((400 * S - tw / 2, 110 * S), "Ph.D.", font=ft, fill=LINE)
rnd = random.Random(4)
for y in (300, 360):
    scribble(d, 160, y, 480, rnd, (90, 80, 90, 255), 5)
d.ellipse([560 * S, 360 * S, 700 * S, 500 * S], fill=(200, 50, 60, 255), outline=LINE, width=8 * S)
save(im, "diploma.png", 800, 560)

# 8 question mark
im, d = new(300, 420)
ft = font(380 * S); d.text((30 * S, -40 * S), "?", font=ft, fill=(255, 210, 60, 255), stroke_width=14 * S, stroke_fill=LINE)
save(im, "q.png", 300, 420)

# 9 calendar "6 semanas"
im, d = new(560, 640)
rr(d, (20, 60, 540, 620), 20, (250, 248, 238, 255), 14)
d.rectangle([20 * S, 60 * S, 540 * S, 190 * S], fill=(210, 64, 70, 255))
d.line([(20 * S, 190 * S), (540 * S, 190 * S)], fill=LINE, width=12 * S)
for x in (150, 410): d.rounded_rectangle([(x - 18) * S, 20 * S, (x + 18) * S, 110 * S], 10 * S, fill=(160, 160, 170, 255), outline=LINE, width=8 * S)
ft = font(250 * S); tw = d.textlength("6", font=ft)
d.text((280 * S - tw / 2, 220 * S), "6", font=ft, fill=LINE)
ft = font(64 * S); tw = d.textlength("SEMANAS", font=ft)
d.text((280 * S - tw / 2, 510 * S), "SEMANAS", font=ft, fill=(210, 64, 70, 255))
save(im, "calendar.png", 560, 640)
print("cards ok", sorted(os.listdir(OUT)))
