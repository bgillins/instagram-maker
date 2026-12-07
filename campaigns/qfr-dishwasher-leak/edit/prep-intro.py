"""Build the case-file intro layers in media/: the blank dossier, and an ink layer
(typed lines, ACTIVE stamp, PRESS START bar) cut out as the difference between the
approved still and its blank version. Run from edit/: python3 prep-intro.py"""
import numpy as np
from PIL import Image

F = "../assets/frames/"
a = np.asarray(Image.open(F + "f00-case-file-a.jpg").convert("RGB")).astype(np.float32)
b = np.asarray(Image.open(F + "f00-case-file-a-blank.jpg").convert("RGB")).astype(np.float32)
alpha = np.clip((np.abs(a - b).max(axis=2) - 14) / 40, 0, 1)
k = alpha.shape[1] / 1131
# The still reads "QUALITY FIRST RESTORATION"; the company is "Restorations". Add the S by
# copying the S of RESTORATION to the end of the line (native 1520-wide pixels).
if alpha.shape[1] == 1520:
    x0, x1, y0, y1, dx, dy = 677, 706, 2130, 2176, 268, 15
    a[y0 + dy:y1 + dy, x0 + dx:x1 + dx] = a[y0:y1, x0:x1]
    alpha[y0 + dy:y1 + dy, x0 + dx:x1 + dx] = alpha[y0:y1, x0:x1]
mask = np.zeros_like(alpha)
for x0, y0, x1, y1 in [(60, 400, 500, 660), (60, 830, 860, 1420), (120, 1540, 740, 1640), (0, 1860, 1131, 2000)]:
    mask[int(y0 * k):int(y1 * k), int(x0 * k):int(x1 * k)] = 1
ink = Image.fromarray(np.dstack([a, alpha * mask * 255]).astype(np.uint8), "RGBA")
ink.resize((1131, 2000), Image.LANCZOS).save("media/intro-ink.png")
Image.fromarray(b.astype(np.uint8)).resize((1131, 2000), Image.LANCZOS).save("media/intro-blank.jpg", quality=92)
