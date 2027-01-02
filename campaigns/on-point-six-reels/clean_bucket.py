#!/usr/bin/env python3
"""Paint the white bucket-handle grip out of the first shot of stress-a.mp4: at reel size it read as a cigarette.
Run from the campaign folder: python3 clean_bucket.py  ->  assets/clips/stress-a-clean.mp4"""
import subprocess, cv2, numpy as np
A, B = 'assets/clips/stress-a.mp4', 'assets/clips/stress-a-clean.mp4'
c = cv2.VideoCapture(A); W, H, F = 720, 1280, 24
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(F), '-i', '-', '-i', A,
    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', '-c:a', 'copy', B], stdin=subprocess.PIPE)
frames = []
while (r := c.read())[0]:
    frames.append(r[1])
g = [cv2.cvtColor(i, cv2.COLOR_BGR2GRAY) for i in frames[:60]]
pos = {12: (318, 1081)}   # the grip's top left corner in frame 12
def step(i, j):   # follow the grip one frame on, refreshing the template
    x, y = pos[i]; t = g[i][y:y+28, x:x+46]; x0, y0 = max(0, x-12), max(0, y-12)
    w = g[j][y0:min(H, y+40+12), x0:x+46+12]
    if min(w.shape[0]-28, w.shape[1]-46) < 0 or y > H-30: return False
    _, _, _, (a, b) = cv2.minMaxLoc(cv2.matchTemplate(w, t, cv2.TM_CCOEFF_NORMED)); pos[j] = (x0+a, y0+b); return True
for i in range(12, 0, -1): step(i, i-1)
for i in range(12, 59):
    if not step(i, i+1): break
last = max(pos); print('tracked', min(pos), last, pos[0], pos[12], pos[last])
for i, f in enumerate(frames):
    if i in pos:
        x, y = pos[i]; x0, y0, x1, y1 = x-4, y-3, x+46, min(H, y+32)
        r = f[y0:y1, x0:x1]; hsv = cv2.cvtColor(r, cv2.COLOR_BGR2HSV)
        m = ((hsv[..., 2] > 105) & (hsv[..., 1] < 62)).astype(np.uint8) * 255
        M = np.zeros((H, W), np.uint8); M[y0:y1, x0:x1] = cv2.dilate(m, np.ones((7, 7), np.uint8))
        f = cv2.inpaint(f, M, 5, cv2.INPAINT_TELEA)
    p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
