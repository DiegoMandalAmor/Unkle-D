"""Carteles SIN texto (solo numeros) para el short de los mosquitos. Sirven para es/en/fr.
Run: python make_cards.py  -> canal/mosquito/cards/ (y copia a en-mosquito / fr-mosquito si existen)."""
import math, os, random, shutil
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "canal", "mosquito", "cards")
os.makedirs(OUT, exist_ok=True)
LINE = (39, 25, 37, 255)
S = 2
rnd = random.Random(11)


def new(w, h):
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def save(im, name, w, h):
    im.resize((w, h), Image.LANCZOS).save(os.path.join(OUT, name))


def P(pts):
    return [(x * S, y * S) for x, y in pts]


def B(box):
    return [v * S for v in box]


def eye(d, x, y, r, dead=False, look=(0, 0)):
    if dead:
        d.line(P([(x - r, y - r), (x + r, y + r)]), fill=LINE, width=5 * S)
        d.line(P([(x - r, y + r), (x + r, y - r)]), fill=LINE, width=5 * S)
        return
    d.ellipse(B([x - r, y - r, x + r, y + r]), fill=(255, 255, 255, 255), outline=LINE, width=4 * S)
    p = r * 0.45
    d.ellipse(B([x + look[0] - p, y + look[1] - p, x + look[0] + p, y + look[1] + p]), fill=LINE)


def mosquito(d, cx, cy, s=1.0, body=(92, 84, 100, 255), female=False, male=False, dead=False, flip=False):
    """cartoon mosquito, side view, head to the left (flip -> right)"""
    f = -1 if flip else 1
    X = lambda x: cx + f * x * s
    Y = lambda y: cy + y * s
    # wings
    for dx, a in ((10, 0), (30, 12)):
        d.ellipse(B([min(X(dx - 10), X(dx + 110)), Y(-120 - a), max(X(dx - 10), X(dx + 110)), Y(-40 - a)]),
                  fill=(210, 235, 250, 150), outline=LINE, width=4 * S)
    # legs
    for lx, k in ((-10, -1), (10, 0), (30, 1)):
        pts = [(X(lx), Y(10)), (X(lx + 30 * k - 25), Y(60)), (X(lx + 30 * k - 40), Y(120))]
        d.line(P(pts), fill=LINE, width=5 * S, joint="curve")
    # abdomen
    abd = [(X(20), Y(-20)), (X(150), Y(-30)), (X(175), Y(0)), (X(150), Y(25)), (X(20), Y(20))]
    d.polygon(P(abd), fill=body, outline=LINE, width=6 * S)
    for k in range(3):
        sx = X(55 + k * 35)
        d.line(P([(sx, Y(-24)), (sx, Y(22))]), fill=(60, 50, 70, 255), width=4 * S)
    # thorax + head
    d.ellipse(B([min(X(-30), X(40)), Y(-35), max(X(-30), X(40)), Y(30)]), fill=body, outline=LINE, width=6 * S)
    hx, hy = X(-55), Y(-20)
    d.ellipse(B([hx - 34 * s, hy - 32 * s, hx + 34 * s, hy + 32 * s]), fill=body, outline=LINE, width=6 * S)
    # proboscis
    d.line(P([(X(-85), Y(-10)), (X(-170), Y(30))]), fill=LINE, width=6 * S)
    eye(d, X(-62), Y(-28), 16 * s, dead, (f * -4 * s, 0))
    if female:
        for k in range(3):
            d.line(P([(X(-70 + k * 8), Y(-44)), (X(-76 + k * 10), Y(-58))]), fill=LINE, width=4 * S)
        d.polygon(P([(X(-40), Y(-58)), (X(-20), Y(-72)), (X(-20), Y(-44))]), fill=(240, 90, 150, 255), outline=LINE, width=3 * S)
        d.polygon(P([(X(-40), Y(-58)), (X(-60), Y(-72)), (X(-60), Y(-44))]), fill=(240, 90, 150, 255), outline=LINE, width=3 * S)
    if male:
        for k in (-1, 1):
            base = (X(-60), Y(-48))
            tip = (X(-60 + 20 * k), Y(-110))
            d.line(P([base, tip]), fill=LINE, width=4 * S)
            for t in range(1, 6):
                mx = base[0] + (tip[0] - base[0]) * t / 6
                my = base[1] + (tip[1] - base[1]) * t / 6
                d.line(P([(mx - 10 * s, my), (mx + 10 * s, my)]), fill=LINE, width=2 * S)


# 1 big mosquito (hero card, close-ups)
im, d = new(700, 460)
mosquito(d, 380, 260, 1.6)
save(im, "mosquito.png", 700, 460)

# 2 small mosquito for the hook (between the hands)
im, d = new(380, 260)
mosquito(d, 210, 140, 0.85)
save(im, "mosquito_small.png", 380, 260)

# 3 female (pink bow + lashes) with a blood drop
im, d = new(700, 460)
mosquito(d, 380, 260, 1.6, body=(140, 90, 120, 255), female=True)
d.polygon(P([(110, 360), (90, 400), (130, 400)]), fill=(210, 30, 40, 255))
d.ellipse(B([88, 385, 132, 430]), fill=(210, 30, 40, 255), outline=LINE, width=4 * S)
save(im, "mosquito_f.png", 700, 460)

# 4 male drinking from a flower
im, d = new(640, 620)
d.line(P([(150, 610), (170, 420)]), fill=LINE, width=18 * S)
d.line(P([(150, 610), (170, 420)]), fill=(80, 160, 70, 255), width=10 * S)
for a in range(0, 360, 60):
    r = math.radians(a)
    x, y = 170 + 62 * math.cos(r), 380 + 62 * math.sin(r)
    d.ellipse(B([x - 46, y - 46, x + 46, y + 46]), fill=(250, 130, 170, 255), outline=LINE, width=6 * S)
d.ellipse(B([130, 340, 210, 420]), fill=(255, 210, 60, 255), outline=LINE, width=6 * S)
mosquito(d, 400, 300, 1.15, body=(110, 120, 130, 255), male=True)
save(im, "flower_male.png", 640, 620)

# 5 dead female (X eyes, upside down feel)
im, d = new(700, 460)
mosquito(d, 380, 240, 1.6, body=(140, 90, 120, 255), female=True, dead=True)
im = im.rotate(180, expand=False)
save(im, "mosquito_dead.png", 700, 460)

# 6 shark
im, d = new(760, 420)
body = [(40, 230), (180, 150), (420, 130), (600, 170), (700, 120), (680, 230), (720, 330), (600, 270), (420, 300), (180, 290)]
d.polygon(P(body), fill=(120, 140, 160, 255), outline=LINE, width=12 * S)
d.polygon(P([(60, 240), (180, 280), (420, 292), (500, 262), (300, 250)]), fill=(235, 238, 242, 255))
d.polygon(P([(360, 135), (420, 20), (470, 145)]), fill=(120, 140, 160, 255), outline=LINE, width=10 * S)
d.polygon(P([(300, 270), (360, 360), (400, 285)]), fill=(120, 140, 160, 255), outline=LINE, width=10 * S)
eye(d, 160, 200, 18)
for k in range(6):
    x = 70 + k * 22
    d.polygon(P([(x, 238), (x + 10, 256), (x + 20, 240)]), fill=(255, 255, 255, 255), outline=LINE, width=3 * S)
d.line(P([(60, 236), (200, 246)]), fill=LINE, width=6 * S)
save(im, "shark.png", 760, 420)


def fish(d, cx, cy, s, col, sad=True):
    d.polygon(P([(cx + 70 * s, cy), (cx + 130 * s, cy - 45 * s), (cx + 130 * s, cy + 45 * s)]), fill=col, outline=LINE, width=6 * S)
    d.ellipse(B([cx - 90 * s, cy - 55 * s, cx + 90 * s, cy + 55 * s]), fill=col, outline=LINE, width=7 * S)
    eye(d, cx - 45 * s, cy - 12 * s, 14 * s)
    if sad:
        d.arc(B([cx - 80 * s, cy + 10 * s, cx - 40 * s, cy + 40 * s]), 200, 340, fill=LINE, width=5 * S)


def bird(d, cx, cy, s, col):
    d.ellipse(B([cx - 80 * s, cy - 70 * s, cx + 80 * s, cy + 70 * s]), fill=col, outline=LINE, width=7 * S)
    d.polygon(P([(cx - 75 * s, cy - 10 * s), (cx - 130 * s, cy + 5 * s), (cx - 75 * s, cy + 20 * s)]), fill=(250, 180, 50, 255), outline=LINE, width=5 * S)
    d.chord(B([cx - 20 * s, cy - 20 * s, cx + 70 * s, cy + 50 * s]), 0, 180, fill=tuple(max(0, c - 40) for c in col[:3]) + (255,), outline=LINE, width=5 * S)
    eye(d, cx - 35 * s, cy - 25 * s, 13 * s)
    d.arc(B([cx - 50 * s, cy + 5 * s, cx - 20 * s, cy + 25 * s]), 200, 340, fill=LINE, width=4 * S)
    for k in (-1, 1):
        d.line(P([(cx + 15 * k * s, cy + 65 * s), (cx + 15 * k * s, cy + 110 * s)]), fill=LINE, width=5 * S)


# 7 hungry fish + bird (empty plate feel)
im, d = new(760, 440)
fish(d, 220, 300, 1.2, (250, 150, 60, 255))
bird(d, 560, 190, 1.1, (90, 160, 230, 255))
save(im, "fish_bird.png", 760, 440)

# 8 other insects take their place: beetle + fly + dragonfly
im, d = new(760, 440)
d.ellipse(B([60, 200, 280, 400]), fill=(70, 170, 110, 255), outline=LINE, width=8 * S)
d.line(P([(170, 200), (170, 400)]), fill=LINE, width=6 * S)
d.ellipse(B([130, 150, 210, 220]), fill=(50, 120, 80, 255), outline=LINE, width=6 * S)
eye(d, 155, 180, 10); eye(d, 185, 180, 10)
for k in range(3):
    y = 260 + k * 45
    d.line(P([(70, y), (25, y + 20)]), fill=LINE, width=6 * S)
    d.line(P([(270, y), (315, y + 20)]), fill=LINE, width=6 * S)
# dragonfly
d.line(P([(380, 120), (700, 120)]), fill=LINE, width=26 * S)
d.line(P([(380, 120), (700, 120)]), fill=(80, 120, 220, 255), width=16 * S)
for a in (-1, 1):
    d.ellipse(B([430, 120 + a * 10 - (60 if a < 0 else -10), 560, 120 + a * 10 + (10 if a < 0 else 60)]), fill=(210, 235, 250, 150), outline=LINE, width=4 * S)
d.ellipse(B([340, 90, 400, 150]), fill=(80, 120, 220, 255), outline=LINE, width=6 * S)
eye(d, 360, 112, 12)
# fly
d.ellipse(B([470, 280, 640, 400]), fill=(70, 70, 80, 255), outline=LINE, width=7 * S)
d.ellipse(B([500, 210, 600, 300]), fill=(210, 235, 250, 150), outline=LINE, width=4 * S)
eye(d, 485, 320, 20, look=(-5, 0))
save(im, "insects.png", 760, 440)

# 9 caribou (stands on the ground; bottom edge = hooves)
im, d = new(820, 760)
BR = (150, 105, 70, 255)
for x in (240, 300, 540, 600):
    d.line(P([(x, 470), (x, 750)]), fill=LINE, width=34 * S)
    d.line(P([(x, 470), (x, 745)]), fill=BR, width=22 * S)
d.ellipse(B([190, 320, 660, 540]), fill=BR, outline=LINE, width=12 * S)
d.ellipse(B([210, 400, 420, 520]), fill=(235, 225, 205, 255))
d.polygon(P([(230, 380), (150, 250), (210, 230), (290, 360)]), fill=BR, outline=LINE, width=10 * S)
d.ellipse(B([80, 200, 230, 290]), fill=BR, outline=LINE, width=10 * S)
d.ellipse(B([70, 230, 110, 260]), fill=LINE)
eye(d, 160, 230, 14)
for k in (-1, 1):  # antlers
    bx = 170 + 30 * k
    pts = [(bx, 205), (bx + 25 * k, 120), (bx + 60 * k, 40)]
    d.line(P(pts), fill=LINE, width=20 * S, joint="curve")
    d.line(P(pts), fill=(225, 205, 160, 255), width=10 * S, joint="curve")
    for t, (mx, my) in enumerate(pts[1:]):
        d.line(P([(mx, my), (mx + 45 * k, my - 30)]), fill=LINE, width=16 * S)
        d.line(P([(mx, my), (mx + 45 * k, my - 30)]), fill=(225, 205, 160, 255), width=7 * S)
d.polygon(P([(640, 380), (700, 360), (660, 420)]), fill=(235, 225, 205, 255), outline=LINE, width=6 * S)
save(im, "caribou.png", 820, 760)

# 10 swarm cloud (mini mosquitoes)
im, d = new(700, 500)
for _ in range(70):
    x, y = rnd.gauss(350, 140), rnd.gauss(250, 95)
    if 20 < x < 680 and 20 < y < 480:
        mosquito(d, x, y, rnd.uniform(0.12, 0.2), flip=rnd.random() < 0.5)
save(im, "swarm.png", 700, 500)

# 11 open box with modified mosquitoes flying out
im, d = new(560, 560)
d.polygon(P([(90, 300), (470, 300), (450, 540), (110, 540)]), fill=(210, 160, 100, 255), outline=LINE, width=12 * S)
d.polygon(P([(90, 300), (20, 220), (210, 230), (250, 300)]), fill=(230, 185, 120, 255), outline=LINE, width=10 * S)
d.polygon(P([(470, 300), (540, 220), (350, 230), (310, 300)]), fill=(230, 185, 120, 255), outline=LINE, width=10 * S)
d.rounded_rectangle(B([220, 380, 340, 460]), 10 * S, fill=(120, 200, 120, 255), outline=LINE, width=6 * S)
d.line(P([(250, 420), (275, 445), (315, 395)]), fill=LINE, width=10 * S)
for x, y, s in ((140, 150, 0.45), (280, 90, 0.5), (420, 140, 0.45), (210, 40, 0.35), (380, 30, 0.35)):
    mosquito(d, x, y, s, body=(90, 170, 120, 255), male=True, flip=x > 280)
save(im, "box_mosq.png", 560, 560)

# 12 flower bush for the park
im, d = new(600, 360)
for x, y, r in ((150, 230, 120), (300, 190, 150), (450, 230, 120)):
    d.ellipse(B([x - r, y - r, x + r, y + r]), fill=(80, 160, 80, 255), outline=LINE, width=10 * S)
d.rectangle(B([40, 300, 560, 360]), fill=(80, 160, 80, 255))
for _ in range(14):
    x, y = rnd.randint(70, 530), rnd.randint(90, 300)
    col = rnd.choice([(250, 130, 170, 255), (255, 220, 70, 255), (255, 255, 255, 255)])
    d.ellipse(B([x - 18, y - 18, x + 18, y + 18]), fill=col, outline=LINE, width=4 * S)
save(im, "bush.png", 600, 360)

# 13 the big number (digits only, same in every language except the separator)
def number(txt, name):
    font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 230 * S)
    l, t, r, b = font.getbbox(txt)
    w, h = (r - l) // S + 80, (b - t) // S + 80
    im, d = new(w, h)
    d.text((40 * S - l, 40 * S - t), txt, font=font, fill=(255, 214, 64, 255), stroke_width=14 * S, stroke_fill=LINE)
    save(im, name, w, h)


number("600.000", "n600k.png")
number("600,000", "n600k_en.png")
number("600 000", "n600k_fr.png")

# 14 bed blanket pattern is a box; mosquito wall-poster for the bedroom (none needed)

for lang in ("en-mosquito", "fr-mosquito"):
    dst = os.path.join(ROOT, "canal", lang, "cards")
    if os.path.isdir(os.path.dirname(dst)):
        os.makedirs(dst, exist_ok=True)
        for f in os.listdir(OUT):
            shutil.copy(os.path.join(OUT, f), dst)
print("cards ok", sorted(os.listdir(OUT)))
