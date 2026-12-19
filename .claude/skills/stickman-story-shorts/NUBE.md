# stickman-story-shorts en la nube (Unkle-D)

La skill se escribió para el conector completo de Higgsfield. En esta sesión Higgsfield es **solo lectura**, así que:

| La skill pide (Higgsfield) | Aquí se usa |
|---|---|
| `nano_banana_pro` (hojas y cuadros clave) | ElevenLabs `creative_generate_image` con `gemini-3-pro-image` (es el mismo modelo, Nano Banana Pro) |
| `gpt_image_2_6` (variante extra del héroe) | opcional; omitir si no está en ElevenLabs |
| `media_upload` de `assets/style_*.png` | `creative_attach_reference_file` con la URL raw de GitHub (el repo es público) |
| `generate_video` `gemini_omni_flash_1_2` (imagen → video) | ElevenLabs `creative_generate_video` (leer antes `creative_get_model_guide` y elegir un modelo imagen → video 9:16) |
| `generate_audio` / `seed_audio` (voz) | la voz la genera el usuario en ElevenLabs (regla del canal); si hace falta por línea, `creative_generate_speech` con la voz elegida |
| `elevenlabs_music_v2_5` (música) | ElevenLabs (mismo modelo) o el motor de sonido del kit (`_kit/motor_sonido`, gratis) |
| `jobs_wait` | `creative_get_flow_run_status` |

- **Créditos:** cada short son unas 15–22 imágenes + 15–22 clips de video. Antes de producir, cotizar con 1 toma real y esperar el visto bueno del usuario (CLAUDE.md: avisar antes de video generado).
- **Comandos:** `python3` en vez de `python`. ffmpeg ya está instalado.
- **Fuente de subtítulos:** "Arial" aquí se resuelve como Liberation Sans Bold (mismas medidas). Probado 2026-12-12: `assemble.py`, `contact_sheet.py` y `vo_bounds.py` funcionan.
