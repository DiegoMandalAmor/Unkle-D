# Módulo 1 — Videos largos horizontales (16:9)

Este módulo extiende la fábrica de shorts a videos horizontales de **8 a 10 minutos** (1920x1080) usando la misma base de producción.

## Configuración de la escena en horizontal
En el archivo JSON de la escena del escenario 3D de la skill básica, agrega la clave `"landscape": true`. Con eso la cámara y el lienzo pasan automáticamente a formato 16:9:

```json
{
  "landscape": true,
  "width": 1920,
  "height": 1080,
  "fps": 30,
  "chapters": [
    { "time": "00:00", "title": "Qué pasa en el primer minuto" },
    { "time": "01:45", "title": "La presión rompe el metal" },
    { "time": "04:10", "title": "El punto sin retorno" }
  ],
  "scenes": []
}
```

## Estructura de un video de 8 a 10 minutos
Un video largo no es un short estirado; es una cadena de **4 a 6 capítulos cortos** de 1,5 a 2 minutos cada uno.

- **Primeros 3 a 5 segundos (el dato fuerte):** arranca directo con el hecho más impactante o la imagen más tensa. Nada de saludos, ni presentaciones del canal, ni "hoy vamos a ver...".
- **Intro corta:** en los primeros segundos el espectador ya debe saber qué problema se investiga y qué ganará si se queda hasta el final.
- **Capítulos con gancho interno:** cada capítulo responde una pregunta y termina abriendo la siguiente ("El calor ya no es problema... pero a esa profundidad aparece algo peor").
- **Ritmo visual constante:** programa **una escena o cambio visual nuevo cada ~3 segundos** (cambio de plano, nuevo objeto en pantalla, zoom suave, indicador o reacción del personaje). En 16:9 los silencios visuales largos desploman la retención.
- **Cierre limpio:** remata con la conclusión o la cifra final y conecta la idea con otro video del canal en una sola frase.

## Capítulos en YouTube
Al preparar el archivo de texto para subir el video, copia las marcas de tiempo exactas en la descripción. YouTube activa los capítulos en la barra de reproducción si:
1. La primera marca empieza en `00:00`.
2. Hay al menos 3 capítulos.
3. Cada capítulo dura mínimo 10 segundos.

## Sacar 1 Short de cada video largo
Todo video largo debe producir **1 Short vertical (60–65 s)** para atraer público nuevo al video completo.

1. Elige el tramo de 60 s con mayor tensión o con el dato más sorprendente (sin arruinar el final del largo).
2. Reencuadra la escena a vertical 9:16 (renderizando ese tramo con `"landscape": false` o recortando el centro con `ffmpeg`):

```powershell
ffmpeg -ss 00:02:10 -t 62 -i video_largo.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:a aac short_derivado.mp4
```

3. Cierra el Short con una frase puente ("Y lo que pasa 500 metros más abajo te lo muestro completo abajo").
4. Pon en la descripción y en el comentario fijado del Short: `Video completo: <link>` y enlaza el video largo en el campo **Video relacionado** de YouTube Studio.

## Control antes de renderizar el largo
- Duración objetivo de la voz: entre **8:00 y 10:00** (~1.250 a 1.550 palabras en español).
- Verifica en un render de prueba de 15 segundos que los textos y personajes no queden pegados a los bordes laterales del formato 16:9.
