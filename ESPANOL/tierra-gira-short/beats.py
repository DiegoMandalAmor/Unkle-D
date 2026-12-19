"""Momentos clave (beats) del short de la Tierra. Cada beat = palabra donde empieza un plano.
Uso: from beats import beats, duration, words, norm"""
import json, os, re, wave

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
FOLDER = {"es": "ESPANOL/tierra-gira-short"}
SCENE = {"es": "tierra-gira"}
OUTRO = 3.9          # segundos de remate después de la voz (Brainy: "¡¿ESPERA… QUÉ?!")

CUES = [
    None,        # 0  playa: Brainy tomando el sol (cuadro 0)
    "sales",     # 1  sale volando de lado
    "porque",    # 2  espacio: la Tierra girando feliz
    "pero",      # 3  playa: Brainy saluda, todo normal
    "si",        # 4  espacio: la Tierra frena
    "así",       # 5  viento: Brainy agarrado a la palmera
    "casas",     # 6  pueblo: todo sale volando
    "mar",       # 7  playa: el pez en la arena
    "sin",       # 8  espacio: océanos a los polos, continente gigante
    "ojo",       # 9  playa: salta y no flota
    "hecho",     # 10 báscula
    "lo",        # 11 espacio: la Tierra suda ("lo peor es el reloj")
    "seis",      # 12 playa: 6 meses de sol... y de noche
    "todo",      # 13 loop: playa como el cuadro 0
]
LEAD = 0.08


def norm(w):
    return re.sub(r"[¿?¡!.,;:…«»\"“”]", "", w.lower()).strip()


def words(lang="es"):
    return json.load(open(os.path.join(ROOT, FOLDER[lang], "voice", "words_raw.json"), encoding="utf-8"))


def duration(lang="es"):
    with wave.open(os.path.join(ROOT, FOLDER[lang], "voice", "voice.wav")) as w:
        return w.getnframes() / w.getframerate()


def word_time(key, nth=1, lang="es"):
    n = 0
    for x in words(lang):
        if norm(x["w"]) == key:
            n += 1
            if n == nth:
                return x["s"]
    raise SystemExit(f"no encuentro '{key}' #{nth}")


def voice_end(lang="es"):
    return words(lang)[-1]["e"]


def beats(lang="es"):
    W = words(lang)
    out, i = [], 0
    for key in CUES:
        if key is None:
            out.append(0.0); continue
        while i < len(W) and norm(W[i]["w"]) != key:
            i += 1
        if i >= len(W):
            raise SystemExit(f"no encuentro la palabra '{key}' (beat {len(out)})")
        out.append(round(max(0.0, W[i]["s"] - LEAD), 2))
        i += 1
    out.append(round(voice_end(lang) + 0.25, 2))   # 14 remate
    return out


if __name__ == "__main__":
    b = beats()
    print(f"voz {duration():.2f}s, termina de hablar en {voice_end():.2f}s; total {voice_end() + 0.25 + OUTRO:.2f}s")
    print(b)
    print("cortos:", [(k, round(y - x, 2)) for k, (x, y) in enumerate(zip(b, b[1:])) if y - x < 1.0])
