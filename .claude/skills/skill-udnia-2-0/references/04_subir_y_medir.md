# Módulo 4 — Subir y medir en YouTube y Facebook

Este módulo automatiza la subida programada y la lectura de métricas para aprender qué retiene al público y qué lo hace irse.

## Regla de seguridad y permisos
- **Nunca subas ni programes nada sin el "sí" explícito del usuario.**
- Usa la **API de YouTube Data v3** con credenciales OAuth de tipo **App de escritorio** (creadas gratis en Google Cloud Console).
- Guarda `client_secret.json` y `token.json` **fuera de la carpeta del proyecto**, fuera de Git y fuera de carpetas sincronizadas (OneDrive, Drive, Dropbox). Ejemplo seguro en Windows:

```text
%USERPROFILE%\.credenciales_canal\client_secret.json
%USERPROFILE%\.credenciales_canal\token.json
```

- **Permiso que vence cada 7 días:** mientras tu aplicación de Google Cloud siga en modo **Prueba (Testing)**, el token de OAuth caduca cada 7 días. Cuando falle la subida por permiso vencido, el usuario corre el login frente a la PC para renovarlo:

```powershell
PY _kit\herramientas\subir_youtube.py login
```

## Subir siempre en privado y programar con `publishAt`
Todo video se sube inicialmente con `privacyStatus = "private"`. Solo si el usuario confirma fecha y hora con su "sí", se añade `publishAt` en hora del Este de EE. UU. sin escribir la zona (ejemplo: `2026-06-15T18:00`; el script ajusta solo el horario de verano).

```powershell
PY _kit\herramientas\subir_youtube.py subir salida\video.mp4 salida\youtube.txt --programar 2026-06-15T18:00 --miniatura salida\miniatura.jpg
PY _kit\herramientas\subir_youtube.py estado <VIDEO_ID>
```

- `youtube.txt` lleva el **título en la primera línea** y la descripción (con capítulos, créditos y etiquetas) desde la línea 2 en adelante.
- **Comprobar la miniatura:** después de subir, verifica siempre en el estado o en YouTube Studio que YouTube aceptó la miniatura personalizada. Si quedó una captura automática, vuélvela a subir:

```powershell
PY _kit\herramientas\subir_youtube.py miniatura <VIDEO_ID> salida\miniatura.jpg
```

## Medir con YouTube Analytics (a las 24–72 h)
Consulta la API de **YouTube Analytics** (o el panel de Estadísticas de YouTube Studio) para mirar dos datos clave:
1. **Curva de retención de audiencia:** revisa qué porcentaje sigue viendo a los 3 s, a los 30 s y al final.
2. **La caída más fuerte:** ubica el segundo exacto donde la curva cae en picada. Abre el video en ese segundo y anota el motivo en `oficina/APRENDIZAJES.md` (ejemplo: "en el 0:18 hubo 4 segundos sin cambio visual" o "la broma cortó el suspenso").

```powershell
PY _kit\herramientas\analizar_youtube.py video <VIDEO_ID>
```

## Pasar el video a Facebook después
Una vez programado o publicado en YouTube, reutiliza el mismo video en Facebook (como Reel si es vertical o video nativo si es horizontal):
1. Prográmalo **15 a 30 minutos después** de la hora de YouTube (desde Meta Business Suite o con el conector de publicación que use el canal, siempre pidiendo el "sí" antes).
2. Ajusta el texto al formato corto de Facebook (1 frase de gancho + pregunta para comentarios).
3. Registra la fecha y el enlace de ambas plataformas en `oficina/CALENDARIO.md`.
