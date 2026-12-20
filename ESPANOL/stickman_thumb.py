"""Thumbnail 1080x1920 from a clean keyframe + big 2-line title at the top.

usage: python3 ESPANOL/stickman_thumb.py <frame.png> <out.jpg> "LINE 1" "LINE 2" [shift_y]
shift_y moves the picture down (px) so the title does not cover the characters.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

src, out, l1, l2 = sys.argv[1:5]
shift = int(sys.argv[5]) if len(sys.argv) > 5 else 0
W, H = 1080, 1920
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

im = Image.open(src).convert("RGB")
im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
canvas = Image.new("RGB", (W, H))
top = (im.height - H) // 2 - shift
canvas.paste(im.crop((0, max(0, top), W, max(0, top) + H)), (0, max(0, -top)))
if top < 0:  # fill the gap on top with the picture's own top row, stretched
    canvas.paste(im.crop((0, 0, W, 1)).resize((W, -top)), (0, 0))

# dark gradient behind the title
band = Image.new("RGBA", (W, 760), (0, 0, 0, 0))
d = ImageDraw.Draw(band)
for y in range(760):
    d.line([(0, y), (W, y)], fill=(0, 0, 0, int(200 * (1 - y / 760) ** 1.3)))
canvas = canvas.convert("RGBA")
canvas.alpha_composite(band, (0, 0))

d = ImageDraw.Draw(canvas)
fs = 170  # one size for both lines, fitted to the longer one
while fs > 60 and max(d.textlength(t, font=ImageFont.truetype(FONT, fs)) for t in (l1, l2)) > W - 90:
    fs -= 4
f = ImageFont.truetype(FONT, fs)
y = 230  # below YouTube's top UI
for text, col in ((l1, (255, 255, 255)), (l2, (255, 210, 31))):
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=col, stroke_width=12, stroke_fill=(0, 0, 0))
    y += int(fs * 1.12)
canvas.convert("RGB").save(out, quality=92)
print(out)
