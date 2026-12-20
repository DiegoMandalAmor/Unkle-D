# El método completo: Shorts animados con Claude Code

Este archivo es la base del `CLAUDE.md` de cada canal. Habla con el usuario en palabras simples y explica cada paso antes de hacerlo.

## 1. Reglas fijas
- **Duración: 1:00–1:05.** Tiene que pasar de 60 s, porque TikTok solo paga videos de más de 1 minuto. Son unas 155 palabras en español; en inglés y en francés, unas 150–165.
- **Voz:** la genera el usuario en ElevenLabs con una voz de la biblioteca (no la voz de una persona real). Claude escribe el guion y espera el mp3.
- **Subtítulos quemados**, de 1 palabra a la vez (`"captions": {"wordsPer": 1}`).
- **Datos reales con fuentes**, anotadas en el `SCRIPT.md` de cada short. No se dibujan logos reales.
- **Inspiración:** de otros canales se copia solo la estructura y el ritmo, nunca sus historias, personajes ni estilo visual.
- **Créditos:** preguntar siempre antes de gastar créditos de cualquier servicio. Si el usuario autoriza un tope (por ejemplo, "hasta 2 créditos por short"), anotarlo en el `CLAUDE.md`.
- **Publicar:** nunca subir ni publicar nada sin un "sí" explícito del usuario.

## 2. Fórmula del guion
1. **Gancho:** la primera frase mete al espectador en una situación concreta, en segunda persona y con peligro o algo raro. Ejemplo: "Si cavas un hoyo en la selva para esconderte de las bombas…". En historias de personajes reales, el resultado como paradoja ("El estudiante que llegó tarde resolvió dos problemas que nadie había resuelto").
2. **Directo al primer dato.** Nada de "pero empecemos desde el principio" ni "vamos paso a paso".
3. **Cadena de causas:** cada frase empuja a la siguiente ("pero… así que…"). La imagen cambia cada 1,5–3 s.
4. **Un comentario irónico o casual** ("Y ojo: …", "Y claro, …").
5. **Cierre con un número o dato que impacte.** Sin pedir likes ni suscripción.

**Tono:** casual, como contarle algo increíble a un amigo.

**Sin relleno:** nada de "¿Sabías que…?", "esto te volará la cabeza", "increíble" o "impactante". Cada frase aporta un dato. Evita los "¡…!", porque hacen sobreactuar la voz. Los números van escritos con letras, para que la voz los lea bien.

## 3. Cómo elegir el tema
- Preguntas cotidianas con respuesta sorprendente ("¿por qué no tiramos la basura a un volcán?") o un "¿Qué pasaría si…?".
- Investiga varias ideas y elige la más fuerte: tiene que **entenderse sin saber nada antes** y **poder dibujarse fácil**.
- Lo que más funciona: **una catástrofe física que se dibuja en 1 imagen** (el Sol se apaga, la Luna choca, todo el mundo salta a la vez). Lo que menos: lo abstracto que no se ve en el cuadro 0.
- Cada short cambia de categoría (cuerpo, animales, espacio, historia, ingeniería) y **no repite el objeto de los últimos 5 shorts** ni el de uno que todavía está subiendo.
- Datos de universidades, museos, agencias oficiales o medios serios.

## 4. Organización de carpetas
```
MI_CANAL/
  CLAUDE.md                  este método + los datos del canal
  _kit/herramientas/         scripts de ayuda
  _kit/ejemplos/             código de ejemplo (short)
  _kit/motor_sonido/         motor de música y efectos
  canal/                     biblioteca: muñecos, fondos, texturas y escenas del render (va junta)
  oficina/                   tablero, ideas, aprendizajes, calendario
  ESPANOL/<nombre>-short/    cada short en su carpeta (SCRIPT.md, voice/, sound/, mp4 final)
  INGLES/en-<nombre>-short/  (si el canal tiene más idiomas)
```
Las escenas viven en `canal/<nombre>.json`, con sus archivos en `canal/<nombre>/` (audio, cards, out). **El render no acepta rutas fuera de la carpeta que contiene el json.**

## 5. Paso a paso de un short nuevo
`PY` es el Python del entorno. `<carpeta>` es la carpeta del short, por ejemplo `ESPANOL/hoyo-short`.

1. **Tema y guion.** Escribe `<carpeta>/SCRIPT.md` con datos, fuentes, guion y título (plantilla: `_kit/SCRIPT_plantilla.md`). Muéstraselo al usuario y espera su visto bueno.
2. **Voz.** El usuario la genera en ElevenLabs y deja `original.mp3` en `<carpeta>/voice/`.
   - `PY _kit/herramientas/preparar_voz.py <carpeta>/voice/original.mp3 <carpeta>/voice`. Recorta las pausas largas y crea los wav de 48 kHz (sonido) y 16 kHz (transcripción).
   - Si queda en más de 65 s, pide recortar el guion. Si queda en menos de 60 s, recorta menos las pausas (`preparar_voz.py original.mp3 voice 0.5 0.45`) o pide alargarlo.
3. **Tiempos de las palabras.**
   - `PY _kit/herramientas/transcribe.py <carpeta>/voice/voice16k.wav <carpeta>/voice/words_raw.json es`
   - Corrige dentro del json los nombres y las palabras mal escritas ("Hoyas" → "Ollas").
   - `PY _kit/herramientas/palabras_stage.py <carpeta>/voice/words_raw.json <carpeta>/voice/voice.wav canal/<nombre>/audio`
4. **Mundo propio y utilería.** Fondo, suelo y carteles dibujados con PIL (ejemplo: `_kit/ejemplos/short_mosquito/make_world.py` y `make_cards.py`). Guárdalos en `canal/<nombre>/`.
5. **Escena.** Copia `_kit/ejemplos/short_mosquito/beats.py` y `build_scene.py` dentro de `<carpeta>` (sus rutas cuentan con eso) y adáptalos. Usa solo muñecos que existan en `canal/puppets/` (un canal nuevo trae `hero`, `prof`, personajes de fondo `x_town0–3`, `x_mum`, `x_nurse`, `x_scientist`, `x_driver`, `x_collector`, `x_official`, `x_prospector`, `x_randy`, `x_angus`, objetos con cara `o_*`, y texturas y fondos de partida en `canal/textures` y `canal/bg`). **Ata cada plano al tiempo de una palabra del guion**: así, cambiar la voz o el idioma solo pide recalcular los tiempos.
6. **Prueba en fotos fijas.** `node %USERPROFILE%\.claude\skills\ricksclips-short-style\scripts\stage\render.mjs canal/<nombre>.json canal/<nombre>/out/v1.mp4 --stills --chrome` y revisa las imágenes.
7. **Render de la imagen.** El mismo comando sin `--stills` y con `--no-audio`. Unos 4–5 minutos por short; córrelo en segundo plano.
8. **Sonido.** Adapta `_kit/ejemplos/short_mosquito/make_sound.py`: copia el motor de `_kit/motor_sonido/` y edita los tiempos de los planos (`SHOT_T`), las secciones de música (`SECT`), los golpes musicales (stingers) y los efectos (`sfx()`) atados a frases. Deja `mix.wav` en −15 LUFS, con la voz sin tocar, la música +3 dB y los efectos −6 dB.
9. **Unir todo.** `make_hook.py "TEXTO DEL GANCHO" hook.png` y `make_final.py` unen imagen, sonido, el gancho en pantalla (primeros 2,6 s) y los stickers (ícono + número, con pop, atados a palabras).
10. **Control de calidad.** Revisa con ffmpeg:
    - `ebur128`: volumen en −15 LUFS ±1.
    - `blackdetect`: sin pantallas negras.
    - `freezedetect`: sin imagen congelada.
    - Duración: entre 60 y 65 s.
    - `PY _kit/herramientas/popscan.py video.mp4 canal/<nombre>.json`: busca saltos raros cuadro a cuadro; cada "REVISAR" tiene que ser un salto querido.
    - Mira 4–6 cuadros sueltos del mp4 final.

## 6. Reglas de imagen (obligatorias)
- **Cuadro 0 = la premisa**, grande y centrada como una miniatura: personaje + la cosa + el lugar.
- **Nada encima de los personajes:** ningún cartel, foco, signo de pregunta ni nube flotando sobre las cabezas. Los carteles de pared van al otro lado de la sala y se muestran en primeros planos sin gente. Las medallas y objetos se llevan a la altura del pecho o de la mano.
- **Cada short con su propio mundo:** fondo, suelo y utilería que vayan con el tema, hechos con PIL. Mezcla exteriores (calle con casas de colores, plaza) e interiores de colores distintos (laboratorio celeste, sala de madera, dormitorio lila).
- **Extras:** personajes secundarios como gente de fondo; multitudes que aplauden y saltan; gente que cruza la toma.
- **Dinamismo:** cámara con zoom de 8–14 % por segundo y paneo. Cortes secos (`out: "cut"`) en los momentos fuertes y disolvencias cortas (0,35 s) al cambiar de lugar.
- **Un gag por momento**, que haría reír a un niño: un objeto que cobra vida y abre los ojos (`caritas.py`), toma aire antes de explotar, ojos "> <" de susto, una gota de sudor, algo que regresa.
- **Cambios de dibujo dentro de un movimiento o en un corte**, nunca con fundido entre dos dibujos. Para cambiar la cara de un cartel, pon las 2 versiones en el mismo lugar y muéstralas en planos distintos.
- **Lo que dice la voz se ve en pantalla:** stickers con ícono y número, arriba del cuadro.
- **Final que conecta con el inicio (loop):** el último plano repite o responde al primero.
- **Encuadre de objetos:** `frameY: 0` en los primeros planos de objetos para que no se corten arriba.
- **Miniaturas:** letra chica y bajada a la zona segura del centro, nunca pegada arriba ni de borde a borde (`miniatura.py`).

## 7. Lecciones de render (evitan horas de errores)
- **Suelo:** termina antes de x=320. Pon las locaciones entre −240 y 240, cada 80 unidades; más allá se ve un vacío.
- **Cambios de locación:** siempre `out: "dissolve"`. Un `glide` cruza suelo vacío.
- **Utilería fija:** pon una copia del muñeco por locación (hA, hB…) en vez de teletransportarlo.
- **Aviso PURE_BLACK:** salta si más del 3 % de la imagen es negro puro. Cambia el ángulo de la cámara o aclara lo oscuro.
- **Edificios altos:** el vertical es angosto. Aleja la cámara y ponles techo para que se lean como torre.
- **Personaje vs. carteles:** no pongas un personaje entre la cámara y un cartel de pared al que haces primer plano.
- **Voz:** el motor de sonido exige 48 kHz y Whisper 16 kHz. Las pausas se recortan con numpy (`preparar_voz.py`), no con el `silenceremove` de ffmpeg.
- **Caritas:** las coordenadas de `caritas.face()` son relativas (0–1), no en píxeles.

## 8. Varios idiomas a la vez
- **`beats.py`:** lista, por plano, la palabra donde empieza en cada idioma y la busca en orden en `words_raw.json`. `build_scene.py es|en|fr` arma las escenas con los mismos planos; `make_sound.py es en fr` hace los sonidos.
- **Carteles sin texto**, para no rehacerlos por idioma.
- Los guiones se **adaptan**, no se traducen: los ganchos tienen que sonar naturales. Para EE. UU. van mejor las historias de "underdog"; para Francia, las universales.
- Un idioma por cuenta. Nunca mezclar idiomas en un mismo canal.

## 9. La oficina de agentes
- **5 agentes** en `.claude/agents/`: `investigador` (tema), `guionista` (guion), `productor` (video), `miniaturista` (portada y título) y `analista` (mide y escribe lecciones).
- **Carpeta `oficina/`:** `TABLERO.md` (estado de cada short; lo actualizan todos), `IDEAS.md`, `APRENDIZAJES.md` (lecciones medidas; el guionista las aplica), `CALENDARIO.md` y `YOUTUBE_2026.md`.
- **Lo humano no se automatiza:** el visto bueno del guion, la voz en ElevenLabs y subir los videos.
- **Trabajo por lotes:** se producen varios shorts seguidos y se programan las subidas en YouTube Studio. Así se publica todos los días aunque la computadora esté apagada.
