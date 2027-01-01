"""python3 build.py <workdir> <out.mp4>: stills with a slow zoom, captions and sound."""
import json, os, subprocess as sp, sys
import cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); W, out = sys.argv[1:3]
V = json.load(open(H + "/video.json")); fps = V["fps"]; os.makedirs(W, exist_ok=True)
run = lambda *a: sp.run(a, check=True)
run("node", H + "/../../scenes/render.js", W, "1.5", *[s["scene"] for s in V["shots"]])
run("node", H + "/captions.js", W); run(sys.executable, H + "/sound.py", W + "/mix.wav")
ff = sp.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r {fps} -i - -i".split() + [W + "/mix.wav"] +
   "-vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart".split() + [out], stdin=sp.PIPE)
t0 = 0.
for i, s in enumerate(V["shots"]):
    img = cv2.imread(f"{W}/{s['scene']}.png"); ih, iw = img.shape[:2]; n = round((t0 + s["dur"]) * fps) - round(t0 * fps); t0 += s["dur"]
    caps = []
    for k in range(len(s["lines"])):
        c = cv2.imread(f"{W}/cap-{i}-{k+1}.png", -1).astype(np.float32); caps.append((c[..., :3], c[..., 3:] / 255))
    for f in range(n):
        z = s["zoom"][0] + (s["zoom"][1] - s["zoom"][0]) * f / (n - 1); cw, ch = iw / z, ih / z
        x, y = (iw - cw) * s["at"][0], (ih - ch) * s["at"][1]; k = cw / 1920
        fr = cv2.warpAffine(img, np.float32([[k, 0, x], [0, k, y]]), (1920, 1080), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        q = 0 if f < 4 else 1 if f < 30 or len(caps) < 2 else 2
        if q:
            c, a = caps[q - 1]; fr = (fr * (1 - a) + c * a).clip(0, 255).astype(np.uint8)
        ff.stdin.write(fr.tobytes())
ff.stdin.close(); sys.exit(ff.wait())
