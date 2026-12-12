# Unkle-D: fábrica de Shorts animados (versión web / nube)

Este repositorio trae las 2 skills del paquete UDNIA en `.claude/skills/`:
- `shorts-animados-claude`: el método, los 5 agentes, herramientas y biblioteca.
- `ricksclips-short-style`: el escenario 3D (three.js) que renderiza los videos.

Las skills se escribieron para Windows. **Aquí trabajamos en un contenedor Linux en la nube**, así que aplica estas adaptaciones en lugar de lo que diga `INSTALAR.md`:

| En la skill dice | En la nube es |
|---|---|
| `%USERPROFILE%\.claude\skills\...` | `.claude/skills/...` (dentro de este repo) |
| `PY` / `shorts-env\Scripts\python.exe` | `python3` |
| `render.mjs ... --chrome` | **sin `--chrome`** (aquí no hay Chrome; usa el Chromium ya instalado) |
| `winget install ...` | no hace falta: node, python3 y ffmpeg ya están |
| "cierra y vuelve a abrir Claude Code" | abrir una sesión nueva en este repo |

Comando de render:
```
node .claude/skills/ricksclips-short-style/scripts/stage/render.mjs <escena.json> <salida.mp4> [--stills]
```
Velocidad medida aquí: ~0,53 s por cuadro → un short de 65 s tarda unos 17 min. Usa `--stills`, `--scale 0.5` y `--from/--to` mientras se prueba.

## Si el contenedor es nuevo (las librerías no se guardan en git)
```
cd .claude/skills/ricksclips-short-style/scripts/stage && PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm install
pip install --break-system-packages -r .claude/skills/shorts-animados-claude/herramientas/requirements.txt
```

## Conectores en esta sesión
- **Higgsfield** aquí es **solo lectura**: no genera personajes, texturas ni modelos 3D. Alternativas: la biblioteca que ya trae la skill, dibujar con PIL, ElevenLabs (imágenes) o Canva.
- **ElevenLabs**: la voz la genera el usuario (regla de la skill). El archivo se sube aquí como `voice/original.mp3`.
- **TubeLab**: investigación de nicho y videos que destacan en YouTube.

## Créditos y arte autorizados (por el usuario, 2026-12-12)
- Arte propio dibujado con código (PIL): autorizado.
- ElevenLabs (imágenes) y Canva para arte del canal: autorizados. Avisar antes de algo caro (video generado, muchas variaciones) y nunca comprar créditos ni cambiar de plan.

## Guardar el trabajo
El contenedor se borra. Todo lo que valga la pena se hace commit y push a la rama de trabajo.
