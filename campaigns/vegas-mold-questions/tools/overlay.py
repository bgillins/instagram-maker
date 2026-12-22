"""Voice timings -> shot list, captions, labels and end card for the C++ engine (build/v1, build/v2), plus the .srt files."""
import json, hashlib, pathlib, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = pathlib.Path(__file__).resolve().parent.parent; SPEC = json.load(open(R/"spec.json")); B = SPEC["brand"]; FPS = 30; W, H = 1080, 1920
RED, NAVY, AMB, WHITE, INK = (200, 35, 44), (21, 35, 63), (255, 196, 61), (255, 255, 255), (14, 17, 22)
PAD = dict(desert=(.30, .15), wall=(.10, .45), xray=(.10, .55), split=(.12, .35), hall=(.15, .35), dry=(.15, .45), end=(.2, 2.9), hook=(.30, .25), dive=(.12, .55), three=(.1, .5), merge=(.12, .4), size=(.1, .45), paint=(.1, .75))
_f = {}
def font(s, b=True):
    if (s, b) not in _f: _f[s, b] = ImageFont.truetype(str(R/f"assets/fonts/Inter_{'800ExtraBold' if b else '600SemiBold'}.ttf"), s)
    return _f[s, b]
def groups(words):
    """Split at sentence ends, then into even pieces of about 20 letters, so no word is left alone."""
    S, g = [], []
    for w in words:
        g.append(w)
        if w["w"][-1] in ".?!:": S.append(g); g = []
    if g: S.append(g)
    size = lambda x: len(" ".join(w["w"] for w in x)); R = []
    for s in S:
        best = None
        for n in range(1, len(s)+1):
            def cutup(ws, n):
                if n == 1: yield [ws]; return
                for i in range(1, len(ws)-n+2):
                    if size(ws[:i]) <= 26 or i == 1:
                        for rest in cutup(ws[i:], n-1): yield [ws[:i]]+rest
            if size(s)/n > 26: continue
            for c in cutup(s, n):
                cost = sum((size(x)-20)**2/20+(40 if size(x) > 26 else 0)+(15 if len(x) == 1 and len(s) > 1 else 0)-(12 if x[-1]["w"][-1] == "," else 0) for x in c)
                if best is None or cost < best[0]: best = (cost, c)
            if best and n > size(s)/20+1: break
        R += best[1] if best else [s]
    return R
def canvas(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def text(im, xy, t, f, fill, anchor="mm", blur=9, op=190):
    b = f.getbbox(t, anchor=anchor); p = 36; sh = Image.new("L", (int(b[2]-b[0]+2*p), int(b[3]-b[1]+2*p)), 0); ImageDraw.Draw(sh).text((p-b[0], p-b[1]+3), t, font=f, fill=op, anchor=anchor); sh = sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: min(255, int(v*1.5)))
    l = Image.new("RGBA", sh.size, (0, 0, 0, 0)); l.putalpha(sh); im.alpha_composite(l, (max(0, int(xy[0]+b[0]-p)), max(0, int(xy[1]+b[1]-p)))); ImageDraw.Draw(im).text(xy, t, font=f, fill=fill, anchor=anchor)
def rr(im, box, r, fill, outline=None, w=2):
    x0, y0, x1, y1 = box; c = Image.new("RGBA", ((x1-x0)*2, (y1-y0)*2), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle((0, 0, c.width-1, c.height-1), r*2, fill=fill, outline=outline, width=w*2); im.alpha_composite(c.resize((x1-x0, y1-y0), Image.LANCZOS), (x0, y0))
def pill(im, y, t, sz=30, fill=INK+(195,), fg=(236, 240, 246), x=W//2, b=False):
    f = font(sz, b); w = int(f.getlength(t))+sz*2; h = int(sz*1.95); rr(im, (int(x-w/2), y, int(x+w/2), y+h), h//2, fill); ImageDraw.Draw(im).text((x, y+h/2), t, font=f, fill=fg, anchor="mm")
def chip(im, y, n, t):
    f = font(50); w = int(f.getlength(t))+150; x = (W-w)//2; rr(im, (x, y, x+w, y+104), 52, INK+(205,)); rr(im, (x+14, y+14, x+90, y+90), 38, RED+(255,)); d = ImageDraw.Draw(im); d.text((x+52, y+52), str(n), font=font(44), fill=WHITE, anchor="mm"); d.text((x+110, y+52), t, font=f, fill=WHITE, anchor="lm")
def brand(im):
    rr(im, (110, 1010, 970, 1366), 40, (255, 255, 255, 250)); L = Image.open(R/"assets/brand/qfr-logo.png").convert("RGBA"); L = L.resize((round(L.width*150/L.height), 150), Image.LANCZOS); im.alpha_composite(L, ((W-L.width)//2, 1034)); d = ImageDraw.Draw(im)
    d.text((540, 1238), B["phone"], font=font(66), fill=NAVY, anchor="mm"); d.text((540, 1294), B["site"], font=font(32, False), fill=NAVY, anchor="mm"); d.text((540, 1336), B["legal"], font=font(26, False), fill=(70, 82, 104), anchor="mm")
for vi, v in enumerate(SPEC["videos"], 1):
    D = R/f"build/v{vi}"; shutil.rmtree(D, ignore_errors=True); (D/"ov").mkdir(parents=True); seq = {}; f = 0; order = []
    for sc in v["scenes"]:
        h = hashlib.sha1((SPEC["voice"]["id"]+SPEC["voice"]["model"]+sc["vo"]).encode()).hexdigest()[:12]; j = json.load(open(R/f"assets/vo/{h}.json")); a, b = PAD.get(sc["id"], (.10, .30)); n = round((a+j["duration"]+b)*FPS); t0 = f/FPS
        seq[sc["id"]] = dict(id=sc["id"], vo=h, start=f, frames=n, vo_at=t0+a, t0=t0, t1=(f+n)/FPS, words=[dict(w=w["w"].replace("'black", "“black").replace("mold,'", "mold,”"), s=w["s"]+t0+a, e=w["e"]+t0+a) for w in j["words"]]); order.append(sc["id"]); f += n
    tot = f/FPS; (D/"shots.txt").write_text("".join(f"{k} {seq[k]['start']} {seq[k]['frames']}\n" for k in order)); json.dump(dict(fps=FPS, total=f, seq=[seq[k] for k in order]), open(D/"shots.json", "w"), indent=1); LS = []
    def put(im, a, b, fi=.18, fo=.15, dy=0):
        bb = im.getbbox(); c = im.crop(bb); n = f"{len(LS):03d}.rgba"; (D/"ov"/n).write_bytes(c.tobytes()); LS.append(f"{n} {c.width} {c.height} {bb[0]} {bb[1]} {a:.4f} {b:.4f} {fi} {fo} {dy}")
    def at(k, word, nth=0): return [w for w in seq[k]["words"] if word in w["w"].lower()][nth]["s"]
    S = lambda k: (seq[k]["t0"], seq[k]["t1"])
    # permanent disclosure
    im = canvas(); pill(im, 1600, "Illustration. AI-generated scenes, animated.", 23, INK+(130,), (225, 230, 238)); put(im, 0, tot, 0, 0)
    # captions
    caps = []
    for k in order:
        for g in groups(seq[k]["words"]): caps.append((k, g))
    for i, (k, g) in enumerate(caps):
        end = min(g[-1]["e"]+.35, caps[i+1][1][0]["s"]-.03 if i+1 < len(caps) else 1e9)
        if k in ("end", "hook"): continue
        fo = font(66); sp = fo.getlength(" "); lines = [[]]; cur = 0
        for x in g:
            q = fo.getlength(x["w"])
            if cur+q > 850 and lines[-1]: lines.append([]); cur = 0
            lines[-1].append((x, q)); cur += q+sp
        for wi in range(len(g)):
            im = canvas(); top = 1430-(len(lines)-1)*41-58; wd = int(max(sum(q for _, q in L)+sp*(len(L)-1) for L in lines)); rr(im, ((W-wd)//2-34, top, (W+wd)//2+34, 1430+(len(lines)-1)*41+58), 34, INK+(118,)); y = 1430-(len(lines)-1)*41
            for L in lines:
                x = W/2-(sum(q for _, q in L)+sp*(len(L)-1))/2
                for w, q in L: text(im, (x, y), w["w"], fo, AMB if w["s"] <= g[wi]["s"] else WHITE, "lm", 13, 255); x += q+sp
                y += 82
            put(im, g[wi]["s"]-.03, g[wi+1]["s"]-.03 if wi+1 < len(g) else end, 0, 0)
    ts = lambda x: f"{int(x//3600):02d}:{int(x//60%60):02d}:{int(x%60):02d},{int(x*1000%1000):03d}"; (R/"out").mkdir(exist_ok=True)
    (R/f"out/{v['id']}.srt").write_text("\n".join(f"{i}\n{ts(g[0]['s'])} --> {ts(min(g[-1]['e']+.15, caps[i][1][0]['s']-.01 if i < len(caps) else 1e9))}\n{' '.join(w['w'] for w in g)}\n" for i, (k, g) in enumerate(caps, 1)))
    if vi == 1:
        a, b = S("desert"); im = canvas(); text(im, (540, 330), "Can mold grow", font(112), WHITE, blur=14); text(im, (540, 462), "in Las Vegas?", font(124), AMB, blur=14); put(im, 0, b-.02, 0, .15)
        for i, (k, t) in enumerate((("slab", "Under the slab"), ("ac", "In the attic"), ("cooler", "On the roof"), ("monsoon", "Monsoon season")), 1): im = canvas(); chip(im, 260, i, t); put(im, *S(k), .12, 0, 22)
        a, b = S("split"); im = canvas(); pill(im, 262, "OUTSIDE", 44, b=True); pill(im, 1000, "INSIDE THE WALL", 44, b=True); put(im, a, b, .12, 0)
        a, b = S("paper"); im = canvas(); pill(im, 262, "Magnified"); put(im, a, b)
        a, b = S("dry"); t = at("dry", "twenty-four"); im = canvas(); rr(im, (150, 250, 930, 520), 44, INK+(205,)); d = ImageDraw.Draw(im); d.text((540, 318), "Dry it within", font=font(46, False), fill=(214, 221, 232), anchor="mm"); d.text((540, 420), "24 to 48 hours", font=font(96), fill=AMB, anchor="mm"); put(im, t-.1, b, .2, 0, 24); im = canvas(); pill(im, 540, "Source: U.S. EPA. Clean water, most cases.", 28); put(im, t+.3, b, .2, 0)
        a, b = S("end"); im = canvas(); text(im, (540, 420), "Dry city.", font(150), WHITE, blur=14); put(im, a+.1, b+9, .2, 0, 24); im = canvas(); text(im, (540, 590), "Wet wall.", font(150), AMB, blur=14); put(im, at("end", "wet")-.05, b+9, .2, 0, 24); im = canvas(); text(im, (540, 760), "That’s all it takes.", font(66, False), WHITE); put(im, at("end", "that")-.05, b+9, .2, 0, 24); im = canvas(); brand(im); put(im, a+.5, b+9, .3, 0, 24)
    else:
        a, b = S("hook"); im = canvas(); text(im, (540, 350), "Is this", font(110), WHITE, blur=14); text(im, (540, 490), "black mold?", font(150), AMB, blur=14); put(im, 0, b+.55, 0, .2)
        a, b = S("cant"); im = canvas(); d = ImageDraw.Draw(im); L = 90
        for x, sx in ((110, 1), (970, -1)):
            for y, sy in ((640, 1), (1290, -1)): d.line((x, y, x+sx*L, y), fill=(255, 255, 255, 225), width=6); d.line((x, y, x, y+sy*L), fill=(255, 255, 255, 225), width=6)
        put(im, a+.1, b, .2, 0)
        for q in (.15, 1.35, 2.35): im = canvas(); ImageDraw.Draw(im).rounded_rectangle((440, 760, 640, 960), 12, outline=AMB+(255,), width=5); put(im, a+q, min(b, a+q+.75), .15, .15)
        a, b = S("dive"); t = at("dive", "stachy"); im = canvas(); pill(im, 262, "Highly magnified"); put(im, a+2.7, b); im = canvas(); text(im, (540, 420), "Stachybotrys", font(118), AMB, blur=14); text(im, (540, 510), "“stack-ee-BOT-ris”", font(50, False), WHITE); put(im, t-.08, b, .2, 0, 24)
        a, b = S("stachy"); im = canvas(); pill(im, 262, "Magnified: wet drywall paper"); put(im, a, b)
        a, b = S("three"); im = canvas(); 
        for i, (x, y) in enumerate(((800, 355), (280, 758), (810, 1162)), 1): rr(im, (x-46, y-46, x+46, y+46), 46, INK+(215,)); ImageDraw.Draw(im).text((x, y), str(i), font=font(54), fill=WHITE, anchor="mm")
        put(im, a+.5, b, .2, .1)
        a, b = S("merge"); t = at("merge", "treat"); im = canvas(); pill(im, 262, "Source: CDC"); put(im, at("merge", "cdc")-.1, b, .2, 0); im = canvas(); rr(im, (140, 330, 940, 494), 44, RED+(240,)); ImageDraw.Draw(im).text((540, 412), "Same rule: remove it", font=font(68), fill=WHITE, anchor="mm"); put(im, t-.05, b, .2, 0, 24)
        a, b = S("ask"); im = canvas(); chip(im, 250, 1, "Where’s the water?"); put(im, at("ask", "where")-.05, b, .2, 0, 24); im = canvas(); chip(im, 374, 2, "How big is it?"); put(im, at("ask", "how")-.05, b, .2, 0, 24)
        a, b = S("size"); im = canvas(); pill(im, 530, "3 feet", 46, b=True); put(im, a+.6, b, .2, 0); im = canvas(); pill(im, 905, "3 feet", 46, x=945, b=True); put(im, a+1.0, b, .2, 0)
        t = at("size", "bigger"); im = canvas(); rr(im, (140, 236, 940, 376), 44, INK+(205,)); ImageDraw.Draw(im).text((540, 306), "Often a DIY cleanup", font=font(68), fill=WHITE, anchor="mm"); put(im, at("size", "often")-.1, t-.05, .2, .12, 24); im = canvas(); rr(im, (140, 236, 940, 376), 44, RED+(240,)); ImageDraw.Draw(im).text((540, 306), "Bigger? Call a pro", font=font(68), fill=WHITE, anchor="mm"); put(im, t, b, .2, 0, 24); im = canvas(); pill(im, 398, "Source: U.S. EPA. Health concerns? Ask a doctor first.", 28); put(im, at("size", "epa")-.1, b, .2, 0)
        a, b = S("end"); im = canvas(); text(im, (540, 290), "Black, green, or white:", font(66, False), WHITE); put(im, at("end", "black")-.05, b+9, .2, 0, 24); im = canvas(); text(im, (540, 420), "Fix the water.", font(116), WHITE, blur=14); put(im, at("end", "fix")-.4, b+9, .2, 0, 24); im = canvas(); text(im, (540, 570), "Remove the mold.", font(104), AMB, blur=14); put(im, at("end", "remove")-.15, b+9, .2, 0, 24); im = canvas(); brand(im); put(im, a+.5, b+9, .3, 0, 24)
    (D/"ov/list.txt").write_text("\n".join(LS)+"\n"); print(v["id"], round(tot, 2), "s", len(LS), "overlays", {k: round(seq[k]["frames"]/FPS, 2) for k in order})
