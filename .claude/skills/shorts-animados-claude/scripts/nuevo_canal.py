"""Arma la carpeta de un canal nuevo con el metodo de la skill shorts-animados-claude.

Uso:
  python nuevo_canal.py "<carpeta destino>" "<Nombre del canal>" [--idiomas es,en,fr]

Crea las carpetas por idioma, canal/{puppets,bg,textures,models}, oficina/, .claude/agents/,
_kit/herramientas/, _kit/ejemplos/, _kit/motor_sonido/, la mascota de partida (canal/puppets/hero)
y un CLAUDE.md de partida.
No sobrescribe nada que ya exista.
"""
import os
import shutil
import sys
from datetime import date

args = sys.argv[1:]
idiomas = ["es"]
if "--idiomas" in args:
    i = args.index("--idiomas")
    idiomas = [x.strip() for x in args[i + 1].split(",") if x.strip()]
    del args[i:i + 2]
if len(args) < 2:
    raise SystemExit(__doc__)
dest, nombre = os.path.abspath(args[0]), args[1]
SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARPETA = {"es": "ESPANOL", "en": "INGLES", "fr": "FRANCES", "pt": "PORTUGUES"}
hoy = date.today().isoformat()
hechos = []


def copia(src, dst):
    if os.path.exists(dst) or not os.path.exists(src):  # la version basica no trae lo de largos
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    hechos.append(os.path.relpath(dst, dest))


def copia_carpeta(src, dst):
    for root, _, files in os.walk(src):
        if "__pycache__" in root:
            continue
        for n in files:
            p = os.path.join(root, n)
            copia(p, os.path.join(dst, os.path.relpath(p, src)))


def escribe(dst, texto):
    if os.path.exists(dst):
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(texto)
    hechos.append(os.path.relpath(dst, dest))


for d in [CARPETA.get(x, x.upper()) for x in idiomas] + ["canal/puppets", "canal/bg", "canal/textures", "canal/models", "oficina"]:
    os.makedirs(os.path.join(dest, *d.split("/")), exist_ok=True)

copia_carpeta(os.path.join(SKILL, "agents"), os.path.join(dest, ".claude", "agents"))
copia_carpeta(os.path.join(SKILL, "herramientas"), os.path.join(dest, "_kit", "herramientas"))
copia_carpeta(os.path.join(SKILL, "ejemplos", "motor_sonido"), os.path.join(dest, "_kit", "motor_sonido"))
for sub in ("short_mosquito", "largo_apagon"):
    copia_carpeta(os.path.join(SKILL, "ejemplos", sub), os.path.join(dest, "_kit", "ejemplos", sub))
copia(os.path.join(SKILL, "ejemplos", "LEEME.md"), os.path.join(dest, "_kit", "ejemplos", "LEEME.md"))
ref = os.path.join(SKILL, "references")
copia(os.path.join(ref, "YOUTUBE_2026.md"), os.path.join(dest, "oficina", "YOUTUBE_2026.md"))
copia(os.path.join(ref, "LECCIONES_REALES.md"), os.path.join(dest, "oficina", "LECCIONES_DE_REFERENCIA.md"))
copia(os.path.join(ref, "VIDEOS_LARGOS.md"), os.path.join(dest, "_kit", "VIDEOS_LARGOS.md"))
copia(os.path.join(ref, "ESCENARIO_HORIZONTAL.md"), os.path.join(dest, "_kit", "ESCENARIO_HORIZONTAL.md"))
for p in ("SCRIPT_plantilla.md", "SCRIPT_LARGO_plantilla.md"):
    copia(os.path.join(SKILL, "plantillas", p), os.path.join(dest, "_kit", p))

# Mascota de partida: el muñeco de ejemplo del escenario 3D (6 caras), con el nombre "hero"
# que usan los ejemplos. Se busca la skill ricksclips-short-style al lado de esta skill.
mascota = None
for base in (os.path.dirname(SKILL), os.path.join(os.path.expanduser("~"), ".claude", "skills")):
    p = os.path.join(base, "ricksclips-short-style", "examples", "demo", "puppets", "official")
    if os.path.isfile(os.path.join(p, "rig.json")):
        mascota = p
        break
if mascota:
    copia_carpeta(mascota, os.path.join(dest, "canal", "puppets", "hero"))

# Biblioteca de partida (viene dentro de la skill): profesor, personajes de fondo x_*, objetos con cara o_*,
# texturas, fondos y modelos. Con esto el ejemplo del short funciona sin nada mas.
copia_carpeta(os.path.join(SKILL, "biblioteca"), os.path.join(dest, "canal"))

escribe(os.path.join(dest, "oficina", "TABLERO.md"), f"""# Tablero de la oficina: {nombre}

Estados: `1-TEMA ELEGIDO` → `2-GUION LISTO (esperando visto bueno y voz)` → `3-VOZ LISTA` → `4-VIDEO LISTO` → `5-LISTO PARA SUBIR` → `6-PUBLICADO (fecha)` → `7-MEDIDO (REVENTÓ / NORMAL / FALLÓ)`.

**Lo único que hace el usuario:** dar el visto bueno al guion, generar la voz (dejar `voice/original.mp3`) y subir los videos cuando estén en 5.

**Créditos autorizados:** (anotar aquí lo que el usuario autorice; por defecto, preguntar siempre).

## En curso
| Video | Carpeta | Estado | Nota |
|---|---|---|---|

## Ya hechos (no repetir el tema)
""")
escribe(os.path.join(dest, "oficina", "APRENDIZAJES.md"), f"""# Aprendizajes de {nombre}

Empieza vacío a propósito ({hoy}). Aquí van solo las lecciones medidas en ESTE canal.
Las de un canal de referencia están en `LECCIONES_DE_REFERENCIA.md`: son un punto de partida, no una ley.
""")
escribe(os.path.join(dest, "oficina", "IDEAS.md"), f"# Banco de ideas de {nombre}\n\n| Idea | Short del nicho que lo inspiró (solo el tema) | Categoría | Puntaje | Estado |\n|---|---|---|---|---|\n")
escribe(os.path.join(dest, "oficina", "CALENDARIO.md"), f"# Calendario de subidas de {nombre}\n\nRegla: 1 short por día, a la hora pico del público (míralo en Studio → Público).\n\n| Día | Se sube | Nota |\n|---|---|---|\n")

tabla = "\n".join(f"| {nombre} ({x}) | {x} | (país/región) | (quién sube) |" for x in idiomas)
metodo = open(os.path.join(ref, "METODO.md"), encoding="utf-8").read()
escribe(os.path.join(dest, "CLAUDE.md"), f"""# {nombre}: cómo trabajamos

> Canal creado el {hoy} con la skill `shorts-animados-claude`. Completa con el usuario lo que está entre paréntesis.

## El canal
| Cuenta | Idioma | Público | Quién sube |
|---|---|---|---|
{tabla}

- **Nicho y promesa del canal:** (por ejemplo: "¿Qué pasaría si…?" de ciencia y espacio)
- **Voz de ElevenLabs:** (nombre de la voz de la biblioteca)
- **Mascota:** `canal/puppets/hero` (por ahora, el muñeco de ejemplo del escenario, con 6 caras: happy, nervous, shocked, shouting, confused, neutral). Cuando el canal tenga su mascota propia, ponla con ese mismo nombre o cambia el nombre en las escenas.
- **Escenario 3D:** `node %USERPROFILE%/.claude/skills/ricksclips-short-style/scripts/stage/render.mjs` (siempre con `--chrome`)
- **Python del entorno (PY):** (ruta al python.exe con las librerías de `_kit/herramientas/requirements.txt`)
- **Créditos autorizados:** ninguno (preguntar siempre)

---

""" + metodo)

print(f"Canal '{nombre}' listo en: {dest}")
print(f"Archivos nuevos: {len(hechos)}")
if mascota:
    print("Mascota de partida copiada en canal/puppets/hero (el muñeco de ejemplo del escenario).")
else:
    print("AVISO: no encontré la skill ricksclips-short-style; copia a mano un muñeco en canal/puppets/hero.")
print("Siguiente paso: cierra y vuelve a abrir Claude Code en esa carpeta (así reconoce los 5 agentes)")
print("y completa la parte de arriba del CLAUDE.md.")
