"""Build a stickman short from frames + voice/original.mp3 (+ optional Kling clips).

usage: python3 ESPANOL/stickman_build.py ESPANOL/pulpo-short p
  needs: frames/<p>01..NN (5–15 shots).png, voice/words.json (faster-whisper word times),
         the recorded lines (one per shot) under "## Guion para grabar" in SCRIPT.md,
         optional clips/<p>NN.mp4 (Kling) that replace the still for that shot.
writes: vo/vo_NN.wav, shots/<p>NN.mp4, plan.json, then runs assemble.py -> final.mp4
"""
import difflib, json, os, re, subprocess, sys, unicodedata

d, pre = sys.argv[1], sys.argv[2]
SK = ".claude/skills/stickman-story-shorts/scripts"
W, H, FPS = 1080, 1920, 30
NUMS = [("cien por ciento", "100%"), ("diez por ciento", "10%"), ("dos por ciento", "2%"),
        ("veinte por ciento", "20%"), ("noventa por ciento", "90%"),
        ("ochenta y seis mil millones", "86 mil millones"), ("quinientos millones", "500 millones"),
        ("tres corazones", "3 corazones"), ("Tres corazones", "3 corazones"),
        ("cinco centímetros", "5 cm"),
        ("veinticinco mil kilómetros por hora", "25.000 km/h"), ("veinte minutos", "20 minutos"),
        ("Treinta y ocho minutos", "38 minutos"), ("doce kilómetros", "12 km"), ("doce mil setecientos", "12.700"),
        ("mil novecientos sesenta y cuatro", "1964"), ("diecisiete años", "17 años"), ("desde cien", "desde 100"),
        ("sesenta y cinco", "65"), ("once días y veinticinco minutos", "11 días y 25 minutos"), ("catorce horas", "14 horas"),
        ("entre ochenta y cien", "entre 80 y 100"), ("dos mil diecinueve", "2019"),
        ("cuatro mil quinientos años", "4.500 años"), ("dos mil quinientos años", "2.500 años"), ("dos mil años", "2.000 años"),
        ("cuatrocientos cincuenta millones", "450 millones"), ("trescientos ochenta y cinco millones", "385 millones"),
        ("sesenta millones", "60 millones"), ("doscientos millones", "200 millones"), ("cuatro extinciones", "4 extinciones"),
        ("cuatrocientos años", "400 años"), ("doscientos veinticinco días", "225 días"), ("doscientos cuarenta y tres", "243"),
        ("cuatrocientos sesenta grados", "460 °C"), ("ocho mil millones", "8.000 millones"), ("siete años", "7 años")]


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in w if unicodedata.category(c) != "Mn"))


def word_times(toks, heard, offset):
    """Real spoken time of each caption token (seconds into its vo file), from the whisper words.
    Tokens whisper misheard get a time between their matched neighbours."""
    hn = [norm(w["w"]) for w in heard]
    tn = [norm(t) for t in toks]
    st = [None] * len(toks)
    en = [None] * len(toks)
    for blk in difflib.SequenceMatcher(None, tn, hn, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            st[blk.a + k] = heard[blk.b + k]["s"] - offset
            en[blk.a + k] = heard[blk.b + k]["e"] - offset
    if st[0] is None:
        st[0], en[0] = heard[0]["s"] - offset, heard[0]["e"] - offset
    if st[-1] is None:
        st[-1], en[-1] = heard[-1]["s"] - offset, heard[-1]["e"] - offset
    for k in range(len(toks)):  # fill gaps linearly between known neighbours
        if st[k] is None:
            j = next(j for j in range(k + 1, len(toks)) if st[j] is not None)
            a0, a1 = en[k - 1], st[j]
            step = (a1 - a0) / (j - k + 1)
            for m in range(k, j):
                st[m], en[m] = a0 + step * (m - k + 1) - step * 0.5, a0 + step * (m - k + 1)
    out = [[t, round(x, 3), round(y, 3)] for t, x, y in zip(toks, st, en)]
    assert all(out[k][1] <= out[k + 1][1] + 1e-6 for k in range(len(out) - 1)), out
    return out


def ff(*a):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *a], check=True)


txt = open(f"{d}/SCRIPT.md", encoding="utf-8").read()
block = txt.split("## Guion para grabar")[1].split("**Notas")[0]
lines = [l.strip() for l in block.splitlines()[1:] if l.strip()]
assert 5 <= len(lines) <= 15, len(lines)  # 15 for ~60 s, ~7 for ~30 s
words = json.load(open(f"{d}/voice/words.json"))
wn = [norm(w["w"]) for w in words]

# start index of each line = first whisper word matching the line's first two words
starts, k = [], 0
for ln in lines:
    ln_n = ln  # whisper writes numbers as digits, so match on the caption form ("38 minutos")
    for a, b in NUMS:
        ln_n = ln_n.replace(a, b)
    near = lambda a, b: a == b or difflib.SequenceMatcher(None, a, b).ratio() >= 0.8  # voice may drop an "s"
    keys = [[norm(x) for x in t.split() if norm(x)][:2] for t in (ln_n, ln)]  # whisper writes "7" or "siete"
    hit = lambda k, key: near(wn[k], key[0]) and (len(key) < 2 or k + 1 >= len(wn) or near(wn[k + 1], key[1]))
    while not any(hit(k, key) for key in keys):
        k += 1
    starts.append(k)
    k += 1
assert starts == sorted(starts) and len(set(starts)) == len(lines), starts

total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                              f"{d}/voice/original.mp3"], capture_output=True, text=True).stdout)
os.makedirs(f"{d}/vo", exist_ok=True)
os.makedirs(f"{d}/shots", exist_ok=True)
caps = []
for ln in lines:
    c = ln.replace("…", " ")
    for a_, b_ in NUMS:
        c = c.replace(a_, b_)
    caps.append(c.split())
fxd = json.load(open(f"{d}/fx.json")) if os.path.exists(f"{d}/fx.json") else {}
for k_, n_ in fxd.get("shift", {}).items():  # {"4": 3}: the first 3 words of line 4 stay on shot 3's image
    i_ = int(k_) - 1
    starts[i_] += n_
    caps[i_ - 1], caps[i_] = caps[i_ - 1] + caps[i_][:n_], caps[i_][n_:]
assert starts == sorted(starts) and len(set(starts)) == len(lines), starts
moves = ["in", "out", "up", "in", "left", "out", "in", "down", "right", "in", "out", "up", "in", "left", "out"]
shots = []
for i, s in enumerate(starts):
    e = (starts[i + 1] - 1) if i < len(lines) - 1 else len(words) - 1
    a = 0 if i == 0 else (words[s - 1]["e"] + words[s]["s"]) / 2
    b = total if i == len(lines) - 1 else (words[e]["e"] + words[e + 1]["s"]) / 2
    vo = f"vo/vo_{i + 1:02d}.wav"
    ff("-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f"{d}/voice/original.mp3", "-ar", "48000", "-ac", "1", f"{d}/{vo}")
    n = f"{pre}{i + 1:02d}"
    clip = f"clips/{n}.mp4"
    if not os.path.exists(f"{d}/{clip}"):
        clip = f"shots/{n}.mp4"
    if clip.startswith("shots/") and not os.path.exists(f"{d}/{clip}"):
        dur = (words[e]["e"] - words[s]["s"]) + 0.8
        fr = int(dur * FPS) + 1
        m, z = moves[i], 0.12  # total zoom over the shot
        zexpr = {"out": f"1+{z}-{z}*on/{fr}"}.get(m, f"1+{z}*on/{fr}")
        cx, cy = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
        if m == "up":
            cy = f"(ih-ih/zoom)*(1-on/{fr})"
        if m == "down":
            cy = f"(ih-ih/zoom)*on/{fr}"
        if m == "left":
            cx = f"(iw-iw/zoom)*(1-on/{fr})"
        if m == "right":
            cx = f"(iw-iw/zoom)*on/{fr}"
        if m in ("up", "down", "left", "right"):
            zexpr = f"1+{z}"
        ff("-loop", "1", "-i", f"{d}/frames/{n}.png", "-vf",
           f"scale=2160:3840,zoompan=z='{zexpr}':x='{cx}':y='{cy}':d={fr}:s={W}x{H}:fps={FPS},format=yuv420p",
           "-frames:v", str(fr), "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", f"{d}/{clip}")
    toks = caps[i]
    shot = {"video": clip, "vo": vo, "caption": " ".join(toks), "src_in": 0.0,
            "words": word_times(toks, words[s:e + 1], a)}
    if i == len(lines) - 1:
        shot["tail"] = 0.8
    cy = json.load(open(f"{d}/fx.json")).get("caption_y", {}).get(str(i + 1)) if os.path.exists(f"{d}/fx.json") else None
    if cy:  # per-shot caption height from fx.json, e.g. {"8": 0.3}
        shot["caption_y"] = cy
    shots.append(shot)

plan = {"out": "final_raw.mp4", "music_gain": 0.12, "sfx_gain": 0.5, "caption_y": 0.70,
        "font": "Liberation Sans", "font_size": 110, "shots": shots}
if os.path.exists(f"{d}/music.wav"):
    plan["music"] = "music.wav"
json.dump(plan, open(f"{d}/plan.json", "w"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, f"{SK}/assemble.py", f"{d}/plan.json"], check=True)

# hook card on the first seconds: "**Gancho en pantalla (cuadro 0):** LINE1|LINE2"
hook = re.search(r"Gancho en pantalla[^:]*:\*\*\s*(.+)", txt).group(1).strip().split("|")
font = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
fxj = json.load(open(f"{d}/fx.json")) if os.path.exists(f"{d}/fx.json") else {}
hold, hook_y = fxj.get("hook_secs", 2.8), fxj.get("hook_y", 250)  # hook_y: move the title off Nico's face
vf = []
for j, h in enumerate(hook):
    tf = f"{d}/vo/hook{j}.txt"
    open(tf, "w", encoding="utf-8").write(h)
    vf.append(f"drawtext=fontfile={font}:textfile={tf}:expansion=none:fontsize={min(92, int(1000 / (0.62 * max(len(x) for x in hook))))}:fontcolor=0xFFD21F:"
              f"borderw=8:bordercolor=black:x=(w-tw)/2:y={hook_y + j * 115}:enable='lt(t,{hold})'")
# optional synthesized SFX (stickman_sfx.py -> sfx.wav), mixed under the voice
if os.path.exists(f"{d}/sfx.json"):
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "stickman_sfx.py"), d], check=True)
ins, au = ["-i", f"{d}/final_raw.mp4"], "[0:a]"
if os.path.exists(f"{d}/sfx.wav"):
    ins += ["-i", f"{d}/sfx.wav"]
    au = "[1:a]volume=0.45[s];[0:a][s]amix=inputs=2:normalize=0:duration=first,"
else:
    au += "anull,"
ff(*ins, "-filter_complex", f"[0:v]{','.join(vf)}[v];{au}loudnorm=I=-14:TP=-1.5:LRA=11[a]",
   "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
   "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{d}/final.mp4")
print("final:", f"{d}/final.mp4")
# optional free video effects (stickman_fx.py: punch zooms, shakes, flashes, speed lines, stickers)
if os.path.exists(f"{d}/fx.json"):
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "stickman_fx.py"), d], check=True)
