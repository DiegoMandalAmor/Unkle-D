# Rutina semanal: 7 shorts de Brain Snack

Todo sale de un solo archivo de plan: `oficina/semanas/<semana>.json` (formato al inicio de `ESPANOL/semana.py`).

| Paso | Quién | Qué pasa | Comando |
|---|---|---|---|
| 1. Temas | Claude | Elige 7 temas de `INVESTIGACION_VIRAL_2026-12.md` (o investiga de nuevo con TubeLab si hay créditos) | – |
| 2. Guiones | Claude | Escribe el plan de la semana: 7 guiones de 8–9 líneas (~29 s), escenas, efectos, sonidos, títulos y fuentes verificadas | `python3 ESPANOL/semana.py preparar oficina/semanas/<semana>.json` |
| 3. Aprobar | Usuario | Lee `oficina/semanas/<semana>/GUIONES.md` y aprueba o pide cambios | – |
| 4. Voces | Usuario | Graba los 7 con Fernando en ElevenLabs y sube cada mp3 como `<slug>.mp3` | – |
| 5. Imágenes | Claude | Genera las ~60 imágenes de `IMAGENES.json` en tandas (ver abajo) y las baja | `python3 ESPANOL/semana.py bajar <plan> <urls.json>` |
| 6. Revisar | Usuario | Mira las 7 hojas de contactos (`frames/_hoja_contactos.jpg`) y nombra los cuadros malos | – |
| 7. Armar | Claude | Rehace solo los cuadros malos; arma los 7 videos con subtítulos, música, sonidos, efectos, miniatura y SUBIR.md | `python3 ESPANOL/semana.py armar <plan>` |
| 8. Publicar | Usuario | Sube uno por día y avisa las fechas | – |

## Imágenes con el conector de ElevenLabs (mientras no haya clave de Gemini API)
Flow `tzGQAvf7cl6gKy9D5YWL`, hoja de Nico `7788zRqfx0nRp4m8thZW`, modelo `gemini-3.1-flash-image`, 9:16, 2K, 459 créditos por imagen.
1. Duplicar un nodo e-NN ya configurado tantas veces como imágenes, en **una** llamada (`copy_incoming_edges=false`).
2. Conectar la hoja de Nico a todos en **una** llamada.
3. Poner el prompt de `IMAGENES.json` a cada nodo (una llamada por nodo).
4. Lanzar todos en **una** llamada (`generations_count` 1). Esperar ~60 s y consultar el estado **una** vez.
5. Pasar las URL completas (con `response-content-disposition`) a `urls.json` → `semana.py bajar`.
Con clave de Gemini API los pasos 1–5 serían un solo script (menos tokens de Claude).

## Estilo fijo (decisión del usuario, 2026-12-14)
- **Primer y último plano siempre animados con Kling** (Nico con gestos y movimiento 3D, como en Cerebro y Pulpo): `"kling": [1, <último>]` en el plan. Kling 2.5 Turbo 5 s ≈ 1.060 créditos cada uno, con la imagen como cuadro inicial.
- **Sin stickers de emoji.** Solo stickers de texto (números, "¡PLAF!"), zooms, sacudidas, destellos y líneas de velocidad.

## Para gastar menos
- Una sesión nueva de Claude por semana; mirar solo las hojas de contactos, no cada imagen.
- Presupuesto por video de 29 s: ~8–9 imágenes (~4.100 créditos) + redos. 7 videos ≈ 30.000 créditos de imágenes por semana: hace falta el plan Pro de ElevenLabs o pasar las imágenes a Gemini API.

## Aprendizajes semana W51 (2026-12-15)
- **Kling cuesta ahora ~2.121 créditos por clip** (al principio 1.060). Presupuesto real: ~4.240 por video.
- **Nico no debe parecer que habla** en los clips de Kling: poner "MOUTH CLOSED, he does not talk" en el prompt y `talking, speaking, lip sync, mouth moving` en el negative prompt.
- Kling no respeta "mantén al personaje centrado" cuando la cámara se aleja. Mejor subir los subtítulos de ese plano: `"caption_y": {"8": 0.2}` en `fx`.
- Otras opciones nuevas en `fx`: `"hook_secs"` (cuánto dura el título amarillo, por defecto 2,8 s) y stickers con imagen (`"canal/stickman/zzz.png"`), con el tiempo puesto como palabra (`[8, "Así", 2.2, "...png", 55, 22]`).
- Antes de armar, revisar que ningún sticker caiga sobre la cara de Nico (y = 55 a veces la tapa; usar 17 si Nico está abajo).

## Nivel de efectos (decisión del usuario, 2026-12-19)
- Por video: **2 sacudidas de 12 px**, **3 destellos** (2–3 si dura 20 s), **líneas de velocidad en 2 planos**, 3–4 zooms de golpe en palabras clave.
- **Sin stickers de emoji** (se mantiene). Solo stickers de texto o imagen, centrados y lejos de la cara de Nico.

## Ropa de Nico
- Cada video lleva su propia ropa, acorde al tema: campo `"ropa"` en el plan (en inglés, para el prompt). Sin él, sudadera mostaza y short azul.
- Se mantienen siempre: cabeza blanca, pelo castaño rizado, lentes redondos, guantes blancos y tenis rojos.
