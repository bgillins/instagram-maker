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
mask = np.zeros_like(alpha)
for x0, y0, x1, y1 in [(60, 400, 500, 660), (60, 830, 860, 1420), (120, 1540, 740, 1640), (0, 1860, 1131, 2000)]:
    mask[int(y0 * k):int(y1 * k), int(x0 * k):int(x1 * k)] = 1
ink = Image.fromarray(np.dstack([a, alpha * mask * 255]).astype(np.uint8), "RGBA")
ink.resize((1131, 2000), Image.LANCZOS).save("media/intro-ink.png")
Image.fromarray(b.astype(np.uint8)).resize((1131, 2000), Image.LANCZOS).save("media/intro-blank.jpg", quality=92)
