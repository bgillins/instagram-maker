#!/usr/bin/env python3
"""Repairs the chosen Muse take for "horror-no-coaster". The camera is locked off, so the marble is fixed once and laid over every frame.
   python retouch.py            (needs numpy, opencv-python and ffmpeg)
in   assets/clips/horror-r1-take1.mp4      720x1280, 24 fps
out  assets/clips/horror-r1-take1-fixed.mp4
1. takes the thick, painted-looking rings out of the stone, also the ones round the feet of the glasses (they read as coasters)
2. etches rings into the open stone in front of the glasses, the size a glass leaves: the same marble, a little lighter and duller, two of them open
3. gives the spoon one round bowl from start to finish (between 1.9 and 4.1 s it had turned into a fork)
"""
import pathlib, subprocess
import cv2, numpy as np
C = pathlib.Path(__file__).resolve().parent / 'assets/clips'
SRC, OUT = C / 'horror-r1-take1.mp4', C / 'horror-r1-take1-fixed.mp4'
W, H, X0, Y0, w, h = 720, 1280, 320, 720, 400, 460          # the island's part of the picture
cv2.setNumThreads(1)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '2', '-i', SRC, '-an', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
n = len(F)

# ---------- 1. the stone without rings
med = np.median(F[::4, Y0:Y0 + h, X0:X0 + w], 0).astype(np.uint8)
g = cv2.cvtColor(med, cv2.COLOR_BGR2GRAY)
base = cv2.medianBlur(g, 41).astype(np.float32); g = g.astype(np.float32)
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
old = dict(wine=(152, 161, 49, 21), juice=(196, 96, 38, 14), back=(294, 118, 45, 18), front=(325, 223, 55, 27), a=(148, 249, 56, 30), b=(252, 321, 64, 39))
m = np.zeros((h, w), np.uint8)
for cx, cy, rx, ry in old.values():
    r = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    m[(r > .62) & (r < 1.16) & (g - base > 7)] = 255
m = cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
keep = np.zeros_like(m)                                      # the glasses themselves stay untouched
for x1, y1, x2, y2 in ((299, 85, 364, 232), (273, 15, 327, 121), (180, 0, 222, 99), (151, 90, 158, 160)):
    cv2.rectangle(keep, (x1, y1), (x2, y2), 255, -1)
cv2.ellipse(keep, (154, 158), (28, 11), 0, 0, 360, 255, -1)
m[keep > 0] = 0
cx, cy, rx, ry = old['back']                                 # the piece of ring seen through the front tumbler
r = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
m[(r > .74) & (r < 1.2) & (xx > 307) & (xx < 346) & (yy > 98) & (yy < 142)] = 255
clean = cv2.inpaint(med, m, 7, cv2.INPAINT_TELEA).astype(np.float32)

# ---------- 2. etch rings: the same marble, a little lighter and duller. No white paint, no glow, no perfect ellipse
LIFT = .14                                                   # how much lighter than the stone at the strongest point (14 %: about 26 of 255)
LO, HI, SOFT = 1., 3.2, 1.0                                  # the line goes from 1 to 3 px wide (in the 720 px clip) and is soft on the outside
# centre x y, radius x y, strength, seed, missing arc in degrees (0 = right, 90 = near side), dull skin inside the ring
new = [(130, 214, 36.5, 17, .95, 3, None, .27), (237, 197, 34, 15.5, .92, 8, (196, 288), 0), (212, 254, 40, 22, 1., 5, None, 0), (231, 264, 39, 22.5, .74, 12, None, 0),
       (95, 292, 42, 24.5, .97, 21, (-52, 32), 0), (187, 323, 44, 27, 1., 33, None, .324)]
noise = lambda s, seed: (lambda a: a / a.std())(cv2.GaussianBlur(np.random.default_rng(seed).normal(0, 1, (h, w)).astype(np.float32), (0, 0), s))
fine, patch, cloud = noise(.8, 7), noise(2.6, 11), noise(7, 9)
lines, skin_ = np.zeros((h, w), np.float32), np.zeros((h, w), np.float32)
for cx, cy, rx, ry, k, seed, gap, dull in new:
    q = np.random.default_rng(seed)
    wave = lambda lo, hi: sum(q.uniform(.5, 1) * np.sin(i * th + q.uniform(0, 6.28)) for i in range(lo, hi)) / 3
    dx, dy = (xx - cx) / rx, (yy - cy) / ry
    th, r = np.arctan2(dy, dx), np.sqrt(dx ** 2 + dy ** 2) + 1e-6
    d = (r - 1 - .030 * wave(2, 5) - .012 * wave(5, 9)) * np.sqrt((rx * np.cos(th)) ** 2 + (ry * np.sin(th)) ** 2) + .22 * patch   # pixels from the line, outside positive
    u = np.clip(.45 + .80 * wave(1, 6) + .18 * np.sin(th), 0, 1)                                                                 # thin to thick, the near side a bit thicker
    wd = LO + (HI - LO) * u
    dens = np.clip(.66 + .36 * u + .45 * wave(3, 10), .30, 1) * np.clip(1 + .28 * patch + .16 * fine, .3, 1.25)                   # strong in places, nearly gone in others
    inside, outside = np.clip((d + wd / 2) / .9 + .5, 0, 1), np.exp(-(np.clip(d - .25 * wd, 0, None) / (.38 * wd + SOFT)) ** 1.5)   # hard inside, soft outside
    line = k * inside * outside * np.clip(dens, 0, 1)
    if gap:                                                                                                                     # an open ring: it breaks up, then it is gone
        mid, half = (gap[0] + gap[1]) / 2, (gap[1] - gap[0]) / 2
        t = np.abs((np.degrees(th) - mid + 180) % 360 - 180) - half
        line *= np.clip(t / 46 + .16 * patch * (t < 46), 0, 1) * (t > 0)
    lines = np.maximum(lines, line) + .12 * np.minimum(lines, line)
    skin_ = np.maximum(skin_, dull * np.clip(.5 - d / 1.5, 0, 1) * np.clip(1 + .5 * cloud, 0, 1.8))
a = np.clip(cv2.GaussianBlur(lines, (0, 0), .45) + skin_, 0, 1)[..., None]
a[keep > 0] = 0
etched = clean * (1 + LIFT * a) - .12 * a * (clean - cv2.GaussianBlur(clean, (0, 0), 6))                                         # the veins run on through the line
delta = etched - med.astype(np.float32)
delta[np.abs(delta).max(2) < .6] = 0

# ---------- 3. the spoon. Measured right edge and top of the bowl, frames 45 to 98
RIGHT = [507.9, 507.6, 507.7, 508.1, 508.8, 509.6, 510.5, 511.6, 512.8, 514.1, 515.2, 516.2, 517.2, 518.1, 518.9, 519.4, 519.7, 519.8, 519.9, 520.0, 520.1, 520.2, 520.2, 520.2, 520.1, 520.0, 519.9, 519.8, 519.8, 519.8, 519.8, 519.6, 519.6, 519.5, 519.5, 519.5, 519.5, 519.4, 519.4, 519.4, 519.5, 519.5, 519.5, 519.5, 519.5, 519.5, 519.5, 519.5, 519.5, 519.8, 520.6, 521.7, 522.9, 523.8]
TOP = [494.3, 497.9, 501.8, 506.1, 510.7, 515.7, 521.4, 527.3, 533.2, 538.9, 544.2, 549.1, 553.2, 556.4, 558.7, 560.1, 561.0, 561.6, 561.9, 562.0, 561.8, 561.4, 560.6, 559.9, 559.4, 559.2, 559.0, 559.0, 558.9, 558.9, 558.9, 558.9, 558.9, 558.9, 559.0, 559.0, 558.8, 558.4, 557.6, 556.6, 555.2, 553.5, 551.4, 548.8, 545.5, 541.7, 537.4, 532.6, 527.2, 522.0, 516.5, 511.0, 505.5, 500.4]
A, B = 45, 98                                                # the last and first frames in which Muse drew the bowl round
fy, fx = np.mgrid[0:H, 0:W].astype(np.float32)
at_ = lambda f: (RIGHT[f - A], TOP[f - A])


def spoon(f):
    r, t = at_(f)
    x1, y1 = int(r) - 60, int(t) - 40
    win = (slice(y1, y1 + 100), slice(x1, x1 + 100))
    im, X, Y = F[f][win].astype(np.float32), fx[win], fy[win]
    cx, cy, ax, ay = r - 10.6, t + 12.6, 11.0, 12.8
    e = np.sqrt(((X - cx) / ax) ** 2 + ((Y - cy) / ay) ** 2)
    square = (X > r - 23.5) & (X < r + 2) & (Y > t - .4) & (Y < t + 15.5)
    skin = cv2.GaussianBlur(cv2.inpaint(F[f][win], square.astype(np.uint8) * 255, 4, cv2.INPAINT_TELEA).astype(np.float32), (0, 0), .7)

    def bowl(s):                                             # the round bowl of frame s moved to where the spoon is now
        dx, dy = r - at_(s)[0], t - at_(s)[1]
        return cv2.warpAffine(F[s].astype(np.float32), np.float32([[1, 0, dx - x1], [0, 1, dy - y1]]), (100, 100), flags=cv2.INTER_CUBIC)
    q = (f - A) / (B - A); q = q * q * (3 - 2 * q)
    tex = bowl(A) * (1 - q) + bowl(B) * q
    mid = (e < .8) & (Y > t + 9) & (Y < t + 15)
    tex *= .35 + .65 * np.clip(im[mid].mean() / tex[mid].mean(), .5, 1.2)      # darker while she bends over the stone
    k = min(1, (f - A) / 4, (B - f) / 4)
    corner = cv2.GaussianBlur((square & (Y < t + 14)).astype(np.float32), (0, 0), .6) * (e > .94) * k
    out = im * (1 - corner[..., None]) + skin * corner[..., None]
    cap = (np.clip((1.04 - e) / .12, 0, 1) * np.clip((t + 20.5 - Y) / 7, 0, 1) * k)[..., None]
    return win, np.clip(out * (1 - cap) + tex * cap + .5, 0, 255).astype(np.uint8)


out = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-an', '-threads', '2', '-c:v', 'libx264', '-crf', '11', '-preset', 'fast',
                        '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv', OUT], stdin=subprocess.PIPE)
for f in range(n):
    im = F[f].copy()
    if A < f < B:
        win, new_ = spoon(f); im[win] = new_
    roi = im[Y0:Y0 + h, X0:X0 + w].astype(np.float32) + delta
    im[Y0:Y0 + h, X0:X0 + w] = np.clip(roi + .5, 0, 255).astype(np.uint8)
    out.stdin.write(im.tobytes())
out.stdin.close(); out.wait()
print(OUT, n, 'frames')
