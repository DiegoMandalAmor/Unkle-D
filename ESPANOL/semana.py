"""Weekly batch for Brain Snack stickman shorts: one plan file -> 7 finished videos.

usage:
  python3 ESPANOL/semana.py preparar oficina/semanas/<semana>.json   # folders, SCRIPT.md, prompts, cues + GUIONES.md
  python3 ESPANOL/semana.py bajar    oficina/semanas/<semana>.json <urls.json>   # {"<slug>/<name>": url} -> frames + contact sheets
  python3 ESPANOL/semana.py armar    oficina/semanas/<semana>.json [slug ...]    # voice -> words -> music -> video -> thumbnail -> SUBIR.md

Plan file: {"semana": "2026-W51", "videos": [{
  "slug": "agujero-tierra-short", "prefix": "a", "titulo": "...", "gancho": "L1|L2", "miniatura": ["L1", "L2"],
  "musica": [root_midi, bpm, "lab"|"sea"], "descripcion": "...", "hashtags": "#...", "tiktok": "...", "facebook": "...", "comentario": "...",
  # titulo: palabra clave al inicio (~40 car.). descripcion: 1.a línea = lo que la gente busca, 2.a = pregunta CTA (ver oficina/DESCRIPCIONES.md).
  # hashtags YouTube 3-5 empezando por #shorts; tiktok 1-2 frases + pregunta + 3-5 hashtags sin #fyp; facebook 1 frase + pregunta + 1-3 hashtags.
  "fuentes": ["[Nombre](url)"], "lineas": [["spoken line", "PLACE / FRAME / MOMENT for the image", "TEXT allowed or none"], ...],
  "fx": {...stickman_fx.py format...}, "sfx": {...stickman_sfx.py format...}, "kling": [shot numbers]}]}
Voices: the user drops <slug>.mp3 in oficina/semanas/<semana>/voces/ (or the short's voice/original.mp3).
"""
import json, os, shutil, subprocess, sys, urllib.request
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PY = sys.executable

HEAD = ("ONE single continuous vertical 9:16 image, one scene, one camera. NOT a triptych, NOT panels, NOT a character sheet, NOT a collage.\n\n"
        "STYLE: exactly the same stylised 3D cartoon render as the reference character sheet (soft global illumination, glossy materials, "
        "vivid colours, Pixar-like but simple). Comic-book exaggerated expressions.\n\n"
        "NICO: the boy stickman from the reference three-panel character sheet (white ball head, no ears, drawn face, curly brown hair, "
        "round glasses, {ropa}, white gloves, red sneakers). He has EXACTLY TWO ARMS and EXACTLY TWO LEGS, never more.\n\n")
ROPA = "mustard-yellow hoodie, navy shorts"  # default outfit; a plan sets "ropa" per video to dress Nico for the topic
TAIL = "\n\nNEGATIVE: no third arm, no extra hands, no extra limbs, no ears on Nico, no split screen, no other text."


def run(*a):
    subprocess.run([PY, *a], check=True)


def sheet(frames, out):
    w, h = 384, 688
    im = Image.new("RGB", (4 * w, ((len(frames) + 3) // 4) * h), "white")
    d = ImageDraw.Draw(im)
    for i, f in enumerate(frames):
        x, y = (i % 4) * w, (i // 4) * h
        im.paste(Image.open(f).convert("RGB").resize((w, h)), (x, y))
        d.rectangle([x, y, x + 60, y + 40], fill="black")
        d.text((x + 10, y + 10), os.path.basename(f)[:-4], fill="yellow")
    im.save(out, quality=85)


def preparar(plan, base):
    guiones, imgs = [f"# Guiones de la semana {plan['semana']}\n\nCada guion en un mp3 aparte, con Fernando. "
                     f"Guarda cada uno como `<slug>.mp3` en `oficina/semanas/{plan['semana']}/voces/`.\n"], {}
    for v in plan["videos"]:
        d = f"{ROOT}/ESPANOL/{v['slug']}"
        os.makedirs(f"{d}/frames", exist_ok=True)
        habla = "\n".join(l[0] for l in v["lineas"])
        tabla = "\n".join(f"| {i} | {l[0]} | {l[1]} |" for i, l in enumerate(v["lineas"], 1))
        open(f"{d}/SCRIPT.md", "w", encoding="utf-8").write(
            f"# {v['titulo']}\n\n- **Formato:** stickman 3D, protagonista **Nico**. Narrador: **{v.get('voz', 'Fernando Martinez')}**.\n"
            f"- **Gancho en pantalla (cuadro 0):** {v['gancho']}\n- **Semana:** {plan['semana']}\n\n"
            f"## Guion para grabar (todo seguido, en un solo archivo)\n\n{habla}\n\n"
            f"**Notas para la voz:** tono casual y rápido, sin pausas largas; pausita antes del remate final.\n\n"
            f"## Líneas = planos\n\n| # | Línea | Qué se ve |\n|---|---|---|\n{tabla}\n\n"
            f"## Datos y fuentes\n" + "\n".join(f"- {f}" for f in v["fuentes"]) + "\n")
        prompts = {}
        for i, (_, scene, text) in enumerate(v["lineas"], 1):
            prompts[f"{v['prefix']}{i:02d}"] = HEAD.format(ropa=v.get("ropa", ROPA)) + scene + f"\n\nTEXT: {text or 'none'}." + TAIL
        json.dump(prompts, open(f"{d}/frames/prompts.json", "w"), ensure_ascii=False, indent=1)
        json.dump(v.get("fx", {}), open(f"{d}/fx.json", "w"), ensure_ascii=False)
        json.dump(v.get("sfx", {}), open(f"{d}/sfx.json", "w"), ensure_ascii=False)
        imgs.update({f"{v['slug']}/{k}": p for k, p in prompts.items()})
        guiones.append(f"\n## {v['titulo']}  →  `{v['slug']}.mp3`\n\n```\n{habla}\n```\n")
    os.makedirs(f"{base}/voces", exist_ok=True)
    open(f"{base}/GUIONES.md", "w", encoding="utf-8").write("".join(guiones))
    json.dump(imgs, open(f"{base}/IMAGENES.json", "w"), ensure_ascii=False, indent=1)
    print(f"{len(plan['videos'])} videos, {len(imgs)} images -> {base}/GUIONES.md, {base}/IMAGENES.json")


def bajar(plan, base, urls):
    for key, url in json.load(open(urls)).items():
        slug, name = key.split("/")
        urllib.request.urlretrieve(url, f"{ROOT}/ESPANOL/{slug}/frames/{name}.png")
    for v in plan["videos"]:
        fr = sorted(f"{ROOT}/ESPANOL/{v['slug']}/frames/{f}" for f in os.listdir(f"{ROOT}/ESPANOL/{v['slug']}/frames")
                    if f.startswith(v["prefix"]) and f[len(v["prefix"]):-4].isdigit() and f.endswith(".png"))
        if fr:
            sheet(fr, f"{ROOT}/ESPANOL/{v['slug']}/frames/_hoja_contactos.jpg")
            print(v["slug"], f"{len(fr)}/{len(v['lineas'])} frames")


def armar(plan, base, only):
    for v in plan["videos"]:
        if only and v["slug"] not in only:
            continue
        d, rel = f"{ROOT}/ESPANOL/{v['slug']}", f"ESPANOL/{v['slug']}"
        mp3 = f"{d}/voice/original.mp3"
        if not os.path.exists(mp3) and os.path.exists(f"{base}/voces/{v['slug']}.mp3"):
            os.makedirs(f"{d}/voice", exist_ok=True)
            shutil.copy(f"{base}/voces/{v['slug']}.mp3", mp3)
        missing = [f"{v['prefix']}{i:02d}" for i in range(1, len(v["lineas"]) + 1) if not os.path.exists(f"{d}/frames/{v['prefix']}{i:02d}.png")]
        if not os.path.exists(mp3) or missing:
            print(f"SKIP {v['slug']}: {'no voice ' if not os.path.exists(mp3) else ''}{'missing ' + ','.join(missing) if missing else ''}")
            continue
        run(f"{HERE}/stickman_asr.py", mp3, f"{d}/voice/words.json")
        secs = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3],
                                    capture_output=True, text=True).stdout) + 3
        root, bpm, style = v.get("musica", [64, 96, "lab"])
        run(f"{HERE}/stickman_music.py", f"{d}/music.wav", f"{secs:.0f}", str(root), str(bpm), style)
        run(f"{HERE}/stickman_build.py", rel, v["prefix"])
        thumb = f"Miniatura_{v['slug']}.jpg"
        src = f"{d}/frames/{v['prefix']}01_miniatura.png" if os.path.exists(f"{d}/frames/{v['prefix']}01_miniatura.png") else f"{d}/frames/{v['prefix']}01.png"
        run(f"{HERE}/stickman_thumb.py", src, f"{d}/{thumb}", *v["miniatura"], "200")
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{d}/final.mp4"],
                                   capture_output=True, text=True).stdout)
        open(f"{d}/SUBIR.md", "w", encoding="utf-8").write(
            f"# Paquete para subir: {v['titulo']}\n\n"
            f"- **Video:** `final.mp4` ({dur:.1f} s, 1080×1920, −14 LUFS). Voz: {v.get('voz', 'Fernando Martinez (ElevenLabs)')}. Música, sonidos y efectos hechos en código.\n"
            f"- **Miniatura:** `{thumb}`.\n- **Contenido con IA:** las imágenes se hicieron con IA; márcalo siempre al subir (contenido generado con IA).\n\n"
            f"## YouTube Shorts\n**Título:** {v['titulo']}\n\n**Descripción:**\n```\n{v['descripcion']}\n\n"
            f"Fuentes: {', '.join(f.split(']')[0].lstrip('[') for f in v['fuentes'])}.\n{v['hashtags']}\n```\n\n"
            f"## TikTok\n```\n{v['tiktok']}\n```\n\n## Facebook\n```\n{v.get('facebook', v['tiktok'])}\n```\n\n"
            f"## Comentario para fijar\n{v['comentario']}\n\n"
            f"## Al publicar\n- Responde los comentarios en la primera hora.\n- Avísame la fecha para pasarlo a `6-PUBLICADO`.\n")
        os.makedirs(f"{ROOT}/PUBLICAR", exist_ok=True)
        shutil.copy(f"{d}/SUBIR.md", f"{ROOT}/PUBLICAR/{v['slug']}.md")  # one folder with every upload text
        print(f"OK {v['slug']}: {dur:.1f} s")


if __name__ == "__main__":
    cmd, pf = sys.argv[1], sys.argv[2]
    plan = json.load(open(pf, encoding="utf-8"))
    base = f"{ROOT}/oficina/semanas/{plan['semana']}"
    os.makedirs(base, exist_ok=True)
    {"preparar": lambda: preparar(plan, base), "bajar": lambda: bajar(plan, base, sys.argv[3]),
     "armar": lambda: armar(plan, base, sys.argv[3:])}[cmd]()
