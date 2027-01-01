# Skill UDNIA 2.0 — Fábrica de videos animados (nivel intermedio)

Esta carpeta amplía la skill básica **`shorts-animados-claude`** con videos largos, varios idiomas, escenas 3D en Blender, subida automática, control de calidad, ahorro de uso y un agente evaluador.

## Paso 1: instala primero la skill básica
Antes de usar este paquete debes tener instalada y probada la skill básica **`shorts-animados-claude`** (Node.js, Python 3.12, ffmpeg, Chrome y tu primer short de prueba renderizado). Esta skill no la reemplaza: se apoya en ella.

## Paso 2: copia esta carpeta en Claude Code
Copia la carpeta `skill-udnia-2-0` dentro de tu carpeta de skills de usuario:

```text
%USERPROFILE%\.claude\skills\skill-udnia-2-0\
```

Ejemplo rápido en PowerShell (ubicado en la carpeta donde descomprimiste el paquete):

```powershell
Copy-Item -Recurse -Force .\skill-udnia-2-0 "$env:USERPROFILE\.claude\skills\"
```

Para activar el nuevo agente evaluador dentro de tu canal, copia también su archivo a `.claude\agents\` del canal:

```powershell
Copy-Item "$env:USERPROFILE\.claude\skills\skill-udnia-2-0\agents\evaluador.md" ".\.claude\agents\"
```

Cierra y vuelve a abrir Claude Code para que reconozca la Skill UDNIA 2.0 y el agente nuevo.

## Herramientas extra (solo para el módulo que las usa)
- **Módulo 3 (Blender):** instala Blender 4.0+ gratis desde su sitio oficial y verifica que `blender --version` funcione en tu terminal.
- **Módulo 4 (Subir y medir):** crea gratis una credencial OAuth de "App de escritorio" en Google Cloud Console con la API de YouTube Data v3 habilitada.
- **Módulo 5 (Caras reales):** instala `rembg` en tu entorno Python (`PY -m pip install rembg onnxruntime`) solo si vas a recortar fotos reales con licencia libre.

## Qué agrega cada módulo
- **`references/01_videos_largos.md`:** produce videos horizontales 16:9 de 8–10 min con capítulos y extrae 1 Short derivado con enlace al completo.
- **`references/02_otros_idiomas.md`:** adapta guiones a nuevos idiomas recalculando tiempos con `M()` sin rehacer el escenario ni los carteles.
- **`references/03_motor_blender.md`:** genera escenas 3D low-poly en Blender por código Python con cámara móvil, iluminación y números dorados 3D.
- **`references/04_subir_y_medir.md`:** sube en privado, programa con `publishAt` solo con tu "sí", renueva OAuth cada 7 días, mide retención y lleva el video a Facebook.
- **`references/06_calidad.md`:** audita volumen (`-15 LUFS`), pantallas negras, congelados, parpadeo (`tblend=difference`), duración y hoja de contacto con `ffmpeg`.
- **`references/07_ahorrar_uso.md`:** reduce el gasto semanal de Claude usando lotes, sesiones limpias, un agente a la vez y borradores externos.
- **`agents/evaluador.md`:** revisa datos, gancho, claridad, originalidad y palabras antes de gastar créditos de voz, con veredicto `APROBADO` o `CORREGIR`.

## Cómo empezar
Abre Claude Code en la carpeta de tu canal y pídele el módulo que quieras aplicar, por ejemplo: *"Usa la Skill UDNIA 2.0 para pasar el guion actual por el evaluador y luego hacer el control de calidad del video"*.
