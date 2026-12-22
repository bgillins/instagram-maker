"""Turn the photo plates in assets/plates into raw buffers the C++ engine can load (build/raw/*.raw)."""
import numpy as np, pathlib, struct
from PIL import Image, ImageFilter
R = pathlib.Path(__file__).resolve().parent.parent; P = R/"assets/plates"; O = R/"build/raw"; O.mkdir(parents=True, exist_ok=True)
lin = lambda a: np.where(a <= .04045, a/12.92, ((a+.055)/1.055)**2.4)
enc = lambda a: np.where(a <= .0031308, a*12.92, 1.055*np.clip(a, 1e-9, None)**(1/2.4)-.055)
def save(n, a):
    a = np.asarray(a); a = a[..., None] if a.ndim == 2 else a
    (O/f"{n}.raw").write_bytes(struct.pack("<3i", a.shape[1], a.shape[0], a.shape[2]) + a.astype(np.uint8).tobytes())
def rank(d, valid=None):
    """equalise so that growth covers area at a steady rate"""
    v = np.sort((d if valid is None else d[valid]).ravel()); return np.searchsorted(v, d)/len(v)
for f in sorted(P.glob("*.jpg")):
    n = f.stem; im = Image.open(f)
    if n.endswith("_z"):
        im = im.convert("L").resize((270, 480), Image.LANCZOS).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(5)); a = np.asarray(im, float); lo, hi = np.percentile(a, [1, 99]); save(n, np.clip((a-lo)/(hi-lo), 0, 1)*255); continue
    save(n, im.convert("RGB"))
    if n.startswith("mold"):      # mold on white paint -> multiplier that can be laid on any wall
        a = lin(np.asarray(im.convert("RGB"), float)/255); s = np.asarray(im.convert("RGB").resize((16, 16), Image.BOX), float)/255; s = lin(s)
        edge = np.concatenate([s[0], s[-1], s[:, 0], s[:, -1]]).mean(0); r = np.clip(a/(edge*.93), 0, 1); h, w = r.shape[:2]
        y, x = np.mgrid[0:h, 0:w]; e = np.minimum.reduce([x, y, w-1-x, h-1-y])/w; k = np.clip(e/.07, 0, 1)[..., None]; r = 1-(1-r)*k; save(n+"_m", enc(r)*255)
        g = Image.fromarray(((1-r.mean(-1))*255).astype(np.uint8)).resize((512, 512), Image.BOX).filter(ImageFilter.GaussianBlur(5)); g = np.asarray(g, float); save(n+"_g", rank(g, g > 14)*255)
    if n == "macro":
        g = Image.fromarray((255*(1-lin(np.asarray(im.convert("L"), float)/255)**.5)).astype(np.uint8)).resize((768, 768), Image.BOX).filter(ImageFilter.GaussianBlur(7)); save("macro_g", rank(np.asarray(g, float))*255)
a = np.asarray(Image.open(P/"roller.png").resize((1024, 1024), Image.LANCZOS)); save("roller", a)
print(len(list(O.glob('*.raw'))), "buffers")
