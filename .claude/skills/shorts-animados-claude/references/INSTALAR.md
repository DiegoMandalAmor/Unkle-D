# Instalar la fábrica desde cero (lo hace Claude; el usuario solo aprueba)

Cuando el usuario diga "instala la fábrica", "prepara mi computadora" o algo parecido, sigue estos pasos **en orden**. Explica cada uno en una frase simple antes de hacerlo y pide permiso antes de instalar programas. Funciona en Windows; en Mac, adapta las rutas.

## 1. Revisar qué ya tiene
Comprueba con un comando cada uno: `node --version`, la versión de Python 3.12 (en Windows: `py -3.12 --version`), `ffmpeg -version` y si existe Google Chrome. Dile al usuario qué tiene y qué le falta, en una tabla corta.

## 2. Instalar lo que falta (con su permiso)
- **Windows:** usa `winget` (viene con Windows 11):
  - `winget install OpenJS.NodeJS.LTS`
  - `winget install Python.Python.3.12`
  - `winget install Gyan.FFmpeg`
  - `winget install Google.Chrome`
- Si `winget` no existe, dale al usuario los enlaces oficiales (nodejs.org, python.org, ffmpeg.org, google.com/chrome) y espera a que termine.
- Después de instalar, puede hacer falta **cerrar y abrir Claude Code** para que reconozca los programas nuevos.

## 3. Las 2 skills en su lugar
Tienen que quedar así (cada una en su carpeta, sin anidarlas):
```
%USERPROFILE%\.claude\skills\shorts-animados-claude\SKILL.md
%USERPROFILE%\.claude\skills\ricksclips-short-style\SKILL.md
```
Si el usuario te pasó el zip del paquete, descomprímelo y copia las 2 carpetas ahí.

## 4. El escenario 3D
En `%USERPROFILE%\.claude\skills\ricksclips-short-style\scripts\stage` corre `npm install`. No hace falta bajar el navegador de Playwright, porque se renderiza con el Chrome instalado (`--chrome`). Para saltarlo, define antes `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1`.

## 5. El Python de la fábrica
Crea un entorno aparte e instala las librerías:
```
py -3.12 -m venv %USERPROFILE%\shorts-env
%USERPROFILE%\shorts-env\Scripts\python.exe -m pip install -r <skill>\herramientas\requirements.txt
```
Este Python es el `PY` del método. La primera vez que se transcribe una voz, se descarga el modelo de Whisper (unos cientos de MB).

## 6. Prueba rápida
Renderiza el ejemplo del escenario en fotos fijas:
```
node %USERPROFILE%\.claude\skills\ricksclips-short-style\scripts\stage\render.mjs %USERPROFILE%\.claude\skills\ricksclips-short-style\examples\demo\short.json %TEMP%\prueba.mp4 --stills --chrome
```
Si salen las imágenes, todo está bien. Muéstrale una al usuario.

## 7. Crear su canal
Pregunta el nombre del canal, el idioma, el público y la carpeta (si el usuario dice "en esta carpeta", usa la carpeta abierta en Claude Code), y corre con el `PY` del paso 5:
```
%USERPROFILE%\shorts-env\Scripts\python.exe %USERPROFILE%\.claude\skills\shorts-animados-claude\scripts\nuevo_canal.py "<carpeta>" "<Nombre del canal>" --idiomas es
```
Completa con él la parte de arriba del `CLAUDE.md` (pon la ruta del `PY` del paso 5). Al terminar, dile que **cierre y vuelva a abrir Claude Code en la carpeta del canal**: los 5 agentes de `.claude/agents/` se reconocen al abrir.

**Primer personaje:** `nuevo_canal.py` copia el muñeco de ejemplo del escenario (6 caras) como `canal/puppets/hero`, el nombre que usan los ejemplos. Sirve para los primeros shorts. Después el canal debería tener su propia mascota: se puede generar con una IA de imágenes (con permiso para gastar créditos) o recolorear un muñeco con `herramientas/make_prof.py`.
