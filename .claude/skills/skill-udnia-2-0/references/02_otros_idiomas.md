# Módulo 2 — Otros idiomas sin rehacer el video

Este módulo sirve para llevar un video que ya funcionó a otro idioma (por ejemplo de español a inglés, portugués o francés) reutilizando el escenario y la animación.

## Regla 1: adaptar, nunca traducir literal
Traducir frase por frase suena robótico y arruina el ritmo. Al crear el guion del idioma nuevo:
- Reescribe el gancho con expresiones naturales de ese país o idioma.
- Convierte unidades si el público lo espera (metros a pies, kilómetros a millas, Celsius a Fahrenheit en inglés de EE. UU.).
- Mantén la misma estructura de momentos visuales para poder mapear los tiempos con precisión.

## Regla 2: una voz nativa por idioma
Cada idioma tiene su propia voz nativa fija en ElevenLabs (para que el canal tenga identidad propia). El usuario genera el audio en su cuenta y lo guarda en la carpeta del idioma:

```text
proyecto/
├── es/voice/original.mp3
├── en/voice/original.mp3
└── fr/voice/original.mp3
```

Corre el transcriptor por palabra (Whisper de la skill básica) sobre la voz nueva para obtener los segundos exactos de cada palabra en el idioma destino.

## Regla 3: recalcular tiempos con pares y función `M()`
Cada idioma habla a distinta velocidad. En vez de reescribir toda la escena a mano, arma una lista de **pares `(segundo_original, segundo_nuevo)`** usando 8 a 15 puntos clave donde ambos guiones dicen la misma idea (inicio, cada cambio de escena, cada cifra importante y el final).

Luego usa la función `M(t)` en Python para convertir automáticamente cualquier tiempo de la escena original al idioma nuevo:

```python
PARES = [
    (0.0, 0.0),    # inicio del video
    (3.4, 2.9),    # aparece el volcán
    (11.8, 10.6),  # primer dato numérico
    (28.0, 30.2),  # cambio de escenario
    (61.5, 62.8),  # cierre
]

def M(t):
    for (orig1, nuevo1), (orig2, nuevo2) in zip(PARES, PARES[1:]):
        if t <= orig2:
            proporcion = (t - orig1) / max(orig2 - orig1, 1e-6)
            return round(nuevo1 + proporcion * (nuevo2 - nuevo1), 3)
    return PARES[-1][1]
```

## Regla 4: alargar planos menores de 0.75 s
Al comprimir frases (muy común al pasar de español a inglés), algunos planos pueden quedar de menos de 0.75 segundos y verse como un parpadeo molesto. Después de aplicar `M(t)`, pasa este filtro de seguridad:

```python
def asegurar_minimo(planos, minimo=0.75):
    for i in range(len(planos) - 1):
        duracion = planos[i + 1]["inicio"] - planos[i]["inicio"]
        if duracion < minimo:
            planos[i + 1]["inicio"] = round(planos[i]["inicio"] + minimo, 3)
    return planos
```

## Regla 5: carteles sin texto dentro de la escena
Diseña todos los carteles, pantallas, señales y utilería del mundo 3D **sin texto escrito**: usa solo iconos, flechas, colores de alerta o siluetas simples. Así el mismo escenario sirve para todos los idiomas sin redibujar nada; las palabras viven únicamente en los subtítulos.
