#!/usr/bin/env python3
"""Finish the video: grade + clock/temperature HUD + captions + end card + sound mix.
Usage: python tools/compose.py [--still t1,t2,...] [--draft]   (missing frames reuse the nearest rendered one)"""
import json, math, os, subprocess, sys, argparse, glob
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J = json.load(open(R + "/shots.json")); SPEC = json.load(open(R + "/spec.json"))["videos"][0]; BRAND = json.load(open(R + "/spec.json"))["brand"]
W, H, FPS = 1080, 1920, J["fps"]; FR = R + "/build/frames"; SEQ = J["seq"]; LEN = {k: v["frames"] for k, v in J["shots"].items()}; TOTAL = J["total"]
RED = (200, 35, 44); NAVY = (21, 35, 63); AMB = (255, 196, 61); WHITE = (255, 255, 255)
_f = {}
def font(sz, b=True):
    k = (sz, b)
    if k not in _f: _f[k] = ImageFont.truetype(f"{R}/assets/fonts/Inter_{'800ExtraBold' if b else '600SemiBold'}.ttf", sz)
    return _f[k]
def ss(a, b, x): x = min(1, max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
def lerp(a, b, f): return a + (b - a) * f

# ---- timeline
def where(f):
    for s in SEQ:
        if f < s["start"] + s["frames"]: return s, f - s["start"]
def day_of(s, i):
    u = i / max(1, s["frames"] - 1); D = J["days"]; k = s["id"]
    if k in D: return lerp(*D[k], u ** .9 if k == "grow" else u)
    return {"leak": .10 + .03 * u, "macro": lerp(2., 3., u), "outside": 20.12 + .02 * u, "burst": 21.1, "open": 23.1}.get(k)
def words():
    out = []
    for s in SEQ:
        ws = json.load(open(f"{R}/assets/vo/{s['vo']}.json"))["words"]; ws = [dict(w=w["w"], s=w["s"] + s["vo_at"], e=w["e"] + s["vo_at"]) for w in ws]; g = []
        for w in ws:
            g.append(w); n = len(" ".join(x["w"] for x in g))
            if n >= 17 or w["w"][-1] in ".?!" or (w["w"][-1] == "," and n > 9): out.append(g); g = []
        if g: out.append(g)
    return out
CAPS = words()
FIX = {"EPA": "EPA", "IICRC": "IICRC"}

# ---- frames + grade
def load(shot, i):
    p = f"{FR}/{shot}/{i:04d}.png"
    if not os.path.exists(p):
        c = sorted(glob.glob(f"{FR}/{shot}/[0-9][0-9][0-9][0-9].png"))
        if not c: return np.full((H, W, 3), .25, np.float32)
        p = min(c, key=lambda q: abs(int(os.path.basename(q)[:-4]) - i))
    im = Image.open(p).convert("RGB"); im = im if im.size == (W, H) else im.resize((W, H), Image.LANCZOS); return np.asarray(im, np.float32) / 255
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VIG = 1 - .26 * np.clip((((xx / W - .5) / .75) ** 2 + ((yy / H - .5) / .72) ** 2), 0, 1) ** 1.3
rr = np.random.default_rng(3); _n = np.asarray(Image.fromarray((rr.random((160 // 8 + 12, 90 // 8 + 12)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255; _m = np.asarray(Image.fromarray((rr.random((220, 124)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255
WIPE = np.hypot((xx - W * .5) / W, (yy - H * .52) / H * 1.25) + (_n - .5) * .13 + (_m - .5) * .05
def picture(f):
    s, i = where(f); k = s["id"]
    if k == "fix": n = LEN["fix1"]; a = load("fix1", i) if i < n else load("fix2", i - n)
    else: a = load(k, i)
    if k == "room" and i >= LEN["room"] - 22:
        q = (i - LEN["room"] + 23) / 20; b = load("roomcut", i); e = np.clip((q * 1.12 - WIPE) / .035, 0, 1)[..., None]; rim = np.exp(-((q * 1.12 - WIPE) / .030) ** 2)[..., None] * (0 < q < 1.1); a = a * (1 - e) + b * e; a = a * (1 - .45 * rim)
    if k == "end": a = a * (1 - .62 * ss(.1, .7, i / FPS))
    small = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).resize((W // 6, H // 6), Image.BILINEAR); g = np.asarray(small, np.float32) / 255; g = np.clip(g - .72, 0, 1); g = Image.fromarray((np.clip(g * 3, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BICUBIC)
    a = a + np.asarray(g, np.float32) / 255 * .10; a *= VIG[..., None]
    l = a.mean(-1, keepdims=True); a = l + (a - l) * 1.05; r = np.random.default_rng(f); n = r.normal(0, 1, (H // 2 + 1, W // 2 + 1)).astype(np.float32); n = np.repeat(np.repeat(n, 2, 0), 2, 1)[:H, :W] * .6 + r.normal(0, 1, (H, W)).astype(np.float32) * .5
    return np.clip(a + n[..., None] * .012 * (1.15 - l), 0, 1)

# ---- overlay
def shadow_text(im, xy, t, fnt, fill, anchor="mm", blur=9, op=190):
    x, y = xy; b = fnt.getbbox(t, anchor=anchor); p = 34; w, h = b[2] - b[0] + 2 * p, b[3] - b[1] + 2 * p; sh = Image.new("L", (int(w), int(h)), 0); ImageDraw.Draw(sh).text((p - b[0], p - b[1] + 3), t, font=fnt, fill=op, anchor=anchor); sh = sh.filter(ImageFilter.GaussianBlur(blur))
    lay = Image.new("RGBA", sh.size, (0, 0, 0, 0)); lay.putalpha(sh.point(lambda v: min(255, int(v * 1.5)))); im.alpha_composite(lay, (max(0, int(x + b[0] - p)), max(0, int(y + b[1] - p)))); ImageDraw.Draw(im).text((x, y), t, font=fnt, fill=fill, anchor=anchor)
def temp(d): h = (d * 24 + 8) % 24; return 72 + 5 * math.cos((h - 16) / 24 * 2 * math.pi)
def hud(im, d, a, tag):
    S = 2; w, h = 760, 172; c = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); g = ImageDraw.Draw(c); g.rounded_rectangle((0, 0, w * S - 1, h * S - 1), 44 * S, fill=(14, 17, 22, 196), outline=(255, 255, 255, 46), width=2 * S)
    hr = (d * 24 + 8) % 24; day = ss(-.12, .35, math.sin((hr - 6) / 12 * math.pi)); cx, cy, r = 86 * S, 86 * S, 60 * S
    face = tuple(int(lerp(x, y, day)) for x, y in zip((38, 54, 96), (250, 246, 236))); ink = tuple(int(lerp(x, y, day)) for x, y in zip((226, 234, 255), (28, 30, 34)))
    g.ellipse((cx - r, cy - r, cx + r, cy + r), fill=face, outline=(255, 255, 255, 230), width=3 * S)
    for k in range(12): q = k / 12 * 6.2832; q0 = .80 if k % 3 else .72; g.line((cx + r * q0 * math.sin(q), cy - r * q0 * math.cos(q), cx + r * .90 * math.sin(q), cy - r * .90 * math.cos(q)), fill=ink, width=(2 if k % 3 else 4) * S)
    q = hr / 12 * 6.2832; g.line((cx, cy, cx + r * .48 * math.sin(q), cy - r * .48 * math.cos(q)), fill=ink, width=6 * S); q = (hr % 1) * 6.2832; g.line((cx, cy, cx + r * .72 * math.sin(q), cy - r * .72 * math.cos(q)), fill=(226, 74, 52), width=4 * S); g.ellipse((cx - 6 * S, cy - 6 * S, cx + 6 * S, cy + 6 * S), fill=ink)
    big = f"HOUR {int(d * 24 + .01)}" if d < 3 else f"DAY {int(d)}"; g.text((176 * S, 84 * S), big, font=font(60 * S), fill=WHITE, anchor="ls"); g.text((178 * S, 128 * S), "since the leak began", font=font(27 * S, False), fill=(200, 208, 220), anchor="ls")
    x = 588 * S; g.line((x - 34 * S, 40 * S, x - 34 * S, 132 * S), fill=(255, 255, 255, 50), width=2 * S); y = 58 * S; q = 19 * S; ix = x + 8 * S
    if day > .5:
        g.ellipse((ix - q * .62, y - q * .62, ix + q * .62, y + q * .62), fill=AMB)
        for k in range(8): z = k / 8 * 6.2832; g.line((ix + q * .85 * math.cos(z), y + q * .85 * math.sin(z), ix + q * 1.2 * math.cos(z), y + q * 1.2 * math.sin(z)), fill=AMB, width=3 * S)
    else: g.ellipse((ix - q * .85, y - q * .85, ix + q * .85, y + q * .85), fill=(206, 220, 255)); g.ellipse((ix - q * .25, y - q * 1.05, ix + q * 1.25, y + q * .45), fill=(20, 24, 32))
    g.text((x + 38 * S, 70 * S), "Day" if day > .5 else "Night", font=font(29 * S, False), fill=(226, 232, 242), anchor="ls"); g.text((x - 12 * S, 130 * S), f"{temp(d):.0f}°F", font=font(48 * S), fill=tuple(int(lerp(p, o, (temp(d) - 67) / 10)) for p, o in zip((150, 200, 255), (255, 190, 90))), anchor="ls")
    c = c.resize((w, h), Image.LANCZOS)
    if a < 1: c.putalpha(c.getchannel("A").point(lambda v: int(v * a)))
    im.alpha_composite(c, ((W - w) // 2, 232 - int(18 * (1 - a))))
def pill(im, y, t, a=1., col=(14, 17, 22, 190), fg=(236, 240, 246), sz=27):
    f_ = font(sz, False); w = int(f_.getlength(t)) + 48; h = sz + 30; c = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), h, fill=col); c = c.resize((w, h), Image.LANCZOS); ImageDraw.Draw(c).text((w / 2, h / 2), t, font=f_, fill=fg, anchor="mm")
    if a < 1: c.putalpha(c.getchannel("A").point(lambda v: int(v * max(0, a))))
    im.alpha_composite(c, ((W - w) // 2, y))
def window_bar(im, d, a):
    S = 2; w, h = 760, 126; c = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); g = ImageDraw.Draw(c); g.rounded_rectangle((0, 0, w * S - 1, h * S - 1), 36 * S, fill=(14, 17, 22, 196)); x0, x1, y = 36 * S, (w - 36) * S, 78 * S; hrs = d * 24
    g.text((x0, 44 * S), "Time to dry it out", font=font(29 * S, False), fill=(226, 232, 242), anchor="ls"); g.rounded_rectangle((x0, y - 9 * S, x1, y + 9 * S), 9 * S, fill=(255, 255, 255, 46)); q = x0 + (x1 - x0) * min(1, hrs / 48)
    n = int((q - x0) / S); 
    for k in range(0, max(1, n)): u = k / 688; col = (lerp(74, 255, min(1, u * 2)), lerp(200, 190, min(1, u * 2)), lerp(120, 60, min(1, u * 2))) if u < .5 else (lerp(255, 236, u * 2 - 1), lerp(190, 72, u * 2 - 1), lerp(60, 50, u * 2 - 1)); g.line((x0 + k * S, y - 8 * S, x0 + k * S, y + 8 * S), fill=tuple(map(int, col)), width=S)
    for t, u in (("24 h", .5), ("48 h", 1.)): X = x0 + (x1 - x0) * u; g.line((X, y - 14 * S, X, y + 14 * S), fill=WHITE, width=3 * S); g.text((X, 118 * S), t, font=font(24 * S, False), fill=WHITE, anchor="ms" if u < 1 else "rs")
    c = c.resize((w, h), Image.LANCZOS)
    if a < 1: c.putalpha(c.getchannel("A").point(lambda v: int(v * a)))
    im.alpha_composite(c, ((W - w) // 2, 424))
def brand(im, a):
    if a <= 0: return
    c = Image.new("RGBA", (860, 356), (0, 0, 0, 0)); g = ImageDraw.Draw(c); g.rounded_rectangle((0, 0, 859, 355), 40, fill=(255, 255, 255, 250)); L = Image.open(R + "/assets/brand/qfr-logo.png"); h = 150; L = L.resize((round(L.width * h / L.height), h), Image.LANCZOS); c.alpha_composite(L, ((860 - L.width) // 2, 24))
    g.text((430, 228), BRAND["phone"], font=font(66), fill=NAVY, anchor="mm"); g.text((430, 284), BRAND["site"], font=font(32, False), fill=NAVY, anchor="mm"); g.text((430, 326), BRAND["legal"], font=font(26, False), fill=(70, 82, 104), anchor="mm")
    c.putalpha(c.getchannel("A").point(lambda v: int(v * a))); im.alpha_composite(c, (110, 1010 + int(20 * (1 - a))))
def captions(im, t):
    for k, g in enumerate(CAPS):
        end = min(g[-1]["e"] + .35, CAPS[k + 1][0]["s"] if k + 1 < len(CAPS) else 1e9)
        if g[0]["s"] - .04 <= t < end:
            f_ = font(66); sp = f_.getlength(" "); ws = [f_.getlength(x["w"]) for x in g]; lines = [[]]; cur = 0
            for x, w in zip(g, ws):
                if cur + w > 850 and lines[-1]: lines.append([]); cur = 0
                lines[-1].append((x, w)); cur += w + sp
            y = 1430 - (len(lines) - 1) * 41
            for L in lines:
                x = W / 2 - (sum(w for _, w in L) + sp * (len(L) - 1)) / 2
                for q, w in L: shadow_text(im, (x, y), q["w"], f_, AMB if q["s"] - .03 <= t else WHITE, "lm"); x += w + sp
                y += 82
            return
def overlay(f):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s, i = where(f); k = s["id"]; t = f / FPS; ti = i / FPS; T = s["frames"] / FPS; d = day_of(s, i)
    if k == "room":
        a = ss(0, .15, ti + .1) * (1 - ss(2.35, 2.65, ti)); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for n, (tx, c) in enumerate((("How long does", WHITE), ("mold", AMB), ("take to grow?", WHITE))): shadow_text(lay, (W / 2, 470 + n * 122 + (8 if n else 0)), tx, font(150 if n == 1 else 100), c, blur=14)
        if a < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
        im.alpha_composite(lay)
    if d is not None: hud(im, d, ss(0, .35, ti) if k == "leak" else 1, k)
    if k == "window": window_bar(im, d, ss(.1, .5, ti)); pill(im, 566, "Source: U.S. EPA. Clean water, most cases.", ss(1., 1.4, ti))
    if k == "macro": pill(im, 424, "Highly magnified", ss(.1, .4, ti))
    if k == "grow" and ti > 6.2: pill(im, 424, "Untreated wallboard: Krause et al., 2006 (JOEH)", ss(6.2, 6.6, ti))
    if k == "fix": pill(im, 262, "ANSI/IICRC S520: mold remediation", ss(.1, .4, ti), sz=32)
    if k == "end":
        shadow_text(im, (W / 2, 300), "Found a leak?", font(104), WHITE)
        for n, (a_, b_) in enumerate((("Stop the water", "Shut off the valve or the main"), ("Start drying", "Within 24 to 48 hours"), ("Already moldy?", "Remove it. Don't just spray it."))):
            a = ss(.35 + n * .45, .7 + n * .45, ti)
            if a <= 0: continue
            c = Image.new("RGBA", (860, 200), (0, 0, 0, 0)); g = ImageDraw.Draw(c); g.rounded_rectangle((0, 0, 859, 188), 40, fill=(14, 17, 22, 205), outline=(255, 255, 255, 50), width=2); g.ellipse((36, 46, 132, 142), fill=RED); g.text((84, 94), str(n + 1), font=font(56), fill=WHITE, anchor="mm"); g.text((172, 88), a_, font=font(56), fill=WHITE, anchor="ls"); g.text((172, 142), b_, font=font(36, False), fill=(208, 216, 228), anchor="ls")
            c.putalpha(c.getchannel("A").point(lambda v: int(v * a))); im.alpha_composite(c, (110, 385 + n * 206 + int(20 * (1 - a))))
    if k == "end": brand(im, ss(.2, .6, ti))
    pill(im, 1600, "Illustration. Timing varies with material, moisture and temperature.", 1, (14, 17, 22, 130), (225, 230, 238), 23); (None if t < 2.45 else captions(im, t)); return im
def render(f):
    a = (picture(f) * 255 + .5).astype(np.uint8); im = Image.fromarray(a).convert("RGBA"); im.alpha_composite(overlay(f)); return im.convert("RGB").tobytes()

# ---- sound
def audio(out):
    at = {s["id"]: s["start"] / FPS for s in SEQ}; ln = {s["id"]: s["frames"] / FPS for s in SEQ}; X = R + "/assets/sfx/"; inp = []; fl = []; lab = []
    def add(p, start, vol, dur=None, loop=False, fi=0., fo=0., grp="s"):
        n = len(lab); inp.extend((["-stream_loop", "-1"] if loop else []) + (["-t", f"{dur:.3f}"] if dur else []) + ["-i", p]); q = f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol}"
        if fi: q += f",afade=t=in:d={fi}"
        if fo and dur: q += f",afade=t=out:st={max(0, dur - fo):.3f}:d={fo}"
        fl.append(q + f",adelay={int(start * 1000)}:all=1[{grp}{n}]"); lab.append(f"{grp}{n}")
    for s in SEQ: add(f"{R}/assets/vo/{s['vo']}.mp3", s["vo_at"], 1.0, grp="v")
    tot = TOTAL / FPS; add(X + "bed.mp3", 0, .30, tot, True, .5, 1.5); add(X + "drip.mp3", at["leak"] - .7, .75, ln["leak"] + 1.0, True, .2, .4); a0 = at["soak"] + .3; add(X + "trickle.mp3", a0, .34, at["macro"] - a0, True, .8, .3); add(X + "trickle.mp3", at["grow"], .30, ln["grow"], True, .3, .3)
    add(X + "trickle.mp3", at["burst"], .4, 1., False, .1, .1); add(X + "creak.mp3", at["burst"] - .25, .8, 1.2, False, .05, .1); add(X + "burst.mp3", at["burst"] + .72, 1.0, ln["burst"] - .72, False, 0, .15); add(X + "rip.mp3", at["open"] - .08, .7); add(X + "drip.mp3", at["open"] + 1.5, .5, ln["open"] - 1.0, True, .3, .4); f2 = at["fix"] + LEN["fix1"] / FPS; add(X + "fan.mp3", f2, .30, ln["fix"] - LEN["fix1"] / FPS + 1.2, True, .1, 1.0)
    v = [l for l in lab if l[0] == "v"]; q = [l for l in lab if l[0] == "s"]
    fc = ";".join(fl) + f";{''.join(f'[{l}]' for l in v)}amix={len(v)}:normalize=0,asplit=2[vo][key];{''.join(f'[{l}]' for l in q)}amix={len(q)}:normalize=0[fx];[fx][key]sidechaincompress=threshold=.03:ratio=3.5:attack=20:release=350[fd];[vo][fd]amix=2:normalize=0,apad,atrim=0:{tot:.3f},loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", fc, "-map", "[o]", "-c:a", "pcm_s16le", out], check=True)
def srt(p):
    ts = lambda x: f"{int(x // 3600):02d}:{int(x // 60 % 60):02d}:{int(x % 60):02d},{int(x * 1000 % 1000):03d}"
    open(p, "w").write("\n".join(f"{n}\n{ts(g[0]['s'])} --> {ts(min(g[-1]['e'] + .15, CAPS[n][0]['s'] - .01 if n < len(CAPS) else 1e9))}\n{' '.join(w['w'] for w in g)}\n" for n, g in enumerate(CAPS, 1)))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--still"); ap.add_argument("--procs", type=int, default=max(2, (os.cpu_count() or 4) - 2)); A = ap.parse_args(); os.makedirs(R + "/out", exist_ok=True); os.makedirs(R + "/build", exist_ok=True)
    if A.still:
        for t in A.still.split(","): Image.frombytes("RGB", (W, H), render(int(float(t) * FPS))).save(f"{R}/build/still_{t}.png")
        sys.exit()
    miss = [f"{s}/{i:04d}" for s, v in J["shots"].items() for i in range(v.get("start", 0), v["frames"]) if not os.path.exists(f"{FR}/{s}/{i:04d}.png")]
    if miss: print("missing frames:", len(miss), miss[:5])
    audio(R + "/build/mix.wav"); o = f"{R}/out/{SPEC['id']}"; srt(o + ".srt")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", R + "/build/mix.wav", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-maxrate", "14M", "-bufsize", "28M", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", o + ".mp4"], stdin=subprocess.PIPE)
    with Pool(A.procs) as pool:
        for n, b in enumerate(pool.imap(render, range(TOTAL), chunksize=4)): p.stdin.write(b)
    p.stdin.close(); p.wait(); print("done", o + ".mp4")
