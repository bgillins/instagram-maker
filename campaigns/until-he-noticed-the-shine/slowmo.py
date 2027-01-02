#!/usr/bin/env python3
"""Cuts the six payoff shots out of real job clips and plays them at half speed.
python3 slowmo.py <folder with the job clips> [piece number ...]      needs ffmpeg, numpy, opencv

Phone clips have 30 pictures a second, so at half speed every picture would be shown twice and the shot would stutter.
The pictures in between are worked out from the movement between two real neighbours (optical flow). Nothing is generated."""
import re, subprocess, sys, pathlib
import numpy as np, cv2
cv2.setNumThreads(2)
OUT = pathlib.Path(__file__).resolve().parent / 'assets/clips'
W, H, N, FPS, SPEED = 720, 1280, 42, 30, 0.5          # size of a piece, pictures per piece
PIECES = {                                            # clip, first second used, what the 9:16 cut is centred on (0 left, 1 right)
    1: ('J159', 3.60, .50, 'wand-on-wet-marble'),
    2: ('J021', 10.20, .50, 'pad-on-wet-dark-marble'),
    3: ('J200', 12.35, .50, 'buffer-and-slurry'),
    4: ('J233', 7.00, .50, 'lamps-in-black-granite'),
    5: ('J174', 0.20, .55, 'gold-veined-marble'),
    6: ('J305', 1.90, .35, 'mirror-floor'),
}
BLANK = {1: (112, 74, 182, 124)}                      # piece: x0, y0, x1, y1 of a wall print in the home whose wording is taken off


def read(p, at, x):
    """real pictures and their true times, starting at `at`"""
    r = subprocess.run(['ffmpeg', '-v', 'info', '-threads', '2', '-ss', str(at), '-t', str(N / FPS * SPEED + .25), '-i', str(p), '-an',
                        '-vf', f'scale=-2:{H}:flags=lanczos,crop={W}:{H}:(iw-ow)*{x}:0,showinfo', '-fps_mode', 'passthrough',
                        '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True)
    f = np.frombuffer(r.stdout, np.uint8).reshape(-1, H, W, 3)
    t = np.array([float(v) for v in re.findall(r'pts_time:\s*(-?[\d.]+)', r.stderr.decode())][:len(f)])
    return f, t - t[0]


def blank(im, box):
    """takes the thin writing off a light wall print; the black picture frame and the worker's cap stay as they are"""
    x0, y0, x1, y1 = box
    im = im.copy()
    r = im[y0:y1, x0:x1].copy()
    c = cv2.GaussianBlur(cv2.morphologyEx(r, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))), (0, 0), 1.6)
    paper = np.clip((cv2.cvtColor(c, cv2.COLOR_BGR2GRAY).astype(np.float32) - 118) / 22, 0, 1)
    paper = cv2.GaussianBlur(cv2.erode(paper, np.ones((3, 3))), (0, 0), 1.0)
    dark = cv2.morphologyEx((cv2.cvtColor(r, cv2.COLOR_BGR2GRAY) < 74).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3)))
    paper *= 1 - cv2.GaussianBlur(cv2.dilate(dark, np.ones((3, 3))).astype(np.float32), (0, 0), .6)
    m = np.zeros(r.shape[:2], np.float32)
    m[3:-3, 3:-3] = 1
    m = (cv2.GaussianBlur(m, (0, 0), 1.5) * paper)[..., None]
    im[y0:y1, x0:x1] = (c * m + r * (1 - m)).astype(np.uint8)
    return im


def between(a, b, k, flow):
    """the picture at share k of the way from a to b"""
    ab, ba = flow
    gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)
    at = lambda im, fl: cv2.remap(im, gx + fl[..., 0], gy + fl[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    fa, fb = -(1 - k) * k * ab + k * k * ba, (1 - k) ** 2 * ab - k * (1 - k) * ba
    bad = lambda f, g: np.linalg.norm(f + cv2.remap(g, gx + f[..., 0], gy + f[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), axis=2)
    wa = (1 - k) * np.exp(-at(bad(ab, ba), fa) / 2) + 1e-3      # trust a side less where the two directions disagree
    wb = k * np.exp(-at(bad(ba, ab), fb) / 2) + 1e-3
    s = (wa / (wa + wb))[..., None]
    return np.clip(at(a, fa).astype(np.float32) * s + at(b, fb).astype(np.float32) * (1 - s), 0, 255).astype(np.uint8)


src = pathlib.Path(sys.argv[1])
for n in [int(x) for x in sys.argv[2:]] or PIECES:
    clip, at, x, name = PIECES[n]
    f, t = read(next(src.glob(clip + '.*')), at, x)
    if n in BLANK: f = [blank(i, BLANK[n]) for i in f]
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    g = [cv2.cvtColor(i, cv2.COLOR_BGR2GRAY) for i in f]
    flows, o = {}, OUT / f'real-{n}-{name}-{clip}.mp4'
    e = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264',
                          '-crf', '12', '-preset', 'fast', '-threads', '2', '-pix_fmt', 'yuv420p', str(o)], stdin=subprocess.PIPE)
    for q in range(N):
        now = q / FPS * SPEED
        i = min(int(np.searchsorted(t, now + 1e-6, 'right')) - 1, len(f) - 2)
        k = float(np.clip((now - t[i]) / (t[i + 1] - t[i]), 0, 1))
        if k < .04 or k > .96:
            p = f[i + (k > .5)]
        else:
            if i not in flows: flows[i] = (dis.calc(g[i], g[i + 1], None), dis.calc(g[i + 1], g[i], None))
            p = between(f[i], f[i + 1], k, flows[i])
        e.stdin.write(p.tobytes())
    e.stdin.close(); e.wait()
    print(o.name, f'{clip} {at:.2f}-{at + N / FPS * SPEED:.2f} s, {len(f)} real pictures read')
