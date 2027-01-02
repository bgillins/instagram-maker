#!/usr/bin/env python3
"""Cuts and repairs the chosen Muse take for "37-remedies". The camera is locked off, so the island is fixed once and laid over every frame.
   python edit.py            (needs numpy, opencv-python and ffmpeg)
in   assets/clips/floor-take-1.mp4      720x1280, 24 fps, 8 s
out  assets/clips/floor-edit.mp4        720x1280, 30 fps, 7.2 s
1. the box, the tube and the jar lose the invented print Muse put on them
2. the one water ring in the stone gets the dull, whitish line an etched ring really has (Muse drew only a hairline)
3. the wall behind the title goes a little darker, so the cream letters read as well as in the original
4. new timing, on the beats of the original sound: flat, up when the music stops (2.55 s), typing, flat again on the thud (5.42 s), still.
   Muse left out one frame in every five, a small jolt when she moves fast: the missing ones are drawn in between, which also makes it an even 30 fps
"""
import pathlib, subprocess, sys
import cv2, numpy as np
C = pathlib.Path(__file__).resolve().parent / 'assets/clips'
SRC, OUT = C / 'floor-take-1.mp4', C / 'floor-edit.mp4'
W, H = 720, 1280
cv2.setNumThreads(1)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '2', '-i', SRC, '-an', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)

# ---------- 1. blank packages. Everything below is in pixels of the island's corner of the picture
X0, Y0, w, h = 0, 640, 200, 300
med = np.median(F[::4, Y0:Y0 + h, X0:X0 + w], 0).astype(np.float32)
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
clean = med.copy()
grain = lambda s, seed: (lambda a: a / a.std())(cv2.GaussianBlur(np.random.default_rng(seed).normal(0, 1, (h, w)).astype(np.float32), (0, 0), s))
fine, cloud = grain(.8, 7), grain(8, 9)


def poly(pts, soft=.8):
    m = np.zeros((h, w), np.uint8)
    cv2.fillPoly(m, [np.round(np.float32(pts) * 16).astype(np.int32)], 255, lineType=cv2.LINE_AA, shift=4)
    return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), soft)


def plain(pts, order=2, dark=True, soft=.8):
    """fills a face with its own colour: a smooth surface laid through the pixels without print on them"""
    m = poly(pts, soft); inside = m > .6
    x, y = (xx - xx[inside].mean()) / 30, (yy - yy[inside].mean()) / 30
    A = np.stack([x ** i * y ** j for i in range(order + 1) for j in range(order + 1 - i)], -1)
    lum = clean.mean(2); k = np.ones(inside.sum(), bool)
    for _ in range(6):
        c = np.linalg.lstsq(A[inside][k], lum[inside][k], rcond=None)[0]
        r = lum[inside] - A[inside] @ c
        k = (r > -1.5) if dark else (np.abs(r) < 3)
    fit = np.stack([A @ np.linalg.lstsq(A[inside][k], clean[inside][k][:, c], rcond=None)[0] for c in range(3)], -1)
    clean[:] = clean * (1 - m[..., None]) + (fit + .7 * fine[..., None]) * m[..., None]


plain([(7.5, 83), (44, 96.5), (52.5, 124.5), (17, 109)], 1)                       # the box, side in the shade
plain([(49.5, 97.5), (96, 65), (99, 90.5), (57, 122.5)], 1)                       # the box, side in the light
plain([(163, 46), (172.5, 43), (173.5, 67), (165.5, 70)], 1)                      # the jar, white sticker
TUBE = [(101.5, 121), (103, 114), (106, 111.5), (152, 125.5), (165, 131), (160, 146), (150, 139), (140, 136), (131, 131), (120, 129.5), (104, 128)]
JAR = [(117.5, 48), (123, 49), (129, 72), (124, 71)]
m = ((poly(TUBE, .3) > .5) | (poly(JAR, .3) > .5)).astype(np.uint8) * 255
fill = cv2.inpaint(np.clip(clean, 0, 255).astype(np.uint8), m, 5, cv2.INPAINT_TELEA).astype(np.float32)
fill = cv2.GaussianBlur(fill, (0, 0), 1.6) + .7 * fine[..., None]
k = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), .8)[..., None]
clean = clean * (1 - k) + fill * k

# ---------- 2. the ring: an ellipse laid on the hairline Muse drew
cx, cy, rx, ry, tilt = 97.5, 216.0, 49.5, 34.0, np.deg2rad(-11)
q = np.random.default_rng(5)
u, v = (xx - cx) * np.cos(tilt) + (yy - cy) * np.sin(tilt), -(xx - cx) * np.sin(tilt) + (yy - cy) * np.cos(tilt)
th, r = np.arctan2(v / ry, u / rx), np.sqrt((u / rx) ** 2 + (v / ry) ** 2) + 1e-6
wob = lambda lo, hi, amp: sum(q.uniform(.4, 1) / (i ** .6) * np.sin(i * th + q.uniform(0, 6.28)) for i in range(lo, hi)) * amp
px = (r - 1 - wob(2, 6, .008)) * np.sqrt((rx * np.cos(th)) ** 2 + (ry * np.sin(th)) ** 2) + .12 * fine     # distance from the line in pixels
wd = 7.0 * (.84 + .20 * np.sin(th)) * np.clip(1 + wob(1, 7, .22), .55, 1.6)                                # the near side thicker, uneven
dens = np.clip(.88 + wob(1, 5, .16) + wob(5, 13, .08), .35, 1)                                             # parts of it fade
edge = np.where(px > 0, np.exp(-(np.abs(px) / (.42 * wd)) ** 2.6), np.exp(-(np.abs(px) / (.85 * wd)) ** 1.8))   # crisp outside, soft inside
line = edge * dens * np.clip(.94 + .05 * fine + .06 * cloud, .6, 1.1)
second = .30 * np.exp(-((px + 12) / 3) ** 2) * np.clip(.45 + wob(1, 4, .6), 0, 1)
haze = .13 * (px < 0) * np.clip(1 + .5 * cloud, 0, 1.8)                                                    # the dull skin inside the ring
alpha = np.clip(cv2.GaussianBlur(np.maximum(line, np.maximum(second, haze)).astype(np.float32), (0, 0), .7), 0, 1)[..., None] * .72
clean = clean * (1 - alpha) + np.array([222, 223, 222], np.float32) * alpha
delta = clean - med
delta[np.abs(delta).max(2) < .5] = 0

# ---------- 3. darker towards the top, full strength behind the title, gone where she lies
t = np.clip((np.arange(H) - 400) / (640 - 400), 0, 1); t = t * t * (3 - 2 * t)
shade = (.80 + .20 * t)[:, None, None].astype(np.float32)


def frame(i):
    im = F[i].astype(np.float32)
    im[Y0:Y0 + h, X0:X0 + w] += delta
    return im * shade


# ---------- 4. the order of the frames. 41.5 is the one Muse left out between 41 and 42
def still(n, a, b, end):
    """n frames of somebody lying still, forward and back between a and b; `end` is where it has to arrive"""
    L = b - a; o = []
    for k in range(n):
        j = k % (2 * L); j = j if j <= L else 2 * L - j
        o.append(b - j if end == b else a + j)
    return o[::-1] if end == b else o


up = [14, 17, 19, 21, 23, 25, 37, 39, 41, 41.5, 42, 43, 44, 45, 45.5, 46, 47, 48, 49, 49.5, 50, 51, 52, 53, 53.5, 54, 55, 56, 57, 57.5, 58, 59, 61]
typing = [*range(62, 94), *range(100, 119), *range(123, 146)]                     # 10 frames shorter, at two places where her hands match
down = [146, 148, 150, 150.5, 151, 152, 153, 154, 154.5, 155, 156, 157, 158, 158.5, 159, 160, 161, 162]
order = still(77 - len(up), 3, 13, 13) + up + typing + down
order += still(216 - len(order), 163, 191, 163)
assert len(order) == 216, len(order)
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)


def between(i):
    a, b = F[i], F[i + 1]
    ga, gb = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
    f, g = dis.calc(ga, gb, None), dis.calc(gb, ga, None)
    A = cv2.remap(a, gx - .5 * f[..., 0], gy - .5 * f[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    B = cv2.remap(b, gx - .5 * g[..., 0], gy - .5 * g[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    a, b = a.astype(np.float32), b.astype(np.float32)
    moves = (cv2.GaussianBlur(np.abs(a - b).max(2), (0, 0), 2) > 7).astype(np.uint8)
    k = cv2.GaussianBlur(cv2.dilate(moves, np.ones((15, 15), np.uint8)).astype(np.float32), (0, 0), 4)[..., None]
    im = (A + B) / 2 * k + (a + b) / 2 * (1 - k)                                  # the room itself stays as it is
    im[Y0:Y0 + h, X0:X0 + w] += delta
    return im * shade


if __name__ == '__main__':
    if len(sys.argv) > 1:                                                         # python edit.py look.png : one repaired frame, nothing else
        cv2.imwrite(sys.argv[1], np.clip(frame(5) + .5, 0, 255).astype(np.uint8)); sys.exit()
    out = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-an', '-threads', '2', '-c:v', 'libx264', '-crf', '11', '-preset', 'fast',
                            '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv', OUT], stdin=subprocess.PIPE)
    for i in order:
        im = frame(i) if i == int(i) else between(int(i))
        out.stdin.write(np.clip(im + .5, 0, 255).astype(np.uint8).tobytes())
    out.stdin.close(); out.wait()
    print(OUT, len(order), 'frames')
