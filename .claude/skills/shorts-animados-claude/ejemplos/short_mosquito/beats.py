"""Momentos clave (beats) del short de los mosquitos. Cada beat = palabra donde empieza un plano.
Se busca en orden en words_raw.json; para en/fr basta con llenar su columna.
Uso: from beats import beats, duration"""
import json, os, re, wave

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
FOLDER = {"es": "ESPANOL/mosquito-short", "en": "INGLES/en-mosquito-short", "fr": "FRANCES/fr-mosquito-short"}
SCENE = {"es": "mosquito", "en": "en-mosquito", "fr": "fr-mosquito"}

#        es            en     fr        que pasa en pantalla
CUES = [
    (None, None, None),              # 0  gancho: aplasta el mosquito (dormitorio, noche)
    ("salvarías", None, None),       # 1  la plaza celebra
    ("y", None, None),               # 2  parque: la naturaleza ni lo nota
    ("vamos", None, None),           # 3  paso a paso: camina por la calle
    ("primero", None, None),         # 4  cartel del mosquito
    ("animal", None, None),          # 5  el explorador asustado en el museo
    ("los", None, None),             # 6  tiburon
    ("la", None, None),              # 7  hospital: malaria
    ("a", None, None),               # 8  enfermera: casi 600.000
    ("y", None, None),               # 9  solo pican las hembras
    ("los", None, None),             # 10 machos con flor
    ("como", None, None),            # 11 como abejas (confundido)
    ("ahora", None, None),           # 12 si desaparecen (parque)
    ("algunos", None, None),         # 13 peces y aves
    ("pero", None, None),            # 14 cientificos
    ("otros", None, None),           # 15 otros insectos
    ("el", None, None),              # 16 caribu del Artico
    ("allí", None, None),            # 17 enjambre
    ("sin", None, None),             # 18 migraria distinto
    ("y", None, None),               # 19 lo mas loco
    ("ya", None, None),              # 20 ya lo intentamos (lab)
    ("en", None, None),              # 21 Florida 2021
    ("soltaron", None, None),        # 22 la caja
    ("cuyas", None, None),           # 23 mosquito muerto
    ("600000", None, None),          # 24 numero 600.000
    ("a", None, None),               # 25 la plaza celebra
]
LEAD = 0.08


def norm(w):
    return re.sub(r"[¿?¡!.,;:…«»\"“”]", "", w.lower()).replace("’", "'").strip()


def words(lang):
    return json.load(open(os.path.join(ROOT, FOLDER[lang], "voice", "words_raw.json"), encoding="utf-8"))


def duration(lang):
    with wave.open(os.path.join(ROOT, FOLDER[lang], "voice", "voice.wav")) as w:
        return w.getnframes() / w.getframerate()


def beats(lang):
    li = {"es": 0, "en": 1, "fr": 2}[lang]
    W = words(lang)
    out, i = [], 0
    for cue in CUES:
        key = cue[li]
        if key is None:
            if out:
                raise SystemExit(f"[{lang}] falta la palabra del beat {len(out)}")
            out.append(0.0)
            continue
        while i < len(W) and norm(W[i]["w"]) != key:
            i += 1
        if i >= len(W):
            raise SystemExit(f"[{lang}] no encuentro la palabra '{key}' (beat {len(out)})")
        out.append(round(max(0.0, W[i]["s"] - LEAD), 2))
        i += 1
    return out


if __name__ == "__main__":
    import sys
    for lg in sys.argv[1:] or ["es"]:
        b = beats(lg)
        d = duration(lg)
        print(lg, f"{d:.2f}s", b)
        print("   cortos (<0.9 s):", [(k, round(b2 - b1, 2)) for k, (b1, b2) in enumerate(zip(b, b[1:] + [d])) if b2 - b1 < 0.9])
