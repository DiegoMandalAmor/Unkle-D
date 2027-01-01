---
name: skill-udnia-2-0
description: Skill UDNIA 2.0, la expansión intermedia de la fábrica de videos animados con Claude Code. Agrega videos largos horizontales 16:9, adaptación a otros idiomas, motor 3D en Blender con Python, subida y medición con YouTube Data API y Facebook, control de calidad automático con ffmpeg, ahorro de uso semanal y un agente evaluador de guiones. Úsala cuando el usuario ya domine la skill básica y quiera hacer videos largos, traducir/adaptar su canal a otro idioma, crear escenas 3D en Blender, programar subidas, auditar calidad técnica o bajar su consumo de Claude.
---

# Skill UDNIA 2.0 — Fábrica de videos animados, nivel intermedio

Habla siempre en español simple y sin jerga innecesaria. Explica en una frase qué vas a hacer antes de correr cada comando.

## Requisito previo
Esta skill **requiere tener instalada y funcionando la skill básica `shorts-animados-claude`** (con Python, ffmpeg, Node.js, Chrome y el escenario 3D base). Si el usuario todavía no instaló la básica ni logró renderizar su primer short de prueba, ayúdalo primero con esa skill antes de usar esta.

## Mapa de módulos
Lee solo el archivo de referencia del módulo que el usuario pida usar en ese momento:

| Módulo | Qué resuelve | Archivo de referencia |
|---|---|---|
| Videos largos | Pasar de shorts a videos horizontales 16:9 de 8 a 10 min | `references/01_videos_largos.md` |
| Otros idiomas | Adaptar guion, voz y tiempos sin rehacer la escena | `references/02_otros_idiomas.md` |
| Motor 3D Blender | Crear escenas 3D propias con Python (`bpy`), sin pagar assets | `references/03_motor_blender.md` |
| Subir y medir | Programar en YouTube/Facebook y leer retención | `references/04_subir_y_medir.md` |
| Control de calidad | Auditar audio, cortes negros, parpadeo y hoja visual | `references/06_calidad.md` |
| Ahorrar uso | Estirar el límite semanal de Claude trabajando inteligente | `references/07_ahorrar_uso.md` |
| Agente evaluador | Auditar el guion antes de gastar créditos de voz | `agents/evaluador.md` |

## Las 9 reglas de oro
1. **Nunca publicar, subir ni programar nada sin un "sí" explícito del usuario** en ese mismo chat.
2. **Preguntar siempre antes de gastar créditos** de voz, imágenes o cualquier servicio de pago.
3. **Cada dato lleva fuente verificable.** Si un número no tiene respaldo real, se corrige o se quita.
4. **Evaluar el guion antes de grabar la voz.** Pasa siempre por `agents/evaluador.md` para no desperdiciar tiempo ni saldo.
5. **Adaptar idiomas, nunca traducir literal.** Respeta el ritmo, las expresiones y las unidades de cada público.
6. **Sin assets de pago ni material con derechos cerrados.** En Blender todo se construye en código; las caras reales solo con licencia libre (`CC BY` / `CC0`) y crédito visible.
7. **Llaves y tokens siempre fuera de carpetas compartidas** o sincronizadas en la nube.
8. **Ningún video se entrega sin pasar el control de calidad** (volumen, pantallas negras, congelados, parpadeo y hoja de contacto).
9. **Un agente a la vez y sesiones limpias** al cambiar de tarea grande para cuidar el límite semanal.

## Cómo activar el agente evaluador en un canal
Copia `agents/evaluador.md` dentro de la carpeta `.claude/agents/` del canal del usuario y pídele que reinicie Claude Code en esa carpeta. Desde ese momento, el flujo queda así:

1. Investigador propone tema con fuentes.
2. Guionista escribe el guion .
3. **Evaluador audita el guion** y devuelve `APROBADO` o `CORREGIR` (máximo 3 ajustes).
4. Solo cuando sale `APROBADO`, el usuario genera la voz y continúa la producción.

## Orden recomendado para avanzar
No actives todos los módulos a la vez. Sugiere al usuario dominar uno por semana: primero `evaluador` + `06_calidad.md`, después `04_subir_y_medir.md` y `07_ahorrar_uso.md`, y por último `01_videos_largos.md`, `02_otros_idiomas.md` y `03_motor_blender.md`.
