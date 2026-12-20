"""Generate a week's frames with the Gemini API (Nano Banana 2), Nico's sheet as reference. One run, no Claude tool calls.

usage: python3 ESPANOL/gemini_img.py oficina/semanas/<semana>.json [slug/name ...]   # default: every missing frame
needs: oficina/semanas/<semana>/IMAGENES.json (from semana.py preparar). The API key is added by the environment's
network secret (header x-goog-api-key on generativelanguage.googleapis.com), so this script never sees it.
Then make the contact sheets: python3 ESPANOL/semana.py bajar <plan> <(echo {})
"""
import base64, json, os, sys, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = f"{ROOT}/canal/stickman/host/candidatos/host_v1.png"
# GA name first, preview as fallback. Cheap run (~0.03 USD/img, 768x1376): GEMINI_MODELS=gemini-3.1-flash-lite-image GEMINI_SIZE=
MODELS = os.environ.get("GEMINI_MODELS", "gemini-3.1-flash-image,gemini-3.1-flash-image-preview").split(",")
SIZE = os.environ.get("GEMINI_SIZE", "2K")
URL = "https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent"

plan = json.load(open(sys.argv[1], encoding="utf-8"))
imgs = json.load(open(f"{ROOT}/oficina/semanas/{plan['semana']}/IMAGENES.json", encoding="utf-8"))
ref = base64.b64encode(open(REF, "rb").read()).decode()
todo = {k: p for k, p in imgs.items() if (k in sys.argv[2:]) or (not sys.argv[2:] and not os.path.exists(f"{ROOT}/ESPANOL/{k.replace('/', '/frames/')}.png"))}


def gen(item):
    key, prompt = item
    body = json.dumps({"contents": [{"parts": [{"inline_data": {"mime_type": "image/png", "data": ref}}, {"text": prompt}]}],
                       "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "9:16", **({"imageSize": SIZE} if SIZE else {})}}}).encode()
    for m in MODELS:
        req = urllib.request.Request(URL.format(m), body, {"Content-Type": "application/json", "x-goog-api-key": "set-by-proxy"})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=180))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                continue  # model name not available, try the next
            return f"FAIL {key}: HTTP {e.code} {e.read()[:300]!r}"
        parts = r.get("candidates", [{}])[0].get("content", {}).get("parts", [])
        data = next((p["inlineData"]["data"] for p in parts if "inlineData" in p), None)
        if not data:
            return f"FAIL {key}: no image ({json.dumps(r)[:300]})"
        open(f"{ROOT}/ESPANOL/{key.replace('/', '/frames/')}.png", "wb").write(base64.b64decode(data))
        return f"OK {key} ({m})"
    return f"FAIL {key}: no model found"


with ThreadPoolExecutor(4) as ex:
    for line in ex.map(gen, todo.items()):
        print(line, flush=True)
