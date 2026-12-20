"""Escena del short "¿Qué pasaría si la Tierra dejara de girar?" (Brain Snack, es).
Uso: python3 build_scene.py  -> canal/tierra-gira.json
Reglas: nada encima de las cabezas; Brainy siempre con una cara puesta; 3 locaciones (playa, pueblo, espacio)."""
import json, os
from beats import beats, duration, word_time, voice_end, OUTRO, SCENE, ROOT

NAME = SCENE["es"]
T = beats()
END = round(voice_end() + 0.25 + OUTRO, 2)
C = NAME + "/cards/"
P = "puppets/"
B, A, S = 0, 80, 160          # playa, pueblo costero, espacio


def box(x, y, z, w, h, d, col=None, tex=None, rep=None):
    o = {"type": "box", "pos": [x, y, z], "size": [w, h, d]}
    if tex:
        o.update({"texture": tex, "repeat": rep or [4, 4]})
    else:
        o["color"] = col
    return o


def card(img, x, y, z, w, h, rot=0):
    return {"type": "plane", "image": C + img, "pos": [x, y, z], "size": [w, h], "rotY": rot}


def house(x, z, w, h, d, wallc, roof):
    return {"type": "house", "pos": [x, 0, z], "size": [w, h, d], "color": wallc, "roof": roof}


props = [
    # B: playa del ecuador (arena del suelo global + mar al fondo + palmeras)
    box(B, 0, -16, 120, 0.03, 20, tex="textures/mar_agua.jpg", rep=[14, 3]),
    box(B, 0, -5.6, 120, 0.035, 1.2, tex="textures/shore.jpg", rep=[20, 1]),
    card("palm.png", B - 1.6, 0, -0.9, 1.9, 3.26),
    card("palm.png", B + 4.2, 0, -3.2, 2.2, 3.77),
    card("palm.png", B - 6.5, 0, -2.6, 2.3, 3.94),
    card("palm.png", B + 9.0, 0, -2.2, 2.0, 3.43),
    {"type": "barrel", "pos": [B + 2.3, 0, -1.6], "r": 0.28, "h": 0.6, "color": "#3fc1c9"},
    card("scale.png", B + 24.0, 0.0, 0.32, 1.25, 0.59),
    # A: pueblo costero de colores (calle de adoquines)
    box(A, 0, -2, 40, 0.04, 16, tex="textures/cobble.jpg", rep=[10, 4]),
    house(A - 8.0, -7.0, 5.0, 4.0, 4.0, "#3fc1c9", "#f2f2f2"),
    house(A - 1.5, -8.0, 6.5, 5.0, 4.5, "#f6c945", "#d0553a"),
    house(A + 5.5, -7.0, 5.0, 3.8, 4.0, "#f28fb0", "#f2f2f2"),
    house(A + 11.5, -7.5, 5.0, 4.4, 4.0, "#8fd16b", "#d0553a"),
    card("palm.png", A - 4.6, 0, -4.4, 2.0, 3.43),
    card("palm.png", A + 8.6, 0, -4.2, 2.0, 3.43),
    card("car.png", A + 1.0, 0.0, -1.6, 2.6, 1.37),
    card("cow.png", A - 3.4, 0.0, -2.2, 1.9, 1.4),
    # S: el espacio (pared de estrellas, suelo oscuro que no se ve)
    box(S, 0, -2, 40, 0.04, 20, col="#2b367a"),
    {"type": "plane", "image": C + "stars.jpg", "pos": [S, -6.0, -3.0], "size": [34, 18]},
    card("earth_nospin.png", S + 4.2, 0.9, -0.6, 2.6, 2.6),
]


def brainy(i, x, z, face="neutral", h=1.6):
    return {"id": i, "puppet": P + "brainy", "pos": [x, 0, z], "height": h, "face": face}


def extra(i, who, x, z, h=1.72, face="neutral", flip=False):
    c = {"id": i, "puppet": P + who, "pos": [x, 0, z], "height": h, "face": face}
    if flip:
        c["flip"] = True
    return c


chars = [
    brainy("b0", B, 0.2),                       # playa
    brainy("bS", B + 24.0, 0.35),               # sobre la báscula
    extra("pez", "o_pez", B + 1.3, 0.9, 0.55),  # el pez que se queda en la arena
    extra("tierra", "o_tierra", S, -0.4, 2.7, "feliz"),
    # pueblo
    brainy("bA", A + 3.2, 0.4, "nervous"),
    extra("t0", "x_town0", A - 2.2, -0.4), extra("t1", "x_town1", A - 0.6, -0.9, 1.66),
    extra("t2", "x_town2", A + 1.0, -0.3, 1.7), extra("t3", "x_mum", A - 3.8, -0.8, 1.66),
    extra("dog", "o_perro", A - 1.4, 0.6, 0.7),
]
for c in chars:
    if c["id"] == "tierra":
        c["pos"][1] = 0.25


def act(at, who, **k):
    d = {"at": at, "who": who}; d.update(k); return d


def sh(i, **k):
    d = {"start": T[i]}; d.update(k); return d


night_t = round(word_time("seis", 2) - 0.05, 2)    # "…y seis meses de noche"
shots = [
    # 0 cuadro 0: Brainy en la playa, todo tranquilo
    sh(0, target="b0", headWidth=0.3, yaw=-10, pitch=4, frameY=0.06, zoom=8, pan=[14, 4],
       actions=[act(0, "b0", face="neutral", pose={"armL": 25, "armR": -25}),
                act(2.2, "b0", face="nervous", pose={"armL": 60, "armR": -60}, shake=0.4)]),
    # 1 sale volando de lado a 1.670 km/h
    sh(1, target="b0", headWidth=0.22, yaw=14, zoom=12, pan=[-30, 0], out="cut",
       actions=[act(0.0, "b0", face="shocked", pose={"armL": 150, "armR": -150}, shake=1.4),
                act(0.15, "b0", to=[B + 7.5, 0, 0.6], over=0.7, hop=0.9),
                act(1.4, "b0", to=[B + 10.0, 0, 0.9], over=1.6, hop=0.5)]),
    # 2 espacio: la Tierra feliz, girando
    sh(2, target="tierra", headWidth=0.55, yaw=-6, zoom=6, pan=[-14, 0],
       actions=[act(0, "tierra", face="feliz"), act(1.9, "tierra", face="sobrado")]),
    # 3 playa: Brainy de vuelta, saluda como si nada
    sh(3, target="b0", headWidth=0.28, yaw=-16, frameY=0.05, zoom=9, pan=[18, 0],
       actions=[act(0, "b0", to=[B, 0, 0.2], over=0.02, face="happy", pose={"armR": -150, "armL": 10}),
                act(0.5, "b0", pose={"armR": -120}), act(0.9, "b0", pose={"armR": -155}), act(1.3, "b0", pose={"armR": -120}),
                act(2.0, "b0", face="neutral", pose={"armR": -20})]),
    # 4 espacio: la Tierra FRENA
    sh(4, target="tierra", headWidth=0.6, yaw=8, zoom=12, pan=[16, 0], out="cut",
       actions=[act(0, "tierra", face="frena", shake=1.6), act(1.9, "tierra", face="apretados", shake=0.8)]),
    # 5 viento: Brainy se agarra a la palmera
    sh(5, target="b0", headWidth=0.26, yaw=22, frameY=0.04, zoom=10, pan=[-20, 0],
       actions=[act(0, "b0", to=[B - 1.15, 0, -0.55], over=0.02, face="nervous", pose={"armL": 95, "armR": 70}, shake=1.8),
                act(2.2, "b0", face="shouting", shake=2.2), act(4.0, "b0", face="nervous", shake=1.6)]),
    # 6 pueblo: casas, árboles y autos… y la gente sale volando
    sh(6, target="bA", headWidth=0.13, yaw=-14, pitch=6, frameY=0.02, zoom=9, pan=[24, 0],
       actions=[act(0.5, "t0", to=[A + 14, 0, -0.4], over=0.9, hop=1.2, face="shocked"),
                act(0.8, "t1", to=[A + 15, 0, -0.9], over=0.9, hop=1.4, face="shocked"),
                act(1.0, "dog", to=[A + 14, 0, 0.6], over=0.8, hop=1.6),
                act(1.3, "t2", to=[A + 16, 0, -0.3], over=0.9, hop=1.1, face="shocked"),
                act(1.7, "t3", to=[A + 15, 0, -0.8], over=1.0, hop=1.3, face="shocked"),
                act(0.0, "bA", face="shocked", pose={"armL": 140, "armR": -140}, shake=1.6)]),
    # 7 y el mar también: el pez se queda en la arena mirando a cámara
    sh(7, target="pez", headWidth=0.32, yaw=-12, pitch=10, zoom=12, pan=[16, 0], out="cut",
       actions=[act(0, "b0", to=[B - 0.4, 0, 0.2], over=0.02, face="confused", pose={"armL": 40, "armR": -40}),
                act(0, "pez", shake=0.6), act(2.4, "pez", hop=0.25)]),
    # 8 espacio: sin giro, los océanos se van a los polos
    sh(8, frameY=0.0, anchor=[S + 4.2, 2.2, -0.6], distance=7.2, yaw=-4, zoom=9, pan=[-10, 0],
       actions=[act(0, "tierra", face="reojo"), act(2.6, "tierra", face="susto", shake=0.7)]),
    # 9 Y ojo: no sales al espacio (salta y vuelve a caer)
    sh(9, target="b0", headWidth=0.26, yaw=12, frameY=0.05, zoom=10, pan=[-16, 4],
       actions=[act(0, "b0", to=[B, 0, 0.2], over=0.02, face="confused", pose={"armL": 150, "armR": -150}),
                act(0.4, "b0", hop=0.9), act(1.4, "b0", hop=0.6), act(2.4, "b0", face="nervous", pose={"armL": 20, "armR": -20})]),
    # 10 pesarías un poquito más: la báscula
    sh(10, target="bS", headWidth=0.28, yaw=-14, pitch=6, frameY=0.1, zoom=12, pan=[14, 0], out="cut",
       actions=[act(0, "bS", face="confused", pose={"armL": 30, "armR": -30}), act(1.2, "bS", face="shouting", shake=1.2, pose={"armL": 110, "armR": -110})]),
    # 11 lo peor es el reloj: la Tierra suda
    sh(11, target="tierra", headWidth=0.6, yaw=-10, zoom=10, pan=[14, 0],
       actions=[act(0, "tierra", face="sudor", shake=0.5), act(1.6, "tierra", face="abajo")]),
    # 12 un día = un año: sol sin parar… y de noche
    sh(12, target="b0", headWidth=0.24, yaw=-20, pitch=4, frameY=0.04, zoom=7, pan=[18, 0],
       actions=[act(0, "b0", to=[B + 0.4, 0, 0.2], over=0.02, face="happy", pose={"armL": 140, "armR": -140}),
                act(night_t - T[12], "b0", face="nervous", pose={"armL": 50, "armR": -50}, shake=0.8),
                act(night_t - T[12] + 1.2, "b0", face="shocked")]),
    # 13 loop: playa como el cuadro 0 (sin moverte…)
    sh(13, target="b0", headWidth=0.3, yaw=-10, pitch=4, frameY=0.06, zoom=8, pan=[14, 4], out="cut",
       actions=[act(0, "b0", to=[B, 0, 0.2], over=0.02, face="neutral", pose={"armL": 25, "armR": -25}),
                act(3.6, "b0", face="confused", pose={"head": 8})]),
    # 14 remate: ¡¿ESPERA… QUÉ?!
    sh(14, target="b0", headWidth=0.3, yaw=4, frameY=0.04, zoom=8, pan=[0, 6],
       actions=[act(0, "b0", face="shocked", pose={"armL": 150, "armR": -150, "head": 0}, shake=1.8),
                act(1.6, "b0", hop=0.35), act(2.4, "b0", hop=0.3)]),
]


def loc(s):
    x = next(c for c in chars if c["id"] == s["target"])["pos"][0] if "target" in s else s["anchor"][0]
    return round(x / 80)


for a, b in zip(shots, shots[1:]):
    if loc(a) != loc(b) and a.get("out") != "cut":
        a["out"] = "dissolve"; a["outDur"] = 0.35

DAY = {"sun": {"azimuth": 35, "elevation": 58, "color": "#fff0c8", "intensity": 2.7},
       "sky": {"top": "#3fa9e6", "horizon": "#ffe0b0"}, "fill": {"sky": "#8ea2ff", "ground": "#6a3b6e", "intensity": 1.1}}
scene = {
    "fps": 30,
    "audio": {"voice": NAME + "/audio/voice.mp3"},
    "words": NAME + "/audio/words.json",
    "captions": {"wordsPer": 1},
    "moods": {
        "day": DAY,
        "wind": {"sun": {"azimuth": 70, "elevation": 35, "color": "#ffd9a0", "intensity": 2.3},
                 "sky": {"top": "#6c7fb8", "horizon": "#d8b890"}, "fill": {"sky": "#8a96d8", "ground": "#5a3b5e", "intensity": 1.2}},
        "space": {"sun": {"azimuth": -50, "elevation": 30, "color": "#ffffff", "intensity": 2.6},
                  "sky": {"top": "#0d1230", "horizon": "#26306a"}, "fill": {"sky": "#8a9aff", "ground": "#4a4a8a", "intensity": 1.7}, "exposure": 1.45},
        "hot": {"sun": {"azimuth": 10, "elevation": 75, "color": "#ffe2a0", "intensity": 3.0},
                "sky": {"top": "#4fb6f0", "horizon": "#fff0c0"}, "fill": {"sky": "#9fb0ff", "ground": "#7a4a50", "intensity": 1.2}},
        "night": {"sun": {"azimuth": -40, "elevation": 40, "color": "#a9bcff", "intensity": 1.8},
                  "sky": {"top": "#1d2a6e", "horizon": "#6268b4"}, "fill": {"sky": "#7686ee", "ground": "#4c3f8c", "intensity": 1.6}, "exposure": 1.2},
    },
    "lighting": [
        {"t": 0, "mood": "day"},
        {"t": T[2], "mood": "space", "fade": 0.3}, {"t": T[3], "mood": "day", "fade": 0.3},
        {"t": T[4], "mood": "space", "fade": 0.2}, {"t": T[5], "mood": "wind", "fade": 0.3},
        {"t": T[7], "mood": "day", "fade": 0.3},
        {"t": T[8], "mood": "space", "fade": 0.3}, {"t": T[9], "mood": "day", "fade": 0.3},
        {"t": T[11], "mood": "space", "fade": 0.3}, {"t": T[12], "mood": "hot", "fade": 0.3},
        {"t": night_t, "mood": "night", "fade": 0.6}, {"t": T[13], "mood": "day", "fade": 0.2},
    ],
    "ground": {"texture": "textures/beach_sand.jpg", "repeat": [140, 140]},
    "backdrop": {"image": "bg/mar_cielo.jpg", "blur": 3},
    "ink": {"set": 4},
    "characters": chars,
    "props": props,
    "shots": shots,
    "end": END,
}
out = os.path.join(ROOT, "canal", NAME + ".json")
json.dump(scene, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(shots), "planos", f"voz {duration():.2f}s, video {END}s ->", out)
