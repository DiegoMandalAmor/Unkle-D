"""Miniatura del short de la Tierra (1080x1920): Brainy en shock en la playa y la Tierra frenando detrás.
Usa los pasos de _kit/herramientas/miniatura.py (borrar subtítulo, banda y título en la zona segura).
Uso: python3 make_thumb.py"""
import os, subprocess
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PIC = os.path.join(ROOT, "canal", "tierra-gira", "out", "picture.mp4")
EARTH = os.path.join(ROOT, "canal", "puppets", "o_tierra", "faces", "frena.png")
OUT = os.path.join(HERE, "Miniatura_Que_pasaria_si_la_Tierra_dejara_de_girar.jpg")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
L1, L2 = "¡LA TIERRA", "FRENÓ!"
T, ZOOM, CX, CY, DOWN = 5.5, 1.3, 540, 760, 330      # cuadro, zoom sobre Brainy, bajar escena
LINE = (39, 25, 37)
TY = 340
SHIFTX = 130                                            # Brainy a la izquierda, la Tierra a la derecha

tmp = os.path.join(HERE, "_thumb_frame.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(T), "-i", PIC, "-frames:v", "1", tmp], check=True)
img = cv2.imread(tmp)
os.remove(tmp)
H, W = img.shape[:2]

# 1) borrar el subtitulo quemado (igual que miniatura.py)
x0, x1, y0, y1 = 280, 800, 1280, 1410
band = img[y0:y1, x0:x1]
white = np.all(band > 238, axis=2).astype(np.uint8) * 255
near = cv2.dilate(white, np.ones((29, 29), np.uint8)) > 0
dark = band.astype(int).sum(axis=2) < 260
m = ((white > 0) | (near & dark)).astype(np.uint8) * 255
mask = np.zeros((H, W), np.uint8)
mask[y0:y1, x0:x1] = cv2.dilate(m, np.ones((7, 7), np.uint8))
img = cv2.inpaint(img, mask, 9, cv2.INPAINT_TELEA)

# 2) acercar a Brainy y bajar la escena (relleno en espejo arriba)
M = np.float32([[ZOOM, 0, CX - ZOOM * CX - SHIFTX], [0, ZOOM, CY + DOWN - ZOOM * CY]])
img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
scene = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).convert("RGBA")
# tapar el borde en espejo de arriba con cielo
top = int(CY + DOWN - ZOOM * CY) + 10
skyc = (18, 10, 30)
grad = Image.new("RGBA", (W, top + 160), (0, 0, 0, 0))
dg = ImageDraw.Draw(grad)
for y in range(top + 160):
    a = 255 if y < top else int(255 * (1 - (y - top) / 160))
    dg.line([(0, y), (W, y)], fill=(int(skyc[0]), int(skyc[1]), int(skyc[2]), a))
scene.alpha_composite(grad)

# 3) la Tierra frenando, detrás de Brainy (va encima del fondo pero Brainy se vuelve a pegar encima)
earth = Image.open(EARTH).convert("RGBA")
ES = 430
earth = earth.resize((ES, ES), Image.LANCZOS)
sky = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sky.alpha_composite(earth, (W - ES - 10, 640))
# máscara de Brainy: su rosa, guantes, piernas y tenis dentro de su caja
bx0, by0, bx1, by1 = 100, 600, 720, 1260
crop = np.array(scene.convert("RGB"))[by0:by1, bx0:bx1].astype(int)
r, g, b = crop[..., 0], crop[..., 1], crop[..., 2]
pink = (r > 200) & (g < 190) & (b > 140) & (r - g > 40)
whiteg = (r > 225) & (g > 225) & (b > 225)
dark2 = (r + g + b) < 200
redsh = (r > 170) & (g < 90) & (b < 90)
core = cv2.morphologyEx((pink | redsh).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
near_b = cv2.dilate(core, np.ones((45, 45), np.uint8)) > 0
bm = ((core > 0) | (near_b & (whiteg | dark2))).astype(np.uint8) * 255
bm = cv2.morphologyEx(bm, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
full = np.zeros((H, W), np.uint8)
full[by0:by1, bx0:bx1] = bm
bmask = Image.fromarray(full).filter(ImageFilter.GaussianBlur(1.2))
brainy = scene.copy()
brainy.putalpha(bmask)
im = scene.copy()
im.alpha_composite(sky)
im.alpha_composite(brainy)

# 4) banda oscura suave y título
bandi = Image.new("RGBA", (W, 520), (0, 0, 0, 0))
db = ImageDraw.Draw(bandi)
for y in range(520):
    db.line([(0, y), (W, y)], fill=(18, 10, 30, int(170 * np.sin(np.pi * y / 520) ** 0.7)))
im.alpha_composite(bandi, (0, TY - 120))
d = ImageDraw.Draw(im)


def fit(txt, size, maxw=860):
    f = ImageFont.truetype(FONT, size)
    while f.getlength(txt) > maxw and size > 50:
        size -= 3
        f = ImageFont.truetype(FONT, size)
    return f


def center(txt, y, font, col):
    d.text(((W - font.getlength(txt)) / 2, y), txt, font=font, fill=col, stroke_width=10, stroke_fill=LINE)


f1, f2 = fit(L1, 92), fit(L2, 116)
center(L1, TY, f1, (255, 255, 255))
center(L2, TY + f1.size + 28, f2, (255, 214, 64))
im.convert("RGB").save(OUT, quality=94)
print(OUT, im.size)
