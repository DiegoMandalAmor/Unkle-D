"""Texto del gancho (primeros ~2 s), compacto y centrado.
Uso: python make_hook.py "LINEA 1|LINEA 2" salida.png [tamano=78]
La ultima linea sale en amarillo."""
import sys
from PIL import Image, ImageDraw, ImageFont
lines, out = sys.argv[1].split("|"), sys.argv[2]
size = int(sys.argv[3]) if len(sys.argv) > 3 else 78
font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", size)
lh = int(size * 1.18)
W = int(max(font.getlength(l) for l in lines)) + 60
im = Image.new("RGBA", (W, lh * len(lines) + 40), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
for k, ln in enumerate(lines):
    x = (W - font.getlength(ln)) / 2
    d.text((x, 20 + k * lh), ln, font=font, fill=(255, 214, 64, 255) if k == len(lines) - 1 else (255, 255, 255, 255),
           stroke_width=max(6, size // 10), stroke_fill=(39, 25, 37, 255))
im.save(out)
print(out, im.size)
