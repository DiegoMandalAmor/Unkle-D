---
name: shorts-animados-claude
description: Fábrica de Shorts animados con Claude Code - método completo para producir Shorts de 1:00–1:05 con muñecos 2D en un escenario 3D hecho en código, desde la idea hasta el mp4 final (tema, guion con fórmula de gancho, voz del usuario en ElevenLabs, tiempos de palabras, mundo propio con PIL, escena, render, sonido sintetizado, gancho en pantalla, stickers, miniatura y control de calidad), con una oficina de 5 agentes (investigador, guionista, productor, miniaturista, analista). Úsala cuando el usuario quiera instalar o preparar la fábrica en su computadora, hacer un short animado con este método, montar su canal desde cero, armar la oficina de agentes, o pregunte cómo funciona la fábrica. Va junto con la skill ricksclips-short-style (el escenario 3D en three.js, incluida en el paquete).
---

# Fábrica de Shorts animados con Claude Code

Habla con el usuario en su idioma y con palabras simples: casi nunca es programador. **Antes de cada paso, explica qué vas a hacer y por qué.** Nada de jerga sin explicar.

## Cómo está armada
| Carpeta | Qué trae |
|---|---|
| `references/INSTALAR.md` | **Instalación desde cero**, paso a paso (programas, skills, escenario 3D, Python, prueba y primer canal). Síguelo cuando el usuario diga "instala la fábrica". |
| `references/METODO.md` | **El método completo.** Fórmula del guion, reglas de imagen, paso a paso de producción, lecciones de render. Léelo entero antes de producir. |
| `references/YOUTUBE_2026.md` | Cómo deciden YouTube, TikTok y Facebook; qué quita la monetización; lista rápida antes de subir. |
| `references/LECCIONES_REALES.md` | Lo que midió un canal real hecho con este método: qué explotó, qué falló y por qué. Punto de partida, no ley. |
| `agents/` | Los 5 agentes de la oficina. Van en `.claude/agents/` de la carpeta del canal. |
| `herramientas/` | Voz, tiempos, caritas, miniatura, control de saltos y ejemplos de utilería. Van en `_kit/herramientas/`. |
| `ejemplos/` | Código real de un short (`short_mosquito/`) y el motor de sonido (`motor_sonido/`). **Se copian y adaptan; nunca se empieza de cero.** |
| `plantillas/` | `SCRIPT_plantilla.md`. |
| `scripts/nuevo_canal.py` | Arma la carpeta de un canal nuevo con todo lo anterior. |

## Instalar
Si el usuario recién empieza o dice "instala la fábrica", sigue `references/INSTALAR.md` paso a paso. No supongas nada instalado: compruébalo.

## Lo que necesita la computadora
- **Node.js**, **Python 3.12**, **ffmpeg** y **Google Chrome**.
- Un **entorno de Python** con lo de `herramientas/requirements.txt` (faster-whisper, numpy, scipy, pillow, opencv). En este método lo llamamos `PY`.
- **La skill `ricksclips-short-style`** (viene en el paquete): el escenario 3D en three.js que renderiza muñecos 2D sobre un mundo 3D a partir de un json de escena. Se instala en `%USERPROFILE%\.claude\skills\ricksclips-short-style` y una sola vez se corre `npm install` en su carpeta `scripts/stage`. Comando: `node %USERPROFILE%\.claude\skills\ricksclips-short-style\scripts\stage\render.mjs <escena.json> <salida.mp4> [--stills] [--chrome] [--no-audio]`. El render siempre usa `--chrome`.
- **ElevenLabs** (cuenta del usuario) para la voz. **Claude no genera la voz.**

## El flujo de un short (de la idea al mp4)
1. **Tema** (investigador): un "¿Qué pasaría si…?" o una pregunta cotidiana con respuesta sorprendente, con datos de fuentes oficiales. Tiene que entenderse en 1 segundo y poder dibujarse fácil. No repite el objeto de los últimos 5 shorts.
2. **Guion** (guionista): unas 155 palabras en español con la fórmula (abajo). Un `SCRIPT.md` por short según `plantillas/SCRIPT_plantilla.md`. Si hay más idiomas, se **adapta**, no se traduce.
3. **Visto bueno y voz** (el usuario): aprueba el guion y genera la voz en su ElevenLabs. La deja en `voice/original.mp3`.
4. **Video** (productor): preparar voz → tiempos de palabras → mundo propio con PIL → escena atada a palabras → fotos fijas → render → sonido → gancho y stickers.
5. **Calidad:** 60–65 s, −15 LUFS ±1, sin pantallas negras ni imagen congelada, `popscan.py`, y mirar cuadros sueltos.
6. **Miniatura y título** (miniaturista): `miniatura.py`, letra chica en la zona segura del centro.
7. **Subir** (el usuario): programado a la hora pico de su público.
8. **Medir y aprender** (analista): a las 48–72 h. Las lecciones van a `oficina/APRENDIZAJES.md` y el guionista las aplica.

## Reglas que no se rompen
- **Nunca publicar, subir ni programar nada sin un "sí" explícito del usuario.**
- **Preguntar antes de gastar créditos de cualquier servicio.** Nunca comprar créditos ni cambiar de plan.
- **La voz la genera el usuario.** Claude no genera voces ni clona la voz de nadie.
- **Duración 1:00–1:05:** TikTok solo paga videos de más de 1 minuto.
- **Datos reales con fuentes** en cada `SCRIPT.md`. Sin logos reales ni escudos oficiales.
- **De otros canales se copia solo la estructura y el ritmo.** Nunca sus historias, frases, personajes ni estilo visual.
- **Cada short con su propio mundo** (fondo, suelo y utilería nuevos). Un canal de plantilla repetida no se monetiza.
- **Nada flotando encima de las cabezas** de los personajes.
- **Subtítulos quemados de 1 palabra a la vez.**

## La fórmula del guion (resumen; el detalle está en `METODO.md`)
1. **Gancho en segunda persona, concreto y con peligro o algo raro:** "Si cavas un hoyo en tu patio y nunca dejas de cavar…". Con ciencia real, no con ficción. La primera frase nombra lo que se ve en el cuadro 0.
2. **Directo al primer dato.** Sin "vamos paso a paso" ni "empecemos desde el principio".
3. **Cadena "pero… así que…":** cada frase resuelve un problema y abre otro. La imagen cambia cada 1,5–3 s, con un gag por momento.
4. **Un "Y ojo: …"** irónico o casual.
5. **Cierre con un número que impacte**, y un último plano que vuelve al primero (loop). Sin pedir likes.

## Montar un canal nuevo
1. Pregunta al usuario: nombre del canal, idioma(s), público, nicho y carpeta donde crearlo.
2. Ejecuta:
   ```
   PY <esta skill>/scripts/nuevo_canal.py "<carpeta destino>" "<Nombre del canal>" [--idiomas es,en,fr]
   ```
   Crea las carpetas por idioma, `canal/` (biblioteca de muñecos, fondos y texturas), `oficina/`, `.claude/agents/`, `_kit/herramientas/`, `_kit/ejemplos/`, `_kit/motor_sonido/`, la mascota de partida `canal/puppets/hero` (el muñeco de ejemplo del escenario) y un `CLAUDE.md` de partida.
3. **Mascota propia (más adelante):** el canal necesita su personaje principal (muñeco recortado en capas, con 4–6 caras). Se puede generar con una IA de imágenes (con permiso para gastar créditos) o dibujar con PIL. Los personajes secundarios se hacen gratis recoloreando a la mascota y dibujando una cabeza nueva con PIL (`herramientas/make_prof.py`).
4. Pide al usuario que **cierre y vuelva a abrir Claude Code en esa carpeta** (así reconoce los 5 agentes) y completa con el usuario la parte de arriba del `CLAUDE.md`.
5. Primer short: empieza por el agente investigador.

## Esta es la versión básica
Trae todo para hacer **shorts en un idioma**. Los videos largos y el trabajo en varios idiomas llegan en la próxima actualización. Si el usuario los pide, díselo con claridad y sigue con el short.
