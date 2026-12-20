# Unkle-D: fábrica de Shorts animados (versión web / nube)

Este repositorio trae las skills del paquete UDNIA en `.claude/skills/`:
- `shorts-animados-claude`: el método, los 5 agentes, herramientas y biblioteca.
- `ricksclips-short-style`: el escenario 3D (three.js) que renderiza los videos.
- `stickman-story-shorts` (añadida 2026-12-12): shorts de historias con muñecos de cabeza blanca, cada plano generado con IA (imagen → video). Para la nube leer `.claude/skills/stickman-story-shorts/NUBE.md`: Higgsfield aquí es solo lectura, se usa ElevenLabs. Gasta muchos más créditos: cotizar antes.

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
- **Generador de imágenes principal: ElevenLabs con `gemini-3-pro-image`** (= Nano Banana Pro, el modelo exacto que pide `references/prompts.md`). Usar las mismas plantillas de prompts de la skill. Quitar fondo con `birefnet-v2-bg-removal`.
- **Higgsfield** aquí es **solo lectura**. Solo haría falta el conector completo para modelos 3D de utilería grande (imagen → 3D). La utilería chica se hace en código.
- **Google Flow / Gemini API:** no conectado (decisión 2026-12-12). Si más adelante se necesita Veo para videos largos, se añade una clave de Gemini API como secreto del entorno "unkle-d".
- **Canva**: miniaturas y gráficos.
- **ElevenLabs (voz)**: la voz la genera el usuario (regla de la skill). El archivo se sube aquí como `voice/original.mp3`.
- **TubeLab**: investigación de nicho y videos que destacan en YouTube.

## Créditos y arte autorizados (por el usuario, 2026-12-12)
- Arte propio dibujado con código (PIL): autorizado.
- ElevenLabs (imágenes) y Canva para arte del canal: autorizados. Avisar antes de algo caro (video generado, muchas variaciones) y nunca comprar créditos ni cambiar de plan.
- **Regla del usuario (2026-12-15): antes de CUALQUIER generación o corrección que gaste créditos (ElevenLabs, Kling, Gemini), dar primero un estimado (créditos por clip/imagen × cantidad, y cuánto quedaría) y esperar su OK explícito.** Sin excepciones, aunque sea un solo clip o un retoque pequeño. Proponer siempre antes la alternativa gratis (subtítulos, recorte, efecto en código) si la hay.

## Guardar el trabajo
El contenedor se borra. Todo lo que valga la pena se hace commit y push a la rama de trabajo.

---

# Canal: Brain Snack — Your Daily Dose of WTF

> Canal creado el 2026-12-12 con `nuevo_canal.py` en la raíz de este repo. **Antes de producir, lee entero `.claude/skills/shorts-animados-claude/references/METODO.md`.**

| Cuenta | Idioma | Público | Quién sube |
|---|---|---|---|
| Brain Snack (YouTube, TikTok, Facebook) | Español | Curiosos que hacen scroll buscando dopamina rápida: sobre todo adolescentes y jóvenes adultos, también adultos y niños | el usuario |

- **Nicho y promesa:** datos alucinantes, descubrimientos raros, ciencia y psicología, animales increíbles, historia rara, espacio y misterios. Reacción buscada: "¡¿ESPERA… QUÉ?!". Nombre del canal en inglés; voz y textos en español.
- **Cambio de rumbo (2026-12-12, decisión del usuario):** Brainy y las mascotas quedan RETIRADOS (no le gustó cómo se ve Brainy). Desde ahora los datos los actúan **personajes stickman** (cabeza de bola blanca) con la skill `stickman-story-shorts`. Lo de abajo sobre mascotas queda solo como historial.
- **Nico (protagonista stickman, aprobado 2026-12-12):** chico curioso, pelo castaño rizado, lentes redondos, sudadera amarilla mostaza, short azul marino, guantes blancos y tenis rojos. Hoja: `canal/stickman/host/candidatos/host_v1.png`. **Ropa por video (usuario, 2026-12-20):** Nico lleva ropa distinta en cada video, acorde al tema (traje de astronauta en el espacio, etc.). Se pone en el campo `"ropa"` del plan; sin ese campo usa la sudadera mostaza. Siempre conserva cabeza blanca, pelo rizado, lentes, guantes blancos y tenis rojos (nodo ElevenLabs `7788zRqfx0nRp4m8thZW` en el flow `tzGQAvf7cl6gKy9D5YWL`).
- **Narrador stickman:** Fernando Martinez (ElevenLabs, voice_id `dlGxemPxFMTY7iXagmOj`), la genera el usuario.
- **Planes (2026-12-12, el usuario subió de plan):** ElevenLabs **Starter**: 32.790 créditos (30.000 + 2.790 que quedaban), se renuevan el 2027-01-12; el video con IA ya funciona. Precios medidos (estimate_only): imagen `gemini-3-pro-image` con referencia ≈1.830; `gemini-3.1-flash-image` (Nano Banana 2) ≈610; video `gemini-omni-1.2-flash` ≈4.270 por clip; `kling-2.5-turbo` ≈2.120; `ltx-v2-fast` ≈1.450; `bytedance-seedance-v2.5-flash` ≈9.160. Higgsfield: plan gratis, 10 créditos. Revisar `account_get_usage` antes de generar.
- **Estilo visual:** cartoon 2D moderno (contornos gruesos, colores vivos) con expresiones exageradas de cómic. Rasgos comunes: guantes blancos, tenis rojos, signos ¡! amarillos. Referencias en `canal/referencias/`.
- **Mascotas** (en `canal/puppets/`; `hero` es el muñeco de ejemplo hasta tener las propias):
  | Mascota | Rol | Frase | Contenido |
  |---|---|---|---|
  | **Brainy** (cerebro rosa) | El listo un poco loco; presenta y suelta los datos | "¡¿ESPERA… QUÉ?!" | Intros, descubrimientos impactantes |
  | **Professor Nuts** (ardilla científica) | La experta excéntrica; a veces se equivoca de forma graciosa | "Según mi investigación MUY dudosa…" | Ciencia, experimentos, psicología, historia rara |
  | **Poppy** (balde de palomitas) | La energética que reacciona y "explota" de emoción | "¡ESO SÍ ES CONOCIMIENTO QUE EXPLOTA!" | Animales graciosos |
  | Las tres | | | Reacciones |
- **Brainy listo** (`canal/puppets/brainy`): capas cortadas con `_kit/herramientas/rig_mascota.py` (puppet.py slice no sirve para mascotas "cuerpo = cabeza") + 6 caras con `puppet.py faces`: happy, nervous, shocked, shouting, confused, neutral. **Usa siempre una cara** (empieza con `"face": "neutral"`): `head.png` conserva un trazo del brazo izquierdo y no debe verse. Las imágenes fuente están en `canal/puppets/brainy/candidatos/`. Brainy es más bajito que una persona (`height` ≈ 1.6): ajusta `headWidth` para que llene el cuadro.
- **Coste real de ElevenLabs con referencia:** ~1.830 créditos por imagen (sale 1 imagen por llamada aunque se pidan 4).
- **Voz de ElevenLabs (Brainy):** "Alqis – Excited, Friendly and Lively" (voice_id `XotCjwyXKZut9iYp5lQ8`), enérgica y alegre; elegida el 2026-12-12 tras el primer short (reemplaza a "Daniel Virgen"). Professor Nuts y Poppy: voces pendientes.
- **Escenario 3D y PY:** ver la tabla de adaptaciones de arriba.
- **Oficina:** `oficina/` (TABLERO, IDEAS, CALENDARIO, APRENDIZAJES). Agentes en `.claude/agents/`.
