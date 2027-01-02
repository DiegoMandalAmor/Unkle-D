"""python3 build.py <workdir> <narration.wav> <out.mp4>: pictures with a slow zoom, timed to the narration, plus music and effects.
Each shot in shots.json: [scene, start second, zoom from, zoom to, focus x, focus y]."""
import json, os, subprocess as sp, sys
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); W, VOICE, OUT = sys.argv[1:4]
V = json.load(open(H + "/shots.json")); fps = V["fps"]; S = V["shots"]
def shot(i):
    cv2.setNumThreads(1)
    name, t0, z0, z1, ax, ay = S[i]; t1 = S[i + 1][1] if i + 1 < len(S) else V["end"]
    n = round(t1 * fps) - round(t0 * fps); img = cv2.imread(f"{W}/{name}.png"); ih, iw = img.shape[:2]
    ff = sp.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r {fps} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -threads 2 -preset fast -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {W}/s{i:03d}.mp4".split(), stdin=sp.PIPE)
    for f in range(n):
        z = z0 + (z1 - z0) * f / max(1, n - 1); cw, ch = iw / z, ih / z; k = cw / 1920
        ff.stdin.write(cv2.warpAffine(img, np.float32([[k, 0, (iw - cw) * ax], [0, k, (ih - ch) * ay]]), (1920, 1080), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).tobytes())
    ff.stdin.close(); assert ff.wait() == 0; return n
if __name__ == "__main__":
    os.makedirs(W, exist_ok=True)
    a = sp.Popen([sys.executable, H + "/sound.py", VOICE, W + "/mix.wav"])
    sp.run(["node", H + "/../../scenes/render.js", W, "1.5", *dict.fromkeys(s[0] for s in S)], check=True)
    with ProcessPoolExecutor(os.cpu_count()) as ex: print("frames", sum(ex.map(shot, range(len(S)))))
    assert a.wait() == 0
    open(W + "/list.txt", "w").writelines(f"file 's{i:03d}.mp4'\n" for i in range(len(S)))
    sp.run(f"ffmpeg -v error -y -f concat -safe 0 -i {W}/list.txt -i {W}/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {OUT}".split(), check=True)
