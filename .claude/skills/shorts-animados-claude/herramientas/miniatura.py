"""Miniatura de Short (1080x1920) con el titulo DENTRO de la zona segura.

Uso:
  PY miniatura.py cuadro.png salida.jpg "LINEA 1" "LINEA 2" [bajar_escena_px] [alto_titulo]

- El cuadro se saca del render SIN audio (canal/<escena>/out/picture.mp4), por ejemplo:
    ffmpeg -ss 0.3 -i canal/<escena>/out/picture.mp4 -frames:v 1 cuadro.png
- Borra el subtitulo quemado (palabra blanca al centro, y~1345) con inpaint.
- Titulo chico (linea 1 blanca, linea 2 amarilla) entre y=330 y y=600: asi entra
  en el recorte del feed de Shorts y no lo tapan los botones ni los bordes.
- bajar_escena_px: baja la escena para que el titulo no tape al personaje (relleno en espejo).
Pedido del usuario (15-nov-2026): letras mas chicas y mas abajo.
"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

src, out, l1, l2 = sys.argv[1:5]
shift = int(sys.argv[5]) if len(sys.argv) > 5 else 0
TY = int(sys.argv[6]) if len(sys.argv) > 6 else 340   # alto del titulo (340 = arriba de la zona segura)
LINE = (39, 25, 37)
FONT = "C:/Windows/Fonts/arialbd.ttf"

img = cv2.imread(src)
H, W = img.shape[:2]

# 1) borrar el subtitulo quemado
x0, x1, y0, y1 = 280, 800, 1280, 1410
band = img[y0:y1, x0:x1]
white = np.all(band > 238, axis=2).astype(np.uint8) * 255
mask = np.zeros((H, W), np.uint8)
# the word has a thick dark outline/shadow: near the white letters, take white AND dark pixels
near = cv2.dilate(white, np.ones((29, 29), np.uint8)) > 0
dark = band.astype(int).sum(axis=2) < 260
m = ((white > 0) | (near & dark)).astype(np.uint8) * 255
mask[y0:y1, x0:x1] = cv2.dilate(m, np.ones((7, 7), np.uint8))
img = cv2.inpaint(img, mask, 9, cv2.INPAINT_TELEA)

# 2) bajar la escena
if shift:
    pad = cv2.copyMakeBorder(img, shift, 0, 0, 0, cv2.BORDER_REFLECT)
    img = pad[:H]

im = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

# 3) banda oscura suave detras del titulo
band = Image.new("RGBA", (W, 520), (0, 0, 0, 0))
db = ImageDraw.Draw(band)
for y in range(520):
    a = int(170 * np.sin(np.pi * y / 520) ** 0.7)
    db.line([(0, y), (W, y)], fill=(18, 10, 30, a))
im.paste(band, (0, TY - 120), band)

d = ImageDraw.Draw(im)


def fit(txt, size, maxw=860):
    f = ImageFont.truetype(FONT, size)
    while f.getlength(txt) > maxw and size > 50:
        size -= 3
        f = ImageFont.truetype(FONT, size)
    return f


def center(txt, y, font, col):
    x = (W - font.getlength(txt)) / 2
    d.text((x, y), txt, font=font, fill=col, stroke_width=10, stroke_fill=LINE)


f1, f2 = fit(l1, 92), fit(l2, 116)
center(l1, TY, f1, (255, 255, 255))
center(l2, TY + f1.size + 28, f2, (255, 214, 64))
im.convert("RGB").save(out, quality=94)
print(out, im.size)
