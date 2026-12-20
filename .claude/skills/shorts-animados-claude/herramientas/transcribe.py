"""Saca el tiempo de cada palabra de la voz (faster-whisper).
Uso: python transcribe.py voice16k.wav words_raw.json [es|en|fr]
El wav tiene que ser 16 kHz mono (lo crea preparar_voz.py)."""
import json, sys
import numpy as np
from scipy.io import wavfile
from faster_whisper import WhisperModel

wav, out = sys.argv[1], sys.argv[2]
lang = sys.argv[3] if len(sys.argv) > 3 else "es"
sr, a = wavfile.read(wav)
assert sr == 16000, "el wav debe ser de 16 kHz (usa preparar_voz.py)"
a = a.astype(np.float32) / 32768.0
model = WhisperModel("medium", device="cpu", compute_type="int8")
segs, info = model.transcribe(a, language=lang, word_timestamps=True, beam_size=5)
words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
json.dump(words, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(words), "palabras")
print(" ".join(f"{x['w']}@{x['s']}" for x in words))
print("REVISA nombres propios mal escritos (ej. Danzig -> Dantzig) y corrígelos en el json.")
