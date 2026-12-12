"""Corta una mascota "cuerpo = cabeza" (Brainy, Poppy...) en capas para el escenario 3D.

`puppet.py slice` espera cabeza + torso + palitos. Las mascotas de Brain Snack tienen
todo el cuerpo en una pieza (el cerebro) y brazos/piernas que terminan en guantes y tenis,
asi que se cortan por color:

  python3 rig_mascota.py <imagen.png> <carpeta_rig> --nombre brainy --color-cuerpo pink

1. Quita el fondo liso y la sombra del suelo.
2. El cuerpo es la zona del color principal (rosa en Brainy), con sus huecos rellenos.
3. Lo que queda son 4 piezas: 2 brazos y 2 piernas. Cada una se alarga hacia dentro del
   cuerpo (queda tapada) para que al girar no se vea un hueco en el hombro o la cadera.
4. Escribe rig.json + capas PNG con el mismo formato que puppet.py (version 2).
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

LIMB = (31, 16, 16)


def args():
    a = sys.argv[1:]
    if len(a) < 2:
        raise SystemExit(__doc__)
    opt = {"--nombre": "mascota", "--color-cuerpo": "pink"}
    for k in list(opt):
        if k in a:
            i = a.index(k); opt[k] = a[i + 1]; del a[i:i + 2]
    return a[0], a[1], opt["--nombre"], opt["--color-cuerpo"]


def body_color(rgb, name):
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    if name == "pink":
        return (r > 190) & (r - g > 45) & (b > g - 10) & (b > 90)
    raise SystemExit("color de cuerpo desconocido: " + name)


def main():
    src, out, nombre, color = args()
    rgb = np.asarray(Image.open(src).convert("RGB")).astype(int)
    H, W, _ = rgb.shape
    border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    bg = np.median(border, axis=0)
    dist = np.abs(rgb - bg).max(axis=2)
    fg = dist > 30
    # sombra del suelo: gris-violeta apagado, debajo de todo
    sat = rgb.max(axis=2) - rgb.min(axis=2)
    lum = rgb.mean(axis=2)
    shadow = (sat < 45) & (lum > 120) & (lum < 200)
    fg &= ~shadow
    fg = ndi.binary_opening(fg, iterations=1)
    lab, n = ndi.label(fg)
    sizes = ndi.sum(fg, lab, range(1, n + 1))
    keep = [i + 1 for i, s in enumerate(sizes) if s > 2000]
    fg = ndi.binary_fill_holes(np.isin(lab, keep))

    body = body_color(rgb, color)
    body = ndi.binary_closing(body, iterations=6)
    lab, n = ndi.label(body)
    sizes = ndi.sum(body, lab, range(1, n + 1))
    body = ndi.binary_fill_holes(lab == (np.argmax(sizes) + 1))
    body = ndi.binary_dilation(body, iterations=9) & fg      # incluye el contorno negro
    body = ndi.binary_fill_holes(body)

    # tramos de brazo pintados ENCIMA del borde del cuerpo: trazo oscuro grueso tocando el borde,
    # a los lados (no las cejas ni las pupilas). Se pasan a la extremidad y se repinta el cuerpo.
    import cv2
    dark = (rgb.max(axis=2) < 75) & body
    thick = ndi.distance_transform_edt(dark) > 4
    ys0, xs0 = np.where(body)
    w0 = xs0.max() - xs0.min()
    edge = body & ~ndi.binary_erosion(body, iterations=3)
    lab_t, n_t = ndi.label(ndi.binary_dilation(thick, iterations=6) & dark)
    over = np.zeros_like(body)
    for j in range(1, n_t + 1):
        mk = lab_t == j
        yy, xx = np.where(mk)
        side = min(xx.min() - xs0.min(), xs0.max() - xx.max()) < 0.2 * w0
        if side and (mk & edge).any() and yy.mean() > ys0.min() + 0.3 * (ys0.max() - ys0.min()):
            over |= mk
    if over.any():
        over = ndi.binary_dilation(over, iterations=3) & body
        body_pix = body & ~over
        # el cuerpo pierde esa franja si estaba fuera de la silueta redonda
        hull = ndi.binary_fill_holes(ndi.binary_closing(body_pix, iterations=12))
        fixed = cv2.inpaint(rgb.astype(np.uint8), (over & hull).astype(np.uint8) * 255, 7, cv2.INPAINT_TELEA).astype(int)
        rgb_orig = rgb.copy()
        rgb = np.where((over & hull)[..., None], fixed, rgb)
        newb = hull & body
        ring = newb & ~ndi.binary_erosion(newb, iterations=5) & ndi.binary_dilation(over, iterations=2)
        rgb[ring] = LIMB
        limb_extra = over
        body = newb
    else:
        rgb_orig, limb_extra = rgb, np.zeros_like(body)

    rest = (fg & ~ndi.binary_dilation(body, iterations=1)) | limb_extra
    rest = ndi.binary_opening(rest, iterations=2)
    lab, n = ndi.label(rest)
    sizes = ndi.sum(rest, lab, range(1, n + 1))
    parts = sorted([i + 1 for i, s in enumerate(sizes) if s > 1500], key=lambda i: -sizes[i - 1])[:4]
    if len(parts) != 4:
        raise SystemExit(f"esperaba 4 extremidades, encontre {len(parts)}")
    ys, xs = np.where(body)
    bx0, bx1, by0, by1 = xs.min(), xs.max(), ys.min(), ys.max()
    cxb = (bx0 + bx1) / 2
    info = []
    for i in parts:
        py, px = np.where(lab == i)
        info.append((i, px.mean(), py.mean(), py.min()))
    # piernas: las 2 cuyo punto mas alto esta mas abajo
    info.sort(key=lambda t: t[3])
    arms, legs = info[:2], info[2:]
    name_of = {}
    for grp, base in ((arms, "arm"), (legs, "leg")):
        grp.sort(key=lambda t: t[1])
        name_of[grp[0][0]] = base + "L"; name_of[grp[1][0]] = base + "R"

    rgb = np.where(limb_extra[..., None] & ~body[..., None], rgb_orig, rgb)
    rgba = np.dstack([rgb, np.where(fg, 255, 0)]).astype(np.uint8)
    limb_rgba = np.dstack([rgb_orig, np.where(fg, 255, 0)]).astype(np.uint8)
    rgba[..., 3] = np.clip(ndi.gaussian_filter(rgba[..., 3].astype(float), 0.7), 0, 255).astype(np.uint8)
    rgba[..., 3][~ndi.binary_dilation(fg, iterations=1)] = 0

    # recorte comun
    fy, fx = np.where(fg)
    m = 8
    X0, Y0 = max(0, fx.min() - m), max(0, fy.min() - m)
    X1, Y1 = min(W, fx.max() + 1 + m), min(H, fy.max() + 1 + m)
    os.makedirs(out, exist_ok=True)
    layers = {}

    def save(name, mask, pivot, extra=None, src=None):
        base = rgba if src is None else src
        mk = ndi.binary_dilation(mask, iterations=1) & (base[..., 3] > 0)
        img = base.copy(); img[..., 3] = np.where(mk, img[..., 3], 0)
        im = Image.fromarray(img)
        if extra:
            extra(ImageDraw.Draw(im))
        a = np.asarray(im)
        yy, xx = np.where(a[..., 3] > 0)
        x0, y0, x1, y1 = xx.min(), yy.min(), xx.max() + 1, yy.max() + 1
        im.crop((x0, y0, x1, y1)).save(os.path.join(out, name + ".png"))
        layers[name] = {"file": name + ".png", "box": [int(x0 - X0), int(y0 - Y0), int(x1 - x0), int(y1 - y0)],
                        "pivot": [round(float(pivot[0] - X0), 1), round(float(pivot[1] - Y0), 1)]}

    for i, *_ in info:
        nm = name_of[i]
        py, px = np.where(lab == i)
        top = py.min()
        tx = px[py <= top + 6].mean()
        # direccion del palito cerca de su punta superior, para alargarlo hacia dentro del cuerpo
        band = (py <= top + 40)
        dx = px[band].mean() - px[(py > top + 40) & (py <= top + 80)].mean() if ((py > top + 40) & (py <= top + 80)).any() else 0
        ext = 45
        ln = max(1.0, (dx * dx + 40 * 40) ** 0.5)
        ex, ey = tx + dx / ln * ext * 1.0, top - 40 / ln * ext
        pivot = ((tx + ex) / 2, (top + ey) / 2)
        wid = int(max(14, np.sum(lab[top + 15] == i)))

        def stub(d, tx=tx, top=top, ex=ex, ey=ey, wid=wid):
            d.line([(tx, top + 8), (ex, ey)], fill=LIMB + (255,), width=wid)
            d.ellipse([ex - wid / 2, ey - wid / 2, ex + wid / 2, ey + wid / 2], fill=LIMB + (255,))
        save(nm, lab == i, pivot, stub, src=limb_rgba)

    hip = (cxb, by1 - 0.06 * (by1 - by0))
    lower = body & (np.arange(H)[:, None] > by1 - 0.35 * (by1 - by0))
    save("body", lower, hip)
    save("head", body, hip)

    # ojos: blancos grandes dentro del cuerpo
    white = (rgb.min(axis=2) > 235) & body
    lab2, n2 = ndi.label(white)
    eyes = []
    for j in range(1, n2 + 1):
        mk = ndi.binary_fill_holes(lab2 == j)
        a_ = mk.sum()
        if a_ > 0.004 * body.sum():
            yy, xx = np.where(mk)
            eyes.append({"c": [round(float(xx.mean() - X0), 1), round(float(yy.mean() - Y0), 1)],
                         "r": round(float((a_ / np.pi) ** 0.5), 1)})
    eyes = sorted(eyes, key=lambda e: e["c"][0])[:2]
    skin = rgb[body & body_color(rgb, color)]
    skin = "#%02x%02x%02x" % tuple(int(v) for v in np.median(skin, axis=0))

    rig = {"version": 2, "name": nombre, "size": [int(X1 - X0), int(Y1 - Y0)], "feetY": int(fy.max() - Y0),
           "head": {"center": [round(float(cxb - X0), 1), round(float((by0 + by1) / 2 - Y0), 1)],
                    "diameter": float(bx1 - bx0)},
           "skin": skin, "layers": layers, "order": ["legL", "legR", "armL", "armR", "body", "head"]}
    if len(eyes) == 2:
        rig["eyes"] = eyes
    old = os.path.join(out, "rig.json")
    if os.path.exists(old):
        prev = json.load(open(old))
        if "faces" in prev:
            rig["faces"] = prev["faces"]
    json.dump(rig, open(old, "w"), indent=1)
    print(f"rig {nombre}: capas {sorted(layers)}; ojos {len(eyes)}; tamaño {rig['size']}")


if __name__ == "__main__":
    main()
