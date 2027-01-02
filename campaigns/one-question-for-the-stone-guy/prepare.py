#!/usr/bin/env python3
"""One pass over the chosen Muse take, before tools/reel.py:
   1. 130 px more plain wall above her head (the same wall carried on upwards), so the text has room and never touches her hair
   2. the black temple arm and rim of his glasses, drawn in while he turns his head (source 1.4 to 3.4 s); the take left them out
   3. the mug next to him had two handles: the left one is covered with clean marble
   4. a small black gap under the fold of his shoulder seam is filled with shirt colour
Run:  python3 campaigns/one-question-for-the-stone-guy/prepare.py     needs ffmpeg, numpy, scipy, opencv-python
"""
import pathlib, subprocess, sys
import cv2, numpy as np
from scipy.interpolate import PchipInterpolator as Curve

C = pathlib.Path(__file__).resolve().parent / 'assets/clips'
SRC, OUT = C / 'muse-r1-take1.mp4', C / 'take1-wall-glasses.mp4'
ADD = 130                                   # rows of wall added on top; the same number goes at the bottom
# frame: ear x y, hinge x y, width of the rim seen past his face (source pixels)
K = np.array([
    [33, 242.5, 648.0, 247.0, 647.2, 0.0], [36, 242.5, 648.0, 247.2, 647.0, 0.0], [39, 242.0, 647.5, 248.3, 645.6, 0.5],
    [42, 237.5, 647.0, 251.6, 642.3, 1.6], [45, 232.5, 644.0, 260.5, 634.5, 3.0], [48, 233.3, 642.7, 267.5, 635.5, 3.8],
    [51, 236.6, 643.0, 273.5, 641.0, 4.3], [54, 238.5, 647.5, 279.5, 647.0, 4.6], [57, 238.3, 647.5, 280.0, 647.5, 4.6],
    [60, 236.6, 645.8, 277.3, 645.5, 4.5], [63, 232.7, 643.3, 273.8, 642.5, 4.3], [66, 230.5, 642.7, 266.5, 637.0, 3.6],
    [69, 236.6, 644.7, 255.4, 639.5, 1.8], [72, 242.5, 645.5, 250.8, 643.0, 0.6], [75, 242.5, 645.5, 247.8, 644.3, 0.0],
    [78, 240.3, 645.8, 245.0, 645.0, 0.0], [81, 238.0, 645.8, 243.6, 645.4, 0.0], [84, 240.8, 648.0, 245.2, 647.4, 0.0]])
at = Curve(K[:, 0], K[:, 1:])
X0, Y0, PW, PH, Z = 150, 560, 190, 180, 8


def quad(a, b, w1, w2):
    """a bar from a to b, w1 wide at a and w2 wide at b"""
    a, b = np.array(a, float), np.array(b, float)
    d = b - a; n = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-6)
    return np.array([a + n * w1 / 2, b + n * w2 / 2, b - n * w2 / 2, a - n * w1 / 2])


def mask(*shapes, dots=(), blur=.55):
    m = np.zeros((PH * Z, PW * Z), np.uint8)
    for s in shapes:
        cv2.fillPoly(m, [np.round((s - [X0, Y0]) * Z).astype(np.int32)], 255, cv2.LINE_AA)
    for x, y, r in dots:
        cv2.circle(m, (round((x - X0) * Z), round((y - Y0) * Z)), max(1, round(r * Z)), 255, -1, cv2.LINE_AA)
    m = cv2.resize(m, (PW, PH), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    return cv2.GaussianBlur(m, (0, 0), blur)[..., None]


def glasses(f, n):
    if not 34 <= n <= 80: return f
    ex, ey, hx, hy, w = at(n)
    op = min(1, (n - 33) / 6, (81 - n) / 7)
    arm = quad((ex - .8, ey), (hx + .6, hy), 3.6, 5.0)
    dots = [(hx + .6, hy, 2.45)]
    if w > .4:                              # the outer edge of the square frame, seen from behind, bending in to the cheek
        L = min(1, w / 4.4); q = np.linspace(0, 1, 40)
        px = np.interp(q, [0, .12, .5, .8, 1], [1.2, 2.3, 1.5, -.7, -3.6]) * L + hx
        py = hy - 1.2 + q * 31 * L
        dots += [(x, y, r) for x, y, r in zip(px, py, np.interp(q, [0, .15, .8, 1], [2.4, w * .5, w * .44, w * .3]))]
    p = f[Y0:Y0 + PH, X0:X0 + PW].astype(np.float32)
    sh = mask(arm + [0, 2.6], blur=1.5) * .34 * op
    p = p * (1 - sh) + np.array([30, 34, 62], np.float32) * sh
    b = mask(arm, dots=dots) * .95 * op
    p = p * (1 - b) + np.array([22, 21, 26], np.float32) * b
    hi = mask(quad((ex, ey - 1.3), (hx, hy - 1.5), .9, 1.1), blur=.5) * .42 * op
    p = p * (1 - hi) + np.array([92, 92, 104], np.float32) * hi
    g = f.copy(); g[Y0:Y0 + PH, X0:X0 + PW] = np.clip(p + .5, 0, 255).astype(np.uint8)
    return g


def wall(f):
    a = f.astype(np.float32)
    base = cv2.GaussianBlur(a[30:46].mean(0)[None], (0, 0), 24, borderType=cv2.BORDER_REPLICATE)   # colour of the wall just under the top edge
    plain = a[46:46 + ADD + 46]
    grain = (plain - cv2.GaussianBlur(plain, (0, 0), 7))[::-1]                                     # its own fine texture, mirrored
    out = np.zeros_like(a)
    out[ADD:] = a[:-ADD]
    top = base + grain
    k = np.clip((np.arange(ADD + 46) - (ADD + 26)) / 20, 0, 1); k = (k * k * (3 - 2 * k))[:, None, None]
    out[:ADD + 46] = top * (1 - k) + out[:ADD + 46] * k
    return np.clip(out + .5, 0, 255).astype(np.uint8)


OX, OY, MW, MH = 276, 838, 120, 108         # the corner with the mug and his shoulder
ramp = lambda v, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))


def marble():
    """clean stone for the place of the left handle: the stone just above it, mirrored downwards"""
    c, A = cv2.VideoCapture(str(SRC)), []
    for i in range(100):
        ok, f = c.read()
        if i >= 60: A.append(f[OY:OY + MH, OX:OX + MW])
    med = np.median(np.stack(A), axis=0).astype(np.float32)
    plate, k, y0 = med.copy(), np.zeros((MH, MW), np.float32), 878 - OY
    for y in range(y0, y0 + 37): plate[y, 338 - OX:366 - OX] = med[2 * y0 - 1 - y, 338 - OX:366 - OX]
    k[y0:914 - OY, 341 - OX:364 - OX] = 1; k = cv2.GaussianBlur(k, (0, 0), .8); k[:, 364 - OX:] = 0; k[y0 + 1:913 - OY, 362 - OX:364 - OX] = 1
    return plate, k


def corner(f, n):
    if n > 206: return f
    o = f[OY:OY + MH, OX:OX + MW]; a = o.astype(np.float32); B, G, Rd = a[..., 0], a[..., 1], a[..., 2]
    w = cv2.GaussianBlur((1 - ramp(Rd - B, 40, 62)) * ramp(G, 128, 146), (0, 0), .5)              # stone and china only, never his shirt or arm
    w = (w * KEY)[..., None]
    g = np.clip(a * (1 - w) + PLATE * w + .5, 0, 255).astype(np.uint8)
    if 28 <= n <= 66 or 84 <= n <= 100 or 150 <= n <= 204:
        raw = (Rd < 146).astype(np.uint8); raw[:, 353 - OX:] = 0; raw[900 - OY:] = 0; raw[:, :284 - OX] = 0; raw[:853 - OY] = 0
        core = cv2.morphologyEx(((Rd < 138) & (raw > 0)).astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
        nl, lab, st, _ = cv2.connectedComponentsWithStats(raw, connectivity=8); d = np.zeros_like(raw)
        for i in range(1, nl):
            if core[lab == i].any() and st[i, 4] < 260 and st[i, 3] < 15: d[lab == i] = 1
        if core.sum() > 5 and d.any():
            g = cv2.inpaint(g, cv2.dilate(d, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))) * 255, 4, cv2.INPAINT_TELEA)
    f = f.copy(); f[OY:OY + MH, OX:OX + MW] = g
    return f


PLATE, KEY = marble()
cap = cv2.VideoCapture(str(SRC)); w, h = int(cap.get(3)), int(cap.get(4)); cv2.setNumThreads(1)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', '24', '-i', '-', '-an', '-vf', 'scale=out_color_matrix=bt709:out_range=tv',
                        '-c:v', 'libx264', '-threads', '2', '-crf', '9', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', str(OUT)], stdin=subprocess.PIPE)
n = 0
while True:
    ok, f = cap.read()
    if not ok: break
    enc.stdin.write(wall(glasses(corner(f, n), n)).tobytes()); n += 1
enc.stdin.close(); enc.wait()
print(OUT, n, 'frames', w, h)
