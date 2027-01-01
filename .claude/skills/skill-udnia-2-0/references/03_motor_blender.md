# Módulo 3 — Motor 3D propio en Blender con Python

Cuando necesites mayor impacto visual, profundidad real o planos de cámara más cinematográficos que el escenario base, puedes generar la escena en **Blender** controlado desde Claude mediante scripts de Python (`bpy`).

## Requisitos (todo gratis y sin assets de pago)
- **Blender** instalado (versión 4.0 o superior) y disponible en la terminal (`blender --version`).
- **Regla estricta:** todo el escenario se construye en código con formas geométricas low-poly propias (cubos, cilindros, planos, esferas, extrusiones). No compres ni descargues packs de modelos externos.

## Las 4 piezas obligatorias de cada escena Blender
1. **Escenario low-poly propio:** piezas simples con colores limpios y siluetas fáciles de leer en pantalla chica.
2. **Cámara que nunca queda fija:** inserta siempre al menos dos fotogramas clave (inicio y fin del plano) con movimiento lento (acercamiento suave, paneo lateral o leve órbita) apuntando a un objeto guía (`Empty`) con restricción `TRACK_TO`.
3. **Sol bajo cálido + relleno frío:** coloca una luz `SUN` inclinada cerca del horizonte con tono cálido dorado y una luz `AREA` suave desde el lado opuesto en tono azul frío para separar el objeto del fondo.
4. **Número grande dorado 3D atado a la voz:** cuando el guion diga una cifra clave (ej. `4.000 m` o `900 °C`), haz aparecer ese número en 3D dentro del escenario justo en el fotograma de la palabra que lo nombra (según Whisper).

## Plantilla base de script `escena_3d.py`
```python
import bpy, math

bpy.ops.wm.read_factory_settings(use_empty=True)
escena = bpy.context.scene
escena.render.engine = "BLENDER_EEVEE_NEXT"  # usa "BLENDER_EEVEE" en Blender < 4.2
escena.render.resolution_x, escena.render.resolution_y = 1080, 1920
escena.render.fps = 30
escena.frame_start, escena.frame_end = 1, 150

# 1. Suelo y bloque low-poly propio
bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, 0))
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.2, location=(0, 0, 1.2))

# 2. Sol bajo cálido y luz de relleno fría
bpy.ops.object.light_add(type="SUN", location=(6, -6, 3))
sol = bpy.context.active_object
sol.rotation_euler = (math.radians(74), 0, math.radians(35))
sol.data.color, sol.data.energy = (1.0, 0.78, 0.50), 4.0

bpy.ops.object.light_add(type="AREA", location=(-5, 4, 4))
relleno = bpy.context.active_object
relleno.data.color, relleno.data.energy = (0.55, 0.76, 1.0), 120.0

# 3. Cámara en movimiento continuo
bpy.ops.object.camera_add(location=(0, -8, 2.2))
cam = bpy.context.active_object
escena.camera = cam
guia = bpy.data.objects.new("Guia", None)  # sin esto la camara mira al suelo y la imagen sale vacia
guia.location = (0, 0, 1.8)
escena.collection.objects.link(guia)
seguir = cam.constraints.new("TRACK_TO")
seguir.target, seguir.track_axis, seguir.up_axis = guia, "TRACK_NEGATIVE_Z", "UP_Y"
cam.keyframe_insert(data_path="location", frame=1)
cam.location = (1.4, -6.2, 2.6)
cam.keyframe_insert(data_path="location", frame=150)

# 4. Número grande dorado 3D atado al segundo 2.1 de la voz (frame 63)
bpy.ops.object.text_add(location=(-1.4, -1.5, 2.4))
num = bpy.context.active_object
num.data.body, num.data.extrude, num.data.bevel_depth = "4.000 m", 0.22, 0.03
num.rotation_euler = (math.radians(90), 0, 0)
mat = bpy.data.materials.new("Oro3D")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (1.0, 0.76, 0.20, 1.0)
bsdf.inputs["Metallic"].default_value = 0.9
bsdf.inputs["Roughness"].default_value = 0.25
num.data.materials.append(mat)

f_dato = round(2.1 * escena.render.fps)
num.scale = (0.001, 0.001, 0.001)
num.keyframe_insert(data_path="scale", frame=f_dato - 1)
num.scale = (1.0, 1.0, 1.0)
num.keyframe_insert(data_path="scale", frame=f_dato + 4)

escena.render.image_settings.file_format = "PNG"
escena.render.filepath = "frames/frame_"
bpy.ops.render.render(animation=True)
```

## Ejecutar render y unir con `ffmpeg`
```powershell
blender --background --python escena_3d.py
ffmpeg -framerate 30 -i frames/frame_%04d.png -i audio_final.wav -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest video_blender.mp4
