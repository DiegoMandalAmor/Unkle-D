"""Prepara la voz grabada en ElevenLabs.
Uso: python preparar_voz.py original.mp3 <carpeta_voice> [max_pausa=0.30] [pausa_final=0.22]
Crea en la carpeta: voice.wav (pausas recortadas, 44.1 kHz), voice_sr.wav (48 kHz, para sound.py),
voice16k.wav (para transcribe.py) y voice.mp3 (para el stage). Imprime la duracion final."""
import os, subprocess, sys
import numpy as np
from scipy.io import wavfile

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
P = lambda n: os.path.join(out, n)
ff = lambda *a: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)

ff("-i", src, "-ac", "1", "-ar", "44100", P("orig.wav"))
sr, x = wavfile.read(P("orig.wav"))
x = x.astype(np.float32) / 32768.0
hop = int(sr * 0.01)
rms = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, mode="same"))
quiet = rms < 10 ** (-40 / 20)          # silencio = por debajo de -40 dB
MAXSIL = float(sys.argv[3]) if len(sys.argv) > 3 else 0.30   # pausas mas largas que esto...
KEEP = float(sys.argv[4]) if len(sys.argv) > 4 else 0.22     # ...se dejan de este largo (subelo si queda corto)
keep = np.ones(len(x), bool)
i = 0
while i < len(x):
    if quiet[i]:
        j = i
        while j < len(x) and quiet[j]:
            j += 1
        if (j - i) / sr > MAXSIL and i > 0 and j < len(x):
            cut = (j - i) - int(KEEP * sr)
            a = i + int(KEEP * sr / 2)
            keep[a:a + cut] = False
        i = j
    else:
        i += 1
y = x[keep]
wavfile.write(P("voice.wav"), sr, (np.clip(y, -1, 1) * 32767).astype(np.int16))
ff("-i", P("voice.wav"), "-ar", "48000", P("voice_sr.wav"))
ff("-i", P("voice.wav"), "-ar", "16000", "-ac", "1", P("voice16k.wav"))
ff("-i", P("voice.wav"), "-b:a", "192k", P("voice.mp3"))
print(f"original {len(x)/sr:.2f} s -> recortada {len(y)/sr:.2f} s  (objetivo 60-65 s)")
