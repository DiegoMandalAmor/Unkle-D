# Módulo 6 — Control de calidad automático

Ningún video sale a YouTube ni a Facebook sin pasar estas seis comprobaciones técnicas y visuales. Se permiten hasta **3 rondas de corrección**; si algo menor queda pendiente, se informa al usuario antes de aprobar.

## 1. Volumen integrado (`-15 LUFS ±1`)
Mide la sonoridad real del archivo final. El valor `I:` dentro de `Summary` debe estar entre **-16.0 y -14.0 LUFS**:

```powershell
ffmpeg -i video_final.mp4 -af ebur128 -f null - 2>&1 | Select-String -Pattern "Summary|I:|LRA:|Threshold" -Context 0,1
```

## 2. Pantallas negras (`blackdetect`)
Detecta cortes negros accidentales mayores a 0.3 segundos. El comando no debe devolver ninguna línea con `black_start`:

```powershell
ffmpeg -i video_final.mp4 -vf blackdetect=d=0.3 -an -f null - 2>&1 | Select-String "black_start"
```

## 3. Imagen congelada (`freezedetect`)
Detecta planos trabados por más de 1.5 segundos. Debe salir vacío (salvo una pausa quieta puesta a propósito):

```powershell
ffmpeg -i video_final.mp4 -vf freezedetect=n=0.001:d=1.5 -an -f null - 2>&1 | Select-String "freeze_start"
```

## 4. Prueba de parpadeo (`tblend=difference`) en zona quieta
Recorta un cuadrado de 200x200 px de una zona del fondo que debería mantenerse quieta (por ejemplo esquina superior izquierda `20:20`) y mide la diferencia entre cuadros seguidos:

```powershell
ffmpeg -i video_final.mp4 -vf "crop=200:200:20:20,tblend=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG" -an -f null - 2>&1 | Select-String "YAVG"
```

Si la zona está estable, `YAVG` se mantiene cerca de `0` (menor a `2`). Picos bruscos indican parpadeo de luces, sombras o saltos de capa.

## 5. Duración exacta (`ffprobe`)
Confirma que el largo cumple el objetivo (**60–65 s** para Shorts; **480–600 s** para videos largos de 8–10 min):

```powershell
ffprobe -v error -show_entries format=duration -of csv=p=0 video_final.mp4
```

## 6. Hoja de contacto visual (1 cuadro cada 3 s)
Genera una cuadrícula con un fotograma cada 3 segundos para revisar todo el video de un vistazo:

```powershell
ffmpeg -i video_final.mp4 -vf "fps=1/3,scale=320:-1,tile=6x6" -frames:v 1 hoja_contacto.jpg
```

*(Para videos largos de 8–10 min usa `tile=10x10` y quita `-frames:v 1` para sacar 2 hojas numeradas `hoja_%02d.jpg`.)*

Revisa la hoja generada y confirma:
- El gancho visual se entiende desde el **cuadro 0**.
- Ningún objeto ni cartel tapa los **subtítulos** ni las zonas de interfaz.
- No hay planos vacíos, personajes cortados ni cambios bruscos sin sentido.
- **Chequeo de oído:** escucha el arranque (0–5 s), el clímax y el cierre; la voz debe entenderse limpia por encima de la música y los efectos.
