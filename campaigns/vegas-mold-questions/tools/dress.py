"""Put this video's narration, sound effects, captions and labels on footage from an AI video model.
Usage: dress.py <video#> <footage.mp4> <out.mp4> [start_seconds]   (start = where the footage begins on our timeline)"""
import json, pathlib, subprocess, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parent.parent; n, src, out = sys.argv[1:4]; t0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0; D = R/f"build/v{n}"; W, H = 1080, 1920
ov = []
for l in open(D/"ov/list.txt"):
    q = l.split(); w, h, x, y = map(int, q[1:5]); ov.append((q[0], w, h, x, y, *map(float, q[5:10])))
sm = lambda x: (lambda v: v*v*(3-2*v))(min(1, max(0, x))); cache = {}
def spr(f, w, h):
    if f not in cache: cache[f] = np.fromfile(D/"ov"/f, np.uint8).reshape(h, w, 4).astype(np.float32)
    return cache[f]
dur = min(float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip().strip(",")), json.load(open(D/"shots.json"))["total"]/30-t0)
a = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", f"fps=30,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
b = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-ss", str(t0), "-i", str(D/"mix.wav"), "-af", f"afade=t=out:st={dur-0.4}:d=0.4", "-t", f"{dur}", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "12M", "-bufsize", "24M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for i in range(round(dur*30)):
    r = a.stdout.read(W*H*3)
    if len(r) < W*H*3: break
    im = np.frombuffer(r, np.uint8).reshape(H, W, 3).copy(); t = t0+i/30
    for f, w, h, x, y, s, e, fi, fo, dy in ov:
        if not s-.001 <= t < e-.001: continue
        al = (sm((t-s+.017)/fi) if fi else 1)*(1-sm((t-e+fo)/fo) if fo else 1); y += int(dy*(1-(sm((t-s)/fi) if fi else 1))); p = spr(f, w, h); k = p[..., 3:]/255*al; z = im[y:y+h, x:x+w]; im[y:y+h, x:x+w] = (z+(p[..., :3]-z)*k+.5).astype(np.uint8)
    b.stdin.write(im.tobytes())
b.stdin.close(); b.wait(); a.kill(); print(out, round(dur, 2), "s")
