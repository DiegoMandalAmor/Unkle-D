# Ejemplos reales (se copian y adaptan; nunca se empieza de cero)

`nuevo_canal.py` copia esta carpeta a `_kit/ejemplos/` y el motor de sonido a `_kit/motor_sonido/`.

## `short_mosquito/` — short de 1:02 en 3 idiomas
| Archivo | Qué hace |
|---|---|
| `make_world.py` | Dibuja con PIL el mundo propio del short: fondo de selva, suelo de arena, palmeras, mosquiteros. |
| `make_cards.py` | Dibuja la utilería (carteles sin texto) y los copia a la carpeta de cada idioma. |
| `beats.py` | Lista los planos y la palabra donde empieza cada uno, en cada idioma. |
| `build_scene.py es|en|fr` | Escribe la escena (`canal/<escena>.json`): locaciones, cámaras, muñecos, acciones, subtítulos. |
| `make_sound.py es en fr` | Copia el motor de sonido y lo adapta a los tiempos del short. |
| `make_hook.py` | Crea la imagen del gancho en pantalla. |
| `make_final.py` | Une imagen + sonido + gancho + stickers en el mp4 final. |

## `motor_sonido/`
`dsp.py`, `instruments.py`, `sfx_gen.py` y `sound.py`: música y efectos sintetizados en código (sin derechos de terceros) y mezcla final en −15 LUFS. Por cada video se editan `SHOT_T`, `SECT`, los stingers y `sfx()`; los `make_sound.py` de los ejemplos muestran cómo hacerlo automático.

Las rutas de los ejemplos asumen la carpeta de canal que arma `nuevo_canal.py` (`ROOT/canal/…`, `ROOT/ESPANOL/…`). **Cópialos dentro de la carpeta del video** (por ejemplo `ESPANOL/<nombre>-short/`): calculan `ROOT` como "dos carpetas arriba". Después cambia los nombres de escena y carpeta, y las frases a las que se atan los planos.

**Muñecos:** los ejemplos usan `hero` (la mascota), `prof` y extras `x_*` (gente de fondo). Un canal nuevo solo trae `hero` (el muñeco de ejemplo del escenario). `prof` se crea gratis con `make_prof.py hero`; los `x_*` que no tengas, cámbialos por otros muñecos tuyos o quítalos de la escena.
