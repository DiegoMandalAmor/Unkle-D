"""Word timestamps for a voice file (faster-whisper small, int8, Spanish).

usage: python3 ESPANOL/stickman_asr.py <in.mp3> <out_words.json> [<in2> <out2> ...]
Decodes with ffmpeg to 16 kHz numpy (avoids the PyAV version clash).
"""
import sys, json, subprocess, numpy as np
def load(f):
    raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.int16).astype(np.float32)/32768
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
for f, out in zip(sys.argv[1::2], sys.argv[2::2]):
    segs, _ = m.transcribe(load(f), language="es", word_timestamps=True)
    words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
    json.dump(words, open(out, "w"), ensure_ascii=False)
    print(out, len(words), " ".join(x["w"] for x in words))
