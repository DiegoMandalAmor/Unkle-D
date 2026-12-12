"""Convierte words_raw.json (de transcribe.py) al formato del stage.
Uso: python palabras_stage.py words_raw.json voice.wav <carpeta_audio_del_stage>
Copia voice.mp3 al lado y escribe words.json con {w, t0, t1}."""
import json, os, shutil, sys
from scipy.io import wavfile

raw, wav, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
sr, a = wavfile.read(wav)
words = json.load(open(raw, encoding="utf-8"))
data = {"audio": "voice.mp3", "duration": round(len(a) / sr, 2), "method": "whisper",
        "words": [{"w": w["w"], "t0": w["s"], "t1": w["e"]} for w in words]}
json.dump(data, open(os.path.join(out, "words.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
mp3 = os.path.join(os.path.dirname(wav), "voice.mp3")
if os.path.exists(mp3):
    shutil.copy(mp3, os.path.join(out, "voice.mp3"))
print(len(data["words"]), "palabras,", data["duration"], "s ->", out)
