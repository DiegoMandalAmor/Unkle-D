"""Escena del short de los mosquitos (es; en/fr listos cuando beats.py tenga sus palabras).
Uso: python build_scene.py es|en|fr  -> canal/mosquito.json (o en-/fr-mosquito.json)
Reglas: nada encima de las cabezas; carteles de pared solo en primeros planos sin gente; 7 locaciones."""
import json, os, sys
from beats import beats, duration, SCENE, ROOT

LANG = sys.argv[1] if len(sys.argv) > 1 else "es"
NAME = SCENE[LANG]
T = beats(LANG)
DUR = duration(LANG)
C = NAME + "/cards/"
P = "puppets/"
PL = "textures/plaster.jpg"
NUM = {"es": "n600k.png", "en": "n600k_en.png", "fr": "n600k_fr.png"}[LANG]


def floor(x, col, w=16, d=12):
    return {"type": "box", "pos": [x, 0, -1], "size": [w, 0.04, d], "color": col}


def wall(x, col, z=-3.2, h=4.6, tex=True, w=16):
    o = {"type": "wall", "pos": [x, 0, z], "size": [w, h, 0.3], "color": col}
    if tex:
        o.update({"texture": PL, "repeat": [5, 2]})
    return o


def card(img, x, y, z, w, h, rot=0):
    return {"type": "plane", "image": C + img, "pos": [x, y, z], "size": [w, h], "rotY": rot}


def box(x, y, z, w, h, d, col):
    return {"type": "box", "pos": [x, y, z], "size": [w, h, d], "color": col}


def house(x, z, w, h, d, roof, wallc=None):
    o = {"type": "house", "pos": [x, 0, z], "size": [w, h, d], "roof": roof}
    if wallc:
        o["color"] = wallc
    else:
        o["wall"] = PL
    return o


def tree(x, z, s=1.3, col="#5f9a4c"):
    return {"type": "tree", "pos": [x, 0, z], "scale": s, "color": col}


# locations: hut bedroom, tropical town square (Florida), riverbank, clinic, research hut, lab, Arctic
D, A, W, H, E, Lb, N = 0, 80, -80, 160, -160, 240, -240
TIN = "#9aa9b3"
props = [
    # D: bamboo hut bedroom at night, bed under a mosquito net, window to the jungle
    floor(D, "#9a6a3c"), wall(D, "#d9b26a"),
    box(D - 2.3, 0, -1.7, 2.6, 0.55, 1.6, "#f4f0fa"), box(D - 2.3, 0.55, -2.3, 0.9, 0.2, 0.45, "#ffffff"),
    card("net.png", D - 2.3, 0, -1.0, 2.8, 2.66),
    card("window.png", D + 1.7, 1.2, -3.0, 1.4, 1.4),
    box(D + 2.0, 0, -2.6, 0.8, 0.8, 0.6, "#7a4f2e"),
    card("mosquito_small.png", D + 0.42, 1.22, 0.62, 0.5, 0.34),
    # A: tropical town square (turquoise / yellow / pink houses, tin roofs, palms, fruit stall)
    floor(A, "#e2c79a", 30, 20),
    house(A - 6.5, -7.5, 5, 4, 4, TIN, "#3fc1c9"), house(A + 0.5, -9.5, 7, 5.2, 5, TIN, "#f6c945"),
    house(A + 7.5, -7.5, 5, 3.8, 4, TIN, "#f28fb0"),
    card("palm.png", A - 3.6, 0, -4.4, 2.2, 3.77), card("palm.png", A + 4.0, 0, -4.8, 2.0, 3.43),
    card("palm.png", A - 10.0, 0, -4.0, 2.3, 3.94), card("banana.png", A + 10.0, 0, -3.6, 2.0, 2.17),
    card("banana.png", A - 8.2, 0, -2.8, 1.6, 1.74),
    box(A - 5.6, 0, -2.2, 2.0, 0.8, 0.9, "#a0623a"), card("fruit.png", A - 5.6, 0.8, -1.8, 1.6, 0.96),
    box(A + 6.2, 0, 0.35, 0.9, 0.62, 0.7, "#c49a6c"), card("box_mosq.png", A + 6.2, 0.62, 0.72, 0.62, 0.62),
    # W: riverbank in the jungle
    floor(W, "#6fae5a", 30, 20),
    box(W - 3.6, 0, -1.0, 5.0, 0.03, 3.0, "#3f9ad0"), box(W, 0, -6.5, 30, 0.03, 4.0, "#3f9ad0"),
    box(W + 4.5, 0, -3.2, 3.0, 0.25, 1.0, "#9a6a3c"),
    card("palm.png", W - 9.0, 0, -4.0, 2.3, 3.94), card("palm.png", W + 2.6, 0, -5.0, 2.2, 3.77), card("palm.png", W + 9.0, 0, -4.6, 2.0, 3.43),
    card("banana.png", W - 6.0, 0, -3.4, 1.9, 2.06), card("banana.png", W + 6.6, 0, -2.6, 1.7, 1.85),
    card("bush.png", W + 0.5, 0, -3.6, 2.4, 1.44),
    box(W - 6.6, 0, -0.6, 0.9, 0.45, 0.9, "#a0623a"), card("flower_male.png", W - 6.6, 0.45, -0.12, 0.85, 0.82),
    card("fish_bird.png", W - 3.4, 0.03, 0.6, 1.5, 0.87),
    # H: open tropical clinic (white walls, turquoise band, beds with nets)
    floor(H, "#e6e0d0", 16, 24), wall(H, "#ffffff", h=3.2), box(H, 0, -3.0, 16, 1.0, 0.06, "#3fc1c9"),
    box(H - 2.4, 0, -1.9, 1.6, 0.55, 1.1, "#ffffff"), box(H, 0, -1.9, 1.6, 0.55, 1.1, "#ffffff"), box(H + 2.4, 0, -1.9, 1.6, 0.55, 1.1, "#ffffff"),
    card("net.png", H - 2.4, 0, -2.2, 1.9, 1.8), card("net.png", H, 0, -2.2, 1.9, 1.8), card("net.png", H + 2.4, 0, -2.2, 1.9, 1.8),
    card("palm.png", H + 6.6, 0, -2.4, 1.6, 2.74),
    # E: research hut (wooden wall, pinned posters, bamboo posts; people stay far right)
    floor(E, "#8a5a33", 18, 12), wall(E, "#c08a55", w=18),
    card("mosquito.png", E - 6.5, 1.0, -3.0, 2.0, 1.31), card("shark.png", E - 3.6, 1.0, -3.0, 2.0, 1.1),
    card("mosquito_f.png", E - 0.8, 1.0, -3.0, 2.0, 1.31), card("insects.png", E + 2.0, 1.0, -3.0, 2.0, 1.16),
    card(NUM, E + 4.9, 1.3, -3.0, 2.2, 2.2 * 0.5),
    box(E - 8.6, 0, -2.6, 0.3, 4.4, 0.3, "#d9b26a"), box(E + 7.4, 0, -2.6, 0.3, 4.4, 0.3, "#d9b26a"),
    card("banana.png", E + 8.4, 0, -1.8, 1.6, 1.74),
    # Lb: green lab (dead-mosquito poster on the LEFT, people on the RIGHT)
    floor(Lb, "#c8cfd2"), wall(Lb, "#cdeec0"),
    card("mosquito_dead.png", Lb - 5.4, 1.0, -3.0, 2.0, 1.31),
    box(Lb + 2.2, 0, -1.6, 2.6, 0.85, 0.9, "#7a8a96"),
    box(Lb + 7.4, 0, -2.7, 1.6, 2.2, 0.6, "#8a9aa6"),
    # N: Arctic tundra (tall pale wall hides the jungle backdrop)
    floor(N, "#f3f6fa", 30, 20), wall(N, "#cfe4f5", z=-7, h=7, tex=False, w=30),
    box(N - 8, 0, -6, 6, 1.6, 2, "#e8eef6"), box(N + 6, 0, -6.2, 7, 2.2, 2, "#dde8f3"),
    tree(N - 6, -4.5, 1.3, "#3f6f5a"), tree(N + 7.5, -4.2, 1.2, "#3f6f5a"),
    card("caribou.png", N - 2.2, 0, -1.4, 2.3, 2.13),
    card("swarm.png", N - 4.6, 0.7, -1.2, 1.8, 1.29),
]


def hero(i, x, z, face="neutral"):
    return {"id": i, "puppet": P + "hero", "pos": [x, 0, z], "height": 1.8, "face": face}


def extra(i, who, x, z, h=1.72, face="neutral", flip=False):
    c = {"id": i, "puppet": P + ("prof" if who == "prof" else "x_" + who), "pos": [x, 0, z], "height": h, "face": face}
    if flip:
        c["flip"] = True
    return c


chars = [
    hero("hD", D, 0.3, "nervous"),
    # plaza crowd
    hero("hA", A, -0.2, "happy"),
    extra("c1", "town0", A - 2.0, -1.0, 1.72, "happy"), extra("c2", "town3", A - 1.1, -0.4, 1.65, "happy"),
    extra("c3", "randy", A + 1.1, -0.4, 1.72, "happy"), extra("c4", "angus", A + 2.0, -1.0, 1.75, "happy"),
    extra("c5", "mum", A - 2.9, -2.0, 1.66, "happy"), extra("c6", "collector", A + 2.9, -2.0, 1.7, "happy"),
    extra("fS", "scientist", A + 7.2, 0.2, 1.75, flip=True), extra("w1", "driver", A - 7.5, 0.6),
    # park
    hero("hW", W + 1.6, 0.4, "confused"), extra("pW1", "town2", W + 4.5, -0.8, 1.7), extra("pW2", "town1", W + 6.0, -1.6, 1.65, flip=True),
    # hospital
    extra("q1", "angus", H - 2.0, -0.9, 1.75), extra("q2", "randy", H + 0.4, -0.9, 1.72), extra("q3", "town2", H + 2.8, -0.9, 1.7),
    extra("nH", "nurse", H + 3.6, 0.3, 1.66),
    # museum: hero far right
    hero("hE", E + 7.6, 0.6, "shocked"),
    # lab
    extra("s1", "scientist", Lb + 1.2, -0.6, 1.75), extra("pr", "prof", Lb + 3.3, -0.6, 1.75), hero("hL", Lb + 5.0, 0.3),
    # Arctic
    hero("hN", N + 1.0, 0.2, "nervous"),
]


def act(at, who, **k):
    d = {"at": at, "who": who}; d.update(k); return d


def clap(t, *ids, h=0.18):
    out = []
    for k, i in enumerate(ids):
        out += [act(t + 0.07 * k, i, face="happy", pose={"armL": 130, "armR": -130}, hop=h), act(t + 0.45 + 0.07 * k, i, hop=h)]
    return out


def sh(i, **k):
    d = {"start": T[i]}; d.update(k); return d


CROWD = ("c1", "c2", "c3", "c4", "c5", "c6")
shots = [
    # 0 hook: night, a mosquito in front of him -> CLAP
    sh(0, target="hD", headWidth=0.24, yaw=-8, zoom=12, pan=[18, 6],
       actions=[act(0, "hD", face="nervous", pose={"armL": 60, "armR": -60}), act(1.0, "hD", face="shouting", pose={"armL": 25, "armR": -25}, shake=0.6),
                act(1.9, "hD", face="happy", hop=0.25)]),
    # 1 the plaza celebrates (600.000 lives)
    sh(1, anchor=[A, 1.2, -0.6], distance=6.5, yaw=12, pitch=4, zoom=10, pan=[-22, 6],
       actions=[act(0.1, "hA", pose={"armR": -150, "armL": 150}, hop=0.35), act(0.9, "hA", hop=0.35)] + clap(0.0, *CROWD, h=0.25)),
    # 2 nature barely notices (park, people stroll)
    sh(2, anchor=[W + 1.8, 1.3, -0.6], distance=9, yaw=-14, pitch=8, zoom=8, pan=[24, 0],
       actions=[act(0, "pW1", to=[W - 0.5, 0, -0.8], walk=True, over=3.2), act(0.3, "pW2", to=[W + 3.4, 0, -1.8], walk=True, over=3.0),
                act(1.4, "hW", face="confused", pose={"armL": 50, "armR": -50, "head": 8})]),
    # 3 step by step: he walks across the plaza
    sh(3, target="hA", headWidth=0.17, yaw=24, frameY=0.05, zoom=8, pan=[-26, 0], out="cut",
       actions=[act(0, "hA", face="happy", pose={"armL": 0, "armR": 0}, to=[A - 1.6, 0, 0.6], walk=True, over=1.4),
                act(0, "w1", to=[A - 3.0, 0, 0.6], walk=True, over=1.4)]),
    # 4 the mosquito (poster)
    sh(4, frameY=0.0, anchor=[E - 6.5, 1.65, -3.0], distance=5.6, yaw=-10, zoom=12, pan=[22, 0]),
    # 5 the deadliest animal: hero scared
    sh(5, target="hE", headWidth=0.27, yaw=-18, zoom=12, pan=[16, 4], out="cut", actions=[act(0, "hE", face="shocked", shake=1.4, pose={"armL": 60, "armR": -60})]),
    # 6 sharks: about 10 a year
    sh(6, frameY=0.0, anchor=[E - 3.6, 1.55, -3.0], distance=5.6, yaw=12, zoom=12, pan=[-22, 0]),
    # 7 malaria: hospital beds
    sh(7, anchor=[H + 0.6, 1.1, -1.0], distance=10.5, yaw=-14, pitch=8, zoom=8, pan=[22, 0],
       actions=[act(0, "q1", shake=0.8), act(0.3, "q2", shake=0.8), act(0.15, "q3", shake=0.8), act(0, "nH", to=[H + 1.4, 0, 0.3], walk=True, over=1.6)]),
    # 8 almost 600.000: the nurse is shocked
    sh(8, target="nH", headWidth=0.27, yaw=14, zoom=12, pan=[-14, 0], out="cut", actions=[act(0, "nH", face="shocked", shake=1.3, pose={"armL": 140, "armR": -140})]),
    # 9 only females bite
    sh(9, frameY=0.0, anchor=[E - 0.8, 1.65, -3.0], distance=5.6, yaw=-12, zoom=13, pan=[20, 0]),
    # 10 males drink nectar
    sh(10, frameY=0.0, anchor=[W - 6.6, 0.88, -0.12], distance=2.7, yaw=-8, pitch=6, zoom=13, pan=[-18, 0]),
    # 11 ...like bees
    sh(11, target="hW", headWidth=0.28, yaw=-16, zoom=12, pan=[14, 0], out="cut", actions=[act(0, "hW", face="confused", pose={"armL": 60, "armR": -60, "head": -10})]),
    # 12 if they disappear: the park
    sh(12, anchor=[W + 1.4, 1.2, -0.4], distance=8.0, yaw=16, pitch=8, zoom=8, pan=[-22, 0],
       actions=[act(0.2, "hW", face="happy", pose={"armR": -150, "armL": 0}, hop=0.25), act(0.2, "pW1", to=[W + 3.6, 0, -0.8], walk=True, over=2.2)]),
    # 13 fish and birds lose food
    sh(13, frameY=0.0, anchor=[W - 3.4, 0.45, 0.6], distance=4.0, yaw=-10, pitch=14, zoom=12, pan=[16, 0]),
    # 14 scientists say
    sh(14, anchor=[Lb + 2.4, 1.2, -0.6], distance=6.0, yaw=-16, pitch=6, zoom=9, pan=[22, 0],
       actions=[act(0, "s1", face="happy", pose={"armR": -120}), act(0.4, "pr", face="happy", hop=0.12), act(0.8, "s1", hop=0.12)]),
    # 15 other insects
    sh(15, frameY=0.0, anchor=[E + 2.0, 1.6, -3.0], distance=5.6, yaw=10, zoom=12, pan=[-20, 0]),
    # 16 the Arctic caribou
    sh(16, anchor=[N - 0.6, 1.2, -0.6], distance=11, yaw=-8, pitch=6, zoom=8, pan=[22, 0],
       actions=[act(0, "hN", face="nervous", shake=1.0, pose={"armL": 30, "armR": -30})]),
    # 17 swarms so thick...
    sh(17, frameY=0.0, anchor=[N - 3.5, 1.2, -1.3], distance=5.6, yaw=6, pitch=4, zoom=14, pan=[-26, 0]),
    # 18 without them, it would migrate differently: he walks off
    sh(18, target="hN", headWidth=0.18, yaw=20, frameY=0.05, zoom=8, pan=[-22, 0],
       actions=[act(0, "hN", face="happy", pose={"armL": 0, "armR": 0}, to=[N + 3.6, 0, 0.6], walk=True, over=1.8)]),
    # 19 the craziest part (shock, hard cut)
    sh(19, target="hL", headWidth=0.3, yaw=-14, zoom=14, pan=[12, 6], out="cut", actions=[act(0, "hL", face="shocked", shake=1.2, pose={"armL": 140, "armR": -140})]),
    # 20 we're already trying (lab)
    sh(20, anchor=[Lb + 2.6, 1.2, -0.4], distance=6.0, yaw=14, pitch=6, zoom=9, pan=[-22, 0],
       actions=[act(0, "s1", face="happy", pose={"armR": -150}, hop=0.2), act(0.2, "pr", face="happy", pose={"armL": 150}), act(0.3, "hL", face="happy", hop=0.2)]),
    # 21 2021, Florida: the scientist arrives with the box
    sh(21, anchor=[A + 6.4, 1.1, 0.2], distance=6.0, yaw=-10, pitch=6, zoom=8, pan=[22, 0],
       actions=[act(0, "c4", to=[A + 3.6, 0, -0.6], walk=True, over=1.6), act(0, "fS", face="happy", pose={"armR": -60}),
                act(0.2, "c6", to=[A + 4.0, 0, -1.6], walk=True, over=1.5)]),
    # 22 they released modified mosquitoes
    sh(22, frameY=0.0, anchor=[A + 6.2, 0.95, 0.72], distance=1.8, yaw=-12, pitch=10, zoom=14, pan=[18, 0]),
    # 23 whose daughters die before they can bite
    sh(23, frameY=0.0, anchor=[Lb - 5.4, 1.65, -3.0], distance=5.6, yaw=-10, zoom=13, pan=[18, 0]),
    # 24 600.000 lives a year
    sh(24, frameY=0.0, anchor=[E + 4.9, 1.85, -3.0], distance=6.8, yaw=4, zoom=10, pan=[-6, 0], out="cut"),
    # 25 ...for a bug almost nobody would miss
    sh(25, target="hA", headWidth=0.19, yaw=-10, frameY=0.04, zoom=10, pan=[-16, 6],
       actions=[act(0.1, "hA", face="happy", pose={"armR": -150, "armL": 150}, hop=0.35), act(1.0, "hA", hop=0.35)] + clap(0.0, *CROWD, h=0.25)),
]


def loc(s):
    x = next(c for c in chars if c["id"] == s["target"])["pos"][0] if "target" in s else s["anchor"][0]
    return round(x / 80)


for a, b in zip(shots, shots[1:]):
    if loc(a) != loc(b):
        a["out"] = "dissolve"
        a["outDur"] = 0.35
    elif a.get("out") == "dissolve":
        a["out"] = "glide"

DAY = {"sun": {"azimuth": 35, "elevation": 55, "color": "#fff0c8", "intensity": 2.6},
       "sky": {"top": "#3fa9e6", "horizon": "#ffd9a0"}, "fill": {"sky": "#8ea2ff", "ground": "#6a3b6e", "intensity": 1.1}}
scene = {
    "fps": 30,
    "audio": {"voice": NAME + "/audio/voice.mp3"},
    "words": NAME + "/audio/words.json",
    "captions": {"wordsPer": 1},
    "moods": {
        "day": DAY,
        "night": {"sun": {"azimuth": -40, "elevation": 40, "color": "#a9bcff", "intensity": 1.8},
                  "sky": {"top": "#1d2a6e", "horizon": "#6268b4"}, "fill": {"sky": "#7686ee", "ground": "#4c3f8c", "intensity": 1.6}, "exposure": 1.2},
        "cold": {"sun": {"azimuth": 60, "elevation": 30, "color": "#e6f0ff", "intensity": 2.3},
                 "sky": {"top": "#7fa6e6", "horizon": "#e8f2ff"}, "fill": {"sky": "#a8c4ff", "ground": "#8a9ac8", "intensity": 1.3}},
        "gold": {"sun": {"azimuth": 50, "elevation": 30, "color": "#ffd08a", "intensity": 2.6},
                 "sky": {"top": "#6a7fe0", "horizon": "#ffcf8f"}, "fill": {"sky": "#a0a8ff", "ground": "#7a4a50", "intensity": 1.2}},
    },
    "lighting": [
        {"t": 0, "mood": "night"},
        {"t": T[1], "mood": "day", "fade": 0.3},
        {"t": T[16], "mood": "cold", "fade": 0.4},
        {"t": T[19], "mood": "day", "fade": 0.4},
        {"t": T[24], "mood": "gold", "fade": 0.4},
    ],
    "ground": {"texture": "textures/sand.jpg", "repeat": [120, 120]},
    "backdrop": {"image": "bg/jungle.jpg", "blur": 3},
    "ink": {"set": 4},
    "characters": chars,
    "props": props,
    "shots": shots,
    "end": "audio",
}
out = os.path.join(ROOT, "canal", NAME + ".json")
json.dump(scene, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(LANG, len(shots), "shots", f"{DUR:.2f}s ->", out)
