"""Caritas para objetos: le pone ojos (y boca) a cualquier cartel PNG para que "cobre vida". Gratis, con PIL.
Idea tomada del metodo cut-out (un volcan que abre los ojos): el gag de cada momento suele ser un objeto que reacciona.

Uso:
  PY caritas.py entrada.png salida.png EXPR [cx cy tam]
    EXPR: abiertos | susto | enojado | feliz | apretados | sobrado | dormido
    cx, cy: centro de la cara en fraccion del ancho/alto (por defecto 0.5 0.45)
    tam:    ancho de la cara en fraccion del ancho del dibujo (por defecto 0.45)
  PY caritas.py entrada.png --todas carpeta_salida [cx cy tam]   -> una version por expresion (nombre_expr.png)

Para animar en el escenario: pon varias versiones del mismo cartel en el mismo sitio y muestra cada una en su plano
(los carteles son fijos; el "cambio de cara" se hace con un corte o al cambiar de plano, nunca con fundido)."""
import os, sys
from PIL import Image, ImageDraw

LINE = (39, 25, 37, 255)
WHITE = (255, 255, 255, 255)
S = 4  # supersampling
EXPRS = ["abiertos", "susto", "enojado", "feliz", "apretados", "sobrado", "dormido"]


def face(im, expr, cx=0.5, cy=0.45, tam=0.45):
    W, H = im.size
    big = im.resize((W * S, H * S), Image.LANCZOS)
    d = ImageDraw.Draw(big)
    fw = tam * W * S
    r = fw * 0.22                      # eye radius
    lw = max(2, int(fw * 0.035))       # outline width
    X, Y = cx * W * S, cy * H * S
    eyes = [(X - fw * 0.26, Y), (X + fw * 0.26, Y)]

    def eye_open(ex, ey, rr, pupil=0.42, look=(0, 0)):
        d.ellipse([ex - rr, ey - rr * 1.15, ex + rr, ey + rr * 1.15], fill=WHITE, outline=LINE, width=lw)
        p = rr * pupil
        px, py = ex + look[0] * rr * 0.3, ey + look[1] * rr * 0.3
        d.ellipse([px - p, py - p * 1.1, px + p, py + p * 1.1], fill=LINE)
        g = p * 0.35
        d.ellipse([px - p * 0.4 - g, py - p * 0.5 - g, px - p * 0.4 + g, py - p * 0.5 + g], fill=WHITE)

    def brow(ex, ey, rr, tilt, side):
        # tilt > 0: angry (inner end down); tilt < 0: worried (inner end up)
        inner = ey - rr * 1.5 + tilt * rr * 0.5
        outer = ey - rr * 1.5 - tilt * rr * 0.5
        x_in, x_out = (ex + rr * 0.9, ex - rr * 0.9) if side < 0 else (ex - rr * 0.9, ex + rr * 0.9)
        d.line([(x_out, outer), (x_in, inner)], fill=LINE, width=int(lw * 2.2))

    def lid(ex, ey, rr, frac, tilt=0):
        # grey upper lid covering `frac` of the eye, with a black lid line
        top = ey - rr * 1.15
        y = top + 2 * rr * 1.15 * frac
        mask = Image.new("L", big.size, 0)
        ImageDraw.Draw(mask).ellipse([ex - rr, ey - rr * 1.15, ex + rr, ey + rr * 1.15], fill=255)
        cover = Image.new("L", big.size, 0)
        ImageDraw.Draw(cover).polygon([(ex - rr * 1.2, top - rr), (ex + rr * 1.2, top - rr),
                                       (ex + rr * 1.2, y - tilt * rr * 0.3), (ex - rr * 1.2, y + tilt * rr * 0.3)], fill=255)
        m = Image.fromarray(__import__("numpy").minimum(__import__("numpy").array(mask), __import__("numpy").array(cover)))
        big.paste((205, 205, 215, 255), mask=m)
        d.line([(ex - rr, y + tilt * rr * 0.3), (ex + rr, y - tilt * rr * 0.3)], fill=LINE, width=int(lw * 1.6))
        d.ellipse([ex - rr, ey - rr * 1.15, ex + rr, ey + rr * 1.15], outline=LINE, width=lw)

    mouth_y = Y + fw * 0.42
    if expr == "abiertos":
        for k, (ex, ey) in enumerate(eyes):
            eye_open(ex, ey, r)
    elif expr == "susto":
        for k, (ex, ey) in enumerate(eyes):
            eye_open(ex, ey, r * 1.15, pupil=0.25)
            brow(ex, ey, r * 1.15, -0.8, -1 if k == 0 else 1)
        d.ellipse([X - fw * 0.1, mouth_y - fw * 0.06, X + fw * 0.1, mouth_y + fw * 0.12], fill=LINE)
    elif expr == "enojado":
        for k, (ex, ey) in enumerate(eyes):
            eye_open(ex, ey, r, pupil=0.4)
            lid(ex, ey, r, 0.38, tilt=1 if k == 0 else -1)
            brow(ex, ey, r, 0.9, -1 if k == 0 else 1)
        d.arc([X - fw * 0.16, mouth_y, X + fw * 0.16, mouth_y + fw * 0.2], 200, 340, fill=LINE, width=int(lw * 1.6))
    elif expr == "feliz":
        for ex, ey in eyes:
            d.arc([ex - r, ey - r * 0.6, ex + r, ey + r * 1.0], 200, 340, fill=LINE, width=int(lw * 1.8))
        d.chord([X - fw * 0.2, mouth_y - fw * 0.08, X + fw * 0.2, mouth_y + fw * 0.2], 0, 180, fill=LINE)
        d.chord([X - fw * 0.1, mouth_y + fw * 0.06, X + fw * 0.1, mouth_y + fw * 0.19], 0, 180, fill=(214, 92, 98, 255))
    elif expr == "apretados":           # "> <"
        for k, (ex, ey) in enumerate(eyes):
            s = 1 if k == 0 else -1
            d.line([(ex - s * r * 0.8, ey - r * 0.7), (ex + s * r * 0.6, ey), (ex - s * r * 0.8, ey + r * 0.7)],
                   fill=LINE, width=int(lw * 2), joint="curve")
        d.line([(X - fw * 0.12, mouth_y + fw * 0.04), (X + fw * 0.12, mouth_y + fw * 0.04)], fill=LINE, width=int(lw * 1.6))
    elif expr == "sobrado":             # smug: half lids, relaxed brows
        for k, (ex, ey) in enumerate(eyes):
            eye_open(ex, ey, r, pupil=0.4, look=(1 if k else 1, 0.3))
            lid(ex, ey, r, 0.5)
        d.arc([X - fw * 0.18, mouth_y - fw * 0.05, X + fw * 0.22, mouth_y + fw * 0.15], 10, 150, fill=LINE, width=int(lw * 1.6))
    elif expr == "dormido":
        for ex, ey in eyes:
            d.arc([ex - r, ey - r * 0.9, ex + r, ey + r * 0.5], 20, 160, fill=LINE, width=int(lw * 1.8))
    else:
        raise SystemExit(f"expresion desconocida: {expr} (usa {', '.join(EXPRS)})")
    return big.resize((W, H), Image.LANCZOS)


def main():
    a = sys.argv[1:]
    if len(a) < 3:
        print(__doc__); sys.exit(1)
    src = Image.open(a[0]).convert("RGBA")
    if a[1] == "--todas":
        outdir = a[2]
        os.makedirs(outdir, exist_ok=True)
        nums = [float(v) for v in a[3:6]]
        base = os.path.splitext(os.path.basename(a[0]))[0]
        for e in EXPRS:
            face(src.copy(), e, *nums).save(os.path.join(outdir, f"{base}_{e}.png"))
        print("ok", len(EXPRS), "versiones en", outdir)
    else:
        nums = [float(v) for v in a[3:6]]
        face(src, a[2], *nums).save(a[1])
        print("ok", a[1])


if __name__ == "__main__":
    main()
