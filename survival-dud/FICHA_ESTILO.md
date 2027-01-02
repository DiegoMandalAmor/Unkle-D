# Ficha de estilo: referencia "How People Survived Winter Before Electricity"

Cada dato lleva su origen: **[M]** medido en el archivo, **[V]** visto o contado a ojo en los fotogramas, **[I]** interpretación.

## 1. Datos técnicos [M]
| Dato | Valor |
|---|---|
| Duración | 14:07.13 (847.1 s, 25 412 fotogramas) |
| Formato | 1920×1080, 16:9, 30 fps, H.264 (367 kb/s) |
| Audio | AAC 44.1 kHz, 127 kb/s; estéreo, pero el contenido es mono |
| Cortes | 258 (259 planos) |
| Palabras | 2 373 (169 por minuto, unas 9 por plano) |

## 2. En una frase
Documental narrado con **ilustraciones fijas**: una imagen nueva por cada idea, corte seco y cero movimiento. El ritmo lo ponen la voz y el cambio de dibujo.

## 3. REGLAS FIJAS

### Ritmo [M]
- Plano promedio **3.27 s**; mediana 3.23 s. El 90 % dura entre 1.2 y 5.3 s. Mínimo 0.70 s, máximo 6.30 s (el último).
- Duración por tramos: <1 s: 2 planos · 1–2 s: 33 · 2–3 s: 80 · 3–4 s: 62 · 4–5 s: 56 · 5–6 s: 25 · >6 s: 1.
- El corte cae junto al inicio de una palabra: mediana 0.11 s antes de que empiece. En 210 de 258 cortes (81 %) la palabra anterior cierra con puntuación.

| Sección | Inicio | Planos | Promedio |
|---|---|---|---|
| Gancho | 0:00 | 17 | 3.64 s |
| Promesa y regla central | 1:02 | 14 | 2.81 s |
| Octubre | 1:41 | 36 | 3.59 s |
| Noviembre | 3:50 | 32 | 3.39 s |
| Diciembre | 5:39 | 43 | 3.24 s |
| Enero | 7:58 | 35 | 3.48 s |
| Febrero | 10:00 | 25 | 3.02 s |
| Marzo y abril | 11:16 | 13 | 3.15 s |
| 3 errores | 11:57 | 18 | 3.75 s (el más lento) |
| Qué hacer hoy | 13:04 | 17 | 2.77 s |
| **Resumen final** | 13:51 | 8 | **1.19 s (el más rápido)** |
| Imagen de cierre | 14:01 | 1 | 6.30 s |

### Movimiento y transiciones [M]
- **Sin zoom, punch-in, paneo, sacudida ni reencuadre.** En 247 de 259 planos la imagen no cambia; en los otros 12 solo cambian un rótulo o un fundido.
- **100 % cortes secos** entre planos. Sin whip, glitch ni fundidos cruzados.
- Apertura: fundido desde negro de **0.6 s** (18 fotogramas). Cierre: fundido a negro de **3.0 s** (90 fotogramas).
- La variedad sale de alternar el tamaño del plano: general, medio, primer plano, detalle de objeto.

### Subtítulos [V]
- **No hay**, ni por palabra ni por frase. Tampoco emojis, stickers, logos ni barra de progreso.

### Rótulo de fecha [M]
Solo al cambiar de época. En la referencia: OCT 15 1880, NOVEMBER, DECEMBER, JANUARY, JAN 12 1888, FEB 2 1881, MARCH, APRIL.
- Caja: esquina (56, 56), alto 148 px, ancho según el texto (504 px en el más largo). Esquinas redondeadas de unos 12 px [V].
- Fondo `#0E1119` al 59 % de opacidad.
- Barra naranja `#DB643D`, 4 px de ancho, x = 58, y = 74 a 187.
- Título: blanco, mayúsculas, alto de letra 42 px, desde x = 95.
- Subtítulo (año o lugar): azul muy claro, aprox. `#CED9E2`, mayúsculas, unos 24 px de alto de letra.
- Animación: solo opacidad. Entra de 0.23 a 0.60 s tras el corte, sale de 2.53 a 2.83 s. Sin desplazamiento. En octubre, febrero y marzo continúa sobre el plano siguiente.

### Tarjeta de nota [M]
7 en el video: la regla central, un dato con cifras o un refrán. Fondo gris liso `#8F8E91`–`#979699`.

| Tipo | Papel | Tamaño | Posición |
|---|---|---|---|
| Recibo (datos) | `#FDFDFD` | 660×915 | 629, 97 |
| Nota (lema) | `#F0EBE6` | 727×725 | 595, 178 |
| Cuaderno (regla central) | `#F5F0EB` | 1468×931 | 226, 70 |
| Hoja con lápiz (refrán) | `#F4EFEC` | unos 760×984 [V] | 581, 48 |

- Tinta `#2E2E30`–`#332E31`, a mano y en mayúsculas, alineada a la izquierda. Entre líneas: unos 128 px en la nota y 101 px en el recibo.
- Encabezado del recibo: máquina de escribir en negrita.
- El texto aparece completo de golpe; no se escribe letra a letra.

### Tipografías [V]
No pude identificarlas con certeza: son parecidos visuales.

| Uso | Se parece a | Alternativa libre |
|---|---|---|
| Rótulos | Bahnschrift / DIN | **Barlow Bold**, 60 px, +4 px entre letras |
| Notas a mano | Ink Free | **Architects Daughter** (trazo algo más grueso) |
| Encabezado | Courier New Bold | **Courier Prime Bold** |

### Dibujo [V]
- Contorno negro uniforme, color plano con sombra suave y textura ligera, fondos detallados.
- Protagonista de palitos sobre fondo elaborado: cabeza redonda crema, cuerpo de líneas negras, manos de círculo negro, ceño serio, un sombrero que lo identifica. Aparece en unos 108 planos (42 %).
- En unos 16 planos (6 %) solo entra su mano, desde un borde.
- Secundarios con ropa y cuerpo completo, más suaves que el protagonista.
- Unos 15 diagramas (6 %) sobre crema `#FDF4E9`–`#FEF8EE`, con flechas azules (frío) y naranjas (calor), sin texto.
- Los mismos escenarios se repiten con otra luz, estación o nivel de provisiones.

### Color [M]
12 colores dominantes, con % de superficie:
`#CECED7` 14 · `#7E573E` 12 · `#A26F4B` 10 · `#8C7668` 9 · `#5A3F30` 9 · `#9C9390` 9 · `#F0EAE7` 9 · `#342927` 7 · `#C78F5C` 6 · `#B2B3BE` 6 · `#DCC1A7` 5 · `#4A4E5F` 4

- Saturación media 29 %, brillo medio 63 %. Sin filtro global visible [V].
- Interior cálido (marrón, naranja) contra exterior frío (gris azulado, azul noche).

### Audio [M]
- Una sola voz, tono mediano de unos 115 Hz, medido en un minuto. Serena y sin gritos [I].
- Volumen total **−14.7 LUFS**, pico real −1.2 dBFS, rango 2.6 LU.
- **Sin música**: el fondo es un ruido grave continuo, tipo viento, a unos **−44 dBFS**, igual en todo el video. Se corta cerca de 14:06.
- **No encontré efectos de sonido** (whoosh, pop, click). Un efecto muy bajo escondido bajo la voz podría escaparse a esta medición.
- Las pausas se conservan: mediana 0.42 s, 90 % por debajo de 0.65 s. No suena a silencios recortados [I].

### Estructura
1. **0–3 s:** fecha exacta ("It's October 15th, 1880"), fundido desde negro, rótulo y granja en calma.
2. **3–62 s:** historia real que empeora: cielo gris, ventisca, trenes parados. Cierra con una lista de lo que no tenían.
3. **62–72 s:** giro y promesa: casi todos sobrevivieron, y así lo hicieron.
4. **72–101 s:** regla central en una frase, escrita en el cuaderno.
5. **101–717 s:** desarrollo cronológico. Cada bloque: problema, técnica, por qué funciona (diagrama), lema.
6. **717–784 s:** tres errores numerados.
7. **784–831 s:** lo mismo aplicado a hoy.
8. **831–843 s:** resumen en ráfaga que repite los lemas.
9. **843–847 s:** imagen tranquila y fundido. **No pide suscribirse ni dar like.**

## 4. DEPENDE DE CADA VIDEO
- Tema, época, escenarios, objetos y personajes secundarios.
- Paleta: se mantiene el contraste cálido/frío; los tonos cambian con el lugar.
- Número de rótulos, notas y diagramas, y cuántos bloques o errores hay.
- Tipo de ruido de fondo (viento, lluvia, bosque), siempre a unos −44 dBFS.
- Duración. Para calcular imágenes: **minutos × 18.3**.
- **Protagonista: conviene uno propio.** El del sombrero verde identifica a ese canal; se copia el sistema, no el personaje.

## 5. Lo que falta
| Falta | Propuesta |
|---|---|
| Tu video (solo llegó la referencia) | Enviarlo, o enviar guion o voz |
| Ilustraciones | Higgsfield. Cotizado a 1k, 16:9: FLUX 3.1 Image (fast) y GPT Image 2 (low) a **0.5 créditos** por imagen; GPT Image 2.6 Flare a 0.75; Nano Banana a 1. Saldo visto: **1.5 créditos**. Calidad sin probar |
| Fuentes | Las tres libres de arriba |
| Ruido de fondo | Se genera con ffmpeg, sin costo |

Ejemplo de costo: un video de 14 minutos usa unas 252 ilustraciones, es decir, unos 126 créditos sin contar repeticiones.
