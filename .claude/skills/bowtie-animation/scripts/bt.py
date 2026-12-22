#!/usr/bin/env python3
"""Bow Tie Animation: storyboard file -> voice -> C++ guide video -> AI video prompt -> finished vertical video.

  bt.py voice  <campaign> <video#> [--draft]      narration (ElevenLabs). --draft guesses timings, costs nothing
  bt.py sfx    <campaign>                         sound effects listed in spec.json "sfx" (ElevenLabs, cached)
  bt.py plan   <campaign> <video#>                timings, captions, labels, .srt
  bt.py guide  <campaign> <video#> [--max 30]     caption-free guide clip(s) + reference stills + prompt for the AI video model
  bt.py sheet  <campaign> <video#> [clip.mp4 A]   contact sheet: guide, or guide (top) against an AI clip (bottom)
  bt.py finish <campaign> <video#> [--clip A=clip.mp4[:cut,cut,..]] ... [--take scene=other.mp4:12.6-15.0] [--take scene=c++] ...
                                                  final MP4. Without --clip, all C++. --take swaps in a better take of one scene
  bt.py check  <campaign> <video#>                size, length, sound level, black frames, one-frame flashes, contact sheet

spec.json is described in references/spec.md."""
import hashlib, json, os, pathlib, re, shutil, ssl, struct, subprocess, sys, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
FPS, W, H = 30, 1080, 1920
WHITE, INK = (255, 255, 255), (14, 17, 22)
PX = [HERE.parent/"assets/fonts/Inter_600SemiBold.ttf", HERE.parent/"assets/fonts/Inter_800ExtraBold.ttf"]


def die(m): sys.exit("bt.py: " + m)
def rgb(h, d): return tuple(int((h or d).lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
def run(*a, **k): return subprocess.run([str(x) for x in a], check=True, **k)
def out(*a): r = subprocess.run([str(x) for x in a], capture_output=True, text=True); return r.stdout + r.stderr
def length(p): return float(out("ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", p).strip().strip(","))
def words_only(t): return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()
def smooth(x): x = min(1, max(0, x)); return x*x*(3-2*x)


class Job:
    def __init__(s, camp, n=None):
        s.R = pathlib.Path(camp).resolve(); s.spec = json.loads((s.R/"spec.json").read_text())
        if n is None: return
        if not 1 <= int(n) <= len(s.spec["videos"]): die(f"video {n} is not in spec.json")
        s.v = s.spec["videos"][int(n)-1]; s.D = s.R/f"build/v{n}"; s.D.mkdir(parents=True, exist_ok=True)
        ids = [x["id"] for x in s.v["scenes"]]
        if len(set(ids)) != len(ids): die("two scenes share an id")
    def vo(s, text): return hashlib.sha1((s.spec["voice"]["id"]+s.spec["voice"]["model"]+text).encode()).hexdigest()[:12]
    def plan(s):
        p = s.D/"shots.json"
        if not p.exists(): die("run `plan` first")
        if p.stat().st_mtime < (s.R/"spec.json").stat().st_mtime: die("spec.json changed since `plan`; run `plan` again")
        P = json.loads(p.read_text())
        if P["draft"] and all((s.R/f"assets/vo/{q['vo']}.mp3").exists() for q in P["seq"]): die("the real voice is ready but the plan still has draft timings; run `plan` again")
        miss = sorted({f"assets/sfx/{x['name']}.mp3" for sc in s.v["scenes"] for x in sc.get("sfx", [])} | ({s.v["music"][0]} if s.v.get("music") else set())); miss = [m for m in miss if not (s.R/m).exists()]
        if miss: print("WARNING: missing sounds (run `sfx`, or fix the name):", ", ".join(miss)) if P["draft"] else die("missing sounds (run `sfx`, or fix the name): "+", ".join(miss))
        return P


# ---------------------------------------------------------------- ElevenLabs
def eleven(path, body):
    ca = "/root/.ccr/ca-bundle.crt"; ctx = ssl.create_default_context(cafile=ca if os.path.exists(ca) else None)
    # Cloud sessions add the key on the way out; on your own computer set ELEVENLABS_API_KEY.
    rq = urllib.request.Request("https://api.elevenlabs.io/v1/"+path, json.dumps(body).encode(), {"xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "proxy-injected"), "Content-Type": "application/json"})
    try: return urllib.request.urlopen(rq, context=ctx, timeout=120).read()
    except urllib.error.HTTPError as e: die(f"ElevenLabs said {e.code}: {e.read()[:300].decode(errors='replace')}")

def voice(j, draft):
    import base64
    O = j.R/"assets/vo"; O.mkdir(parents=True, exist_ok=True)
    for sc in j.v["scenes"]:
        h = j.vo(sc["vo"]); mp3, js = O/f"{h}.mp3", O/f"{h}.json"
        if mp3.exists() and js.exists(): print(" cached   ", sc["id"]); continue
        if draft:                                            # about 2.6 words a second, with a breath at each stop
            t, ws = 0, []
            for w in sc["vo"].split(): d = .16+.045*len(w); ws.append(dict(w=w, s=round(t, 3), e=round(t+d, 3))); t += d+(.32 if w[-1] in ".?!:" else .12 if w[-1] == "," else .02)
            (j.D/f"draft-{h}.json").write_text(json.dumps(dict(words=ws, duration=ws[-1]["e"]))); print(" draft    ", sc["id"], round(t, 1), "s"); continue
        d = json.loads(eleven(f"text-to-speech/{j.spec['voice']['id']}/with-timestamps?output_format=mp3_44100_128", dict(text=sc["vo"], model_id=j.spec["voice"]["model"], voice_settings=dict(stability=.55, similarity_boost=.8, style=.15, use_speaker_boost=True))))
        al = d.get("normalized_alignment") or d["alignment"]; ws, cur = [], None
        for c, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
            if c.isspace(): cur = None; continue
            if cur is None: cur = dict(w="", s=a, e=b); ws.append(cur)
            cur["w"] += c; cur["e"] = b
        mp3.write_bytes(base64.b64decode(d["audio_base64"])); js.write_text(json.dumps(dict(text=sc["vo"], words=ws, duration=al["character_end_times_seconds"][-1]), indent=1)); print(" generated", sc["id"])

def sfx(j):
    O = j.R/"assets/sfx"; O.mkdir(parents=True, exist_ok=True)
    for k, (prompt, sec) in j.spec.get("sfx", {}).items():
        if (O/f"{k}.mp3").exists(): print(" cached   ", k); continue
        (O/f"{k}.mp3").write_bytes(eleven("sound-generation", dict(text=prompt, duration_seconds=sec, prompt_influence=.5))); print(" generated", k)


# ---------------------------------------------------------------- timings, captions, labels
_F = {}
def font(size, bold=True): return _F.setdefault((size, bold), ImageFont.truetype(str(PX[bold]), size))
def canvas(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def fit(t, size, width, bold=True):
    while font(size, bold).getlength(t) > width: size -= 2
    return font(size, bold)
def text(im, xy, t, f, fill, anchor="mm"):
    b = f.getbbox(t, anchor=anchor); p = 40; sh = Image.new("L", (int(b[2]-b[0]+2*p), int(b[3]-b[1]+2*p)), 0); ImageDraw.Draw(sh).text((p-b[0], p-b[1]+3), t, font=f, fill=230, anchor=anchor)
    sh = sh.filter(ImageFilter.GaussianBlur(13)).point(lambda v: min(255, int(v*1.5))); l = Image.new("RGBA", sh.size, (0, 0, 0, 0)); l.putalpha(sh); im.alpha_composite(l, (max(0, int(xy[0]+b[0]-p)), max(0, int(xy[1]+b[1]-p)))); ImageDraw.Draw(im).text(xy, t, font=f, fill=fill, anchor=anchor)
def box(im, b, r, fill):
    x0, y0, x1, y1 = map(int, b); c = Image.new("RGBA", ((x1-x0)*2, (y1-y0)*2), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle((0, 0, c.width-1, c.height-1), r*2, fill=fill); im.alpha_composite(c.resize((x1-x0, y1-y0), Image.LANCZOS), (x0, y0))
def pill(im, y, t, size, fill=INK+(195,), fg=(236, 240, 246), bold=False):
    f = fit(t, size, 900, bold); w = f.getlength(t)+size*2; h = int(size*1.95); box(im, (W/2-w/2, y, W/2+w/2, y+h), h//2, fill); ImageDraw.Draw(im).text((W//2, y+h/2), t, font=f, fill=fg, anchor="mm")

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

def plan(j):
    B, S = j.spec["brand"], j.v["scenes"]; hot, red, navy = rgb(B.get("highlight"), "#ffc43d"), rgb(B.get("accent"), "#c8232c"), rgb(B.get("ink"), "#15233f")
    seq, f, draft = [], 0, False
    for i, sc in enumerate(S):
        h = j.vo(sc["vo"]); p = j.R/f"assets/vo/{h}.json"; q = j.D/f"draft-{h}.json"
        if not p.exists():
            if not q.exists(): die(f"no narration for scene '{sc['id']}'; run `voice` (or `voice --draft`)")
            p = q; draft = True
        w = json.loads(p.read_text()); a, b = sc.get("pad", (.2, 2.9) if sc.get("end_card") else (.30, .2) if i == 0 else (.10, .35)); n = round((a+w["duration"]+b)*FPS); t0 = f/FPS
        seq.append(dict(id=sc["id"], vo=h, start=f, frames=n, t0=t0, t1=(f+n)/FPS, vo_at=t0+a, words=[dict(w=x["w"], s=x["s"]+t0+a, e=x["e"]+t0+a) for x in w["words"]])); f += n
    tot = f/FPS; shutil.rmtree(j.D/"ov", ignore_errors=True); (j.D/"ov").mkdir(); LS = []
    def put(im, a, b, fi=.18, fo=0, dy=0):
        bb = im.getbbox(); c = im.crop(bb); n = f"{len(LS):03d}.rgba"; (j.D/"ov"/n).write_bytes(c.tobytes()); LS.append(dict(f=n, w=c.width, h=c.height, x=bb[0], y=bb[1], a=a, b=b, fi=fi, fo=fo, dy=dy))
    # captions: short groups, the spoken words light up
    caps = []
    for sc, q in zip(S, seq):
        for g in groups(q["words"]): caps.append((sc, g))
    for i, (sc, g) in enumerate(caps):
        if sc.get("captions", not sc.get("end_card") and words_only(" ".join(sc.get("title", []))) != words_only(sc["vo"])) is False: continue
        end = min(g[-1]["e"]+.35, caps[i+1][1][0]["s"]-.03 if i+1 < len(caps) else 1e9); fo = font(66); sp = fo.getlength(" "); lines, cur = [[]], 0
        for x in g:
            k = fo.getlength(x["w"])
            if cur+k > 850 and lines[-1]: lines.append([]); cur = 0
            lines[-1].append((x, k)); cur += k+sp
        wide = [sum(k for _, k in L)+sp*(len(L)-1) for L in lines]; half = (len(lines)-1)*41
        for wi in range(len(g)):
            im = canvas(); box(im, (W/2-max(wide)/2-34, 1430-half-58, W/2+max(wide)/2+34, 1430+half+58), 34, INK+(118,)); y = 1430-half
            for L, wd in zip(lines, wide):
                x = W/2-wd/2
                for w, k in L: text(im, (x, y), w["w"], fo, hot if w["s"] <= g[wi]["s"] else WHITE, "lm"); x += k+sp
                y += 82
            put(im, g[wi]["s"]-.03, g[wi+1]["s"]-.03 if wi+1 < len(g) else end, 0)
    ts = lambda x: f"{int(x//3600):02d}:{int(x//60%60):02d}:{int(x%60):02d},{int(x*1000%1000):03d}"; (j.R/"out").mkdir(exist_ok=True)
    (j.R/f"out/{j.v['id']}.srt").write_text("\n".join(f"{i}\n{ts(g[0]['s'])} --> {ts(min(g[-1]['e']+.15, caps[i][1][0]['s']-.01 if i < len(caps) else 1e9))}\n{' '.join(w['w'] for w in g)}\n" for i, (_, g) in enumerate(caps, 1)))
    im = canvas(); pill(im, 1600, B.get("disclosure", "Illustration. AI-generated scenes, animated."), 23, INK+(130,), (225, 230, 238)); put(im, 0, tot, 0)
    for sc, q in zip(S, seq):
        a, b = q["t0"], q["t1"]; name = sc["id"]
        if sc.get("title"):
            im = canvas(); y = 330
            for k, t in enumerate(sc["title"]): fo = fit(t, 124, 940); text(im, (W/2, y), t, fo, hot if k == len(sc["title"])-1 else WHITE); y += 134
            put(im, a, b, 0 if a == 0 else .18, .1)
        if sc.get("chip"):
            n, t = sc["chip"]; fo = fit(t, 50, 700); w = fo.getlength(t)+150; x = (W-w)/2; im = canvas(); box(im, (x, 260, x+w, 364), 52, INK+(205,)); box(im, (x+14, 274, x+90, 350), 38, red+(255,)); d = ImageDraw.Draw(im); d.text((x+52, 312), str(n), font=font(44), fill=WHITE, anchor="mm"); d.text((x+110, 312), t, font=fo, fill=WHITE, anchor="lm"); put(im, a, b, .12, 0, 22)
        for c in sc.get("callouts", []):
            t0 = a+.1
            if c.get("at"):
                hit = [w["s"] for w in q["words"] if c["at"].lower() in w["w"].lower()]
                if not hit: die(f"scene '{name}': callout word '{c['at']}' is not in the narration")
                t0 = hit[0]-.05
            im = canvas(); y = c.get("y", 420)
            if c.get("style") == "note": pill(im, y, c["text"], c.get("size", 28))
            elif c.get("style") == "alert": fo = fit(c["text"], c.get("size", 68), 760); box(im, (140, y-70, 940, y+70), 44, red+(240,)); ImageDraw.Draw(im).text((W/2, y), c["text"], font=fo, fill=WHITE, anchor="mm")
            else: text(im, (W/2, y), c["text"], fit(c["text"], c.get("size", 96), 960), hot if c.get("hot") else WHITE)
            put(im, t0, b, .2, 0, 24)
        if sc.get("end_card"):
            im = canvas(); box(im, (110, 1010, 970, 1366), 40, (255, 255, 255, 250)); d = ImageDraw.Draw(im)
            if B.get("logo"): L = Image.open(j.R/B["logo"]).convert("RGBA"); r = min(150/L.height, 780/L.width); L = L.resize((round(L.width*r), round(L.height*r)), Image.LANCZOS); im.alpha_composite(L, ((W-L.width)//2, 1034+(150-L.height)//2))
            else: d.text((W/2, 1110), B["name"], font=fit(B["name"], 64, 780), fill=navy, anchor="mm")
            d.text((W/2, 1238), B["phone"], font=font(66), fill=navy, anchor="mm"); d.text((W/2, 1294), B["site"], font=fit(B["site"], 32, 780, False), fill=navy, anchor="mm"); d.text((W/2, 1336), B["legal"], font=fit(B["legal"], 26, 800, False), fill=(70, 82, 104), anchor="mm"); put(im, a+.5, b, .3, 0, 24)
    json.dump(dict(total=f, draft=draft, seq=seq, ov=LS), open(j.D/"shots.json", "w")); print(f"{j.v['id']}: {tot:.1f} s{' (draft timings)' if draft else ''}")
    for sc, q in zip(S, seq): print(f"  {q['t0']:6.2f}-{q['t1']:5.2f}  {sc.get('footage', 'ai'):3s}  {q['id']:12s} {sc['vo']}")


# ---------------------------------------------------------------- C++ guide
def raw(j, name, gray=False):
    src = j.R/"assets/plates"/name; dst = j.R/"build/raw"/(src.stem+".raw"); dst.parent.mkdir(parents=True, exist_ok=True)
    if not src.exists(): die(f"missing still: {src}")
    if " " in str(dst): die("the campaign folder path and file names can't contain spaces")
    if dst.exists() and dst.stat().st_mtime > src.stat().st_mtime: return dst
    im = Image.open(src).convert("L" if gray else "RGB"); w, h = im.size; cw = min(w, round(h*9/16)); ch = min(h, round(w*16/9)); im = im.crop(((w-cw)//2, (h-ch)//2, (w-cw)//2+cw, (h-ch)//2+ch))
    if gray:                                                 # soften, or photo texture left in a depth map makes surfaces ripple
        im = im.resize((270, 480), Image.LANCZOS).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(5)); a = np.asarray(im, float); lo, hi = np.percentile(a, [1, 99]); im = Image.fromarray((np.clip((a-lo)/max(1, hi-lo), 0, 1)*255).astype(np.uint8))
    elif cw > 1620: im = im.resize((1620, 2880), Image.LANCZOS)
    a = np.asarray(im); dst.write_bytes(struct.pack("<3i", im.width, im.height, 1 if gray else 3)+a.tobytes()); return dst

def render(j, P, a, b, w, dst, crf=16):
    exe = j.R/"build/guide"; cpp = HERE/"guide.cpp"
    if not exe.exists() or exe.stat().st_mtime < cpp.stat().st_mtime: run("g++", "-O3", "-march=native", "-std=c++17", "-w", "-o", exe, cpp, "-lpthread")
    L = []
    for sc, q in zip(j.v["scenes"], P["seq"]):
        if q["start"]+q["frames"] <= a or q["start"] >= b: L.append(None); continue
        c0, c1 = sc.get("camera", [[.5, .5, 1.04], [.5, .5, 1.16]]); r = sc.get("reveal", {}); x, y = r.get("at", (.5, .5)); r0, r1 = r.get("when", (.15, .85)); D = sc.get("drips", []); G = sc.get("rings", []) if w == W else []      # rings only in finished C++ scenes: an AI model would copy them
        L.append(" ".join(map(str, [q["start"], q["frames"], raw(j, sc["image"]), raw(j, sc["after"]) if sc.get("after") else "-", raw(j, sc["depth"], True) if sc.get("depth") else "-", *c0, *c1, sc.get("ease", "smooth"), r.get("type", "fade"), x, y, r0, r1, sc.get("rain", 0), sc.get("parallax", .04), len(D), *[v for d in D for v in d], len(G), *[v for g in G for v in g]])))
    sh = j.D/f"{pathlib.Path(dst).stem}.txt"; sh.write_text("\n".join(x for x in L if x)+"\n"); h = w*16//9
    e = subprocess.Popen([str(exe), str(sh), str(w), str(h), str(a), str(b)], stdout=subprocess.PIPE)
    run("ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", FPS, "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "ultrafast" if crf < 14 else "fast", "-crf", crf, "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", dst, stdin=e.stdout)
    if e.wait(): die("the guide engine stopped; see the message above")

def chunks(j, P, mx):
    """Runs of neighbouring AI scenes, each no longer than the model allows, always split on a scene change."""
    C = []; new = True
    for i, (sc, q) in enumerate(zip(j.v["scenes"], P["seq"])):
        if sc.get("footage", "ai") != "ai": new = True; continue
        if q["frames"]/FPS > mx: die(f"scene '{q['id']}' alone is longer than {mx} s; split its line")
        if new or q["t1"]-P["seq"][C[-1][0]]["t0"] > mx: C.append([])
        C[-1].append(i); new = False
    return C

NUM = "zero one two three four five six seven eight nine ten eleven twelve".split()
def guide(j, mx):
    P = j.plan(); C = chunks(j, P, mx); up = j.D/"upload"; shutil.rmtree(up, ignore_errors=True); up.mkdir()
    if P["draft"]: print("NOTE: draft timings. Make the real voice and re-run before paying for AI video.")
    json.dump(C, open(j.D/"chunks.json", "w"))
    if not C: print("no scenes use AI footage; go straight to `finish`"); return
    for k, c in enumerate(C):
        L = chr(65+k); a, b = P["seq"][c[0]], P["seq"][c[-1]]; dur = b["t1"]-a["t0"]; render(j, P, a["start"], b["start"]+b["frames"], 720, up/f"{L}-guide.mp4"); refs = []; lines = []
        for i in c:
            sc, q = j.v["scenes"][i], P["seq"][i]
            if not sc.get("action"): die(f"scene '{q['id']}' needs an \"action\" (what physically happens) for the AI prompt")
            n = sc.get("after") or sc["image"]
            if n not in refs: refs.append(n)
            lines.append(f"{q['t0']-a['t0']:.1f}-{q['t1']-a['t0']:.1f}s (look: reference image {refs.index(n)+1}): {sc['action']}")
        for m, n in enumerate(refs, 1): im = Image.open(j.R/"assets/plates"/n).convert("RGB"); im.thumbnail((1440, 2560), Image.LANCZOS); im.save(up/f"{L}-ref{m}-{pathlib.Path(n).stem}.jpg", quality=93)
        num = NUM[len(c)] if len(c) < 13 else str(len(c)); shots = f"{num} shots with hard cuts" if len(c) > 1 else "one continuous shot"
        (up/f"{L}-prompt.txt").write_text(f"Photorealistic vertical documentary video, {round(dur)} seconds, {shots}. Follow the reference video exactly for shot order, cut times, framing and camera moves. Use the reference images for the look of each place. Replace the still-photo look of the reference video with real footage: true physics, natural light, handheld camera, real depth. Objects keep their shape and place unless the shot says they change.\n\n"+"\n".join(lines)+f"\n\n{j.spec.get('avoid', 'No people, no text, no captions, no logos, no numbers, no glowing effects.')}\n")
        print(f"clip {L}: {dur:.1f} s -> ask the model for {round(dur)} s, 9:16, {len(refs)} reference stills. Files: {up}/{L}-*")

def frames(src, times, w=216):
    r = []
    for t in times: p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.3f}", "-i", str(src), "-frames:v", "1", "-vf", f"scale={w}:{w*16//9}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout; r.append(np.frombuffer(p, np.uint8).reshape(w*16//9, w, 3) if p else np.zeros((w*16//9, w, 3), np.uint8))
    return r
def grid(rows, dst): Image.fromarray(np.concatenate([np.concatenate(r, 1) for r in rows])).save(dst, quality=88); print("look at", dst)

def sheet(j, clip, L):
    P = j.plan(); up = j.D/"upload"
    for k, c in enumerate(json.load(open(j.D/"chunks.json"))):
        if clip and chr(65+k) != L: continue
        g = up/f"{chr(65+k)}-guide.mp4"; t0 = P["seq"][c[0]]["t0"]; T = [P["seq"][i]["t0"]-t0+(P["seq"][i]["frames"]/FPS)*x for i in c for x in (.2, .8)]; rows = []
        r = length(clip)/length(g) if clip else 1
        for i in range(0, len(T), 8):
            t = T[i:i+8]; pad = [np.zeros((384, 216, 3), np.uint8)]*(8-len(t) if len(T) > 8 else 0); rows.append(frames(g, t)+pad)
            if clip: rows.append(frames(clip, [x*r for x in t])+pad)
        grid(rows, j.D/f"sheet-{chr(65+k)}{'-compare' if clip else ''}.jpg")


# ---------------------------------------------------------------- finish
def cuts(p): return [float(x) for x in re.findall(r"pts_time:([\d.]+)", out("ffmpeg", "-hide_banner", "-i", p, "-vf", "select='gt(scene,0.25)',showinfo", "-an", "-f", "null", "-"))]

def retime(clip, want, dst, given):
    """AI models drift: line the clip's cuts up with ours, so each picture lands on its line."""
    D, tot = length(clip), want[-1]
    if given: a, b = [0, *given, D], want; len(a) == len(b) or die(f"give {len(want)-2} cut times, one per scene change")
    else:
        found = cuts(clip); a, b = [0], [0]
        for w in want[1:-1]:
            near = [x for x in found if abs(x-w*D/tot) < 1.3 and x > a[-1]+.4]
            if near: a.append(min(near, key=lambda x: abs(x-w*D/tot))); b.append(w)
            else: print(f"  no cut found near {w:.2f} s: left alone. If the picture is early or late there, pass the cut times yourself")
        a.append(D); b.append(tot)
    fl = []
    for k in range(len(a)-1):
        r = (b[k+1]-b[k])/(a[k+1]-a[k]); print(f"  {a[k]:6.2f}-{a[k+1]:5.2f} -> {b[k]:6.2f}-{b[k+1]:5.2f}  speed x{1/r:.2f}{'   <- noticeable, look at it' if not .85 < r < 1.2 else ''}")
        fl.append(f"[0:v]trim={a[k]}:{a[k+1]},setpts=(PTS-STARTPTS)*{r:.5f},fps={FPS},tpad=stop_mode=clone:stop_duration=0.5,trim=end_frame={round(b[k+1]*FPS)-round(b[k]*FPS)},setpts=PTS-STARTPTS[s{k}]")
    n = len(a)-1; run("ffmpeg", "-v", "error", "-y", "-i", clip, "-filter_complex", ";".join(fl)+";"+"".join(f"[s{k}]" for k in range(n))+f"concat=n={n}:v=1:a=0,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}[v]", "-map", "[v]", "-c:v", "libx264", "-crf", "10", "-preset", "ultrafast", "-pix_fmt", "yuv420p", dst)

def audio(j, P):
    T = P["total"]/FPS; inp, fl, v, fx = [], [], [], []
    def add(p, at, vol, dur=None, loop=False, vo=False, fade=.15):
        if not p.exists(): die(f"missing sound: {p}")
        i = len(fl); inp.extend((["-stream_loop", "-1"] if loop else [])+(["-t", f"{dur:.3f}"] if dur else [])+["-i", str(p)]); s = f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol}"
        if not vo: s += ",afade=t=in:d=0.05"+(f",afade=t=out:st={max(0, dur-fade):.3f}:d={fade}" if dur else "")
        fl.append(s+f",adelay={int(max(0, at)*1000)}:all=1[a{i}]"); (v if vo else fx).append(f"[a{i}]")
    for q in P["seq"]:
        p = j.R/f"assets/vo/{q['vo']}.mp3"
        if p.exists(): add(p, q["vo_at"], 1, vo=True)
    if not v: print("  no narration yet: silent draft"); return None
    if j.v.get("music"): add(j.R/j.v["music"][0], 0, j.v["music"][1], T, True, fade=1.6)
    for sc, q in zip(j.v["scenes"], P["seq"]):
        for s in sc.get("sfx", []): o = s.get("at", 0); add(j.R/f"assets/sfx/{s['name']}.mp3", q["t0"]+o, s.get("vol", .5), None if s.get("once") else q["t1"]-q["t0"]-o, not s.get("once"))
    g = ";".join(fl)+f";{''.join(v)}amix={len(v)}:normalize=0"
    g += f",asplit=2[vo][key];{''.join(fx)}amix={len(fx)}:normalize=0[fx];[fx][key]sidechaincompress=threshold=.03:ratio=3.5:attack=20:release=350[fd];[vo][fd]amix=2:normalize=0" if fx else ""
    run("ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", g+f",apad,atrim=0:{T:.3f},loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]", "-map", "[o]", "-c:a", "pcm_s16le", j.D/"mix.wav"); return j.D/"mix.wav"

def finish(j, clips, takes=()):
    P = j.plan(); given = {}; pick = {}
    for t in takes:
        m = re.fullmatch(r"([^=]+)=(?:c\+\+|(.+):([\d.]+)-([\d.]+))", t) or die(f"--take should look like slab=clip.mp4:12.6-15.0 or slab=c++, not {t}"); m[1] in [q["id"] for q in P["seq"]] or die(f"no scene called {m[1]}"); pick[m[1]] = (m[2], float(m[3]), float(m[4])) if m[2] else None
    for c in clips:
        m = re.fullmatch(r"([A-Z])=(.+?)(?::([\d.,]+))?", c) or die(f"--clip should look like A=clip.mp4, not {c}"); given[m[1]] = (m[2], [float(x) for x in m[3].split(",")] if m[3] else None)
    C = json.load(open(j.D/"chunks.json")) if given else []; parts, i = [], 0
    for k in given: ord(k)-65 < len(C) or die(f"there is no clip {k}")
    while i < len(P["seq"]):
        k = next((k for k, c in enumerate(C) if c[0] == i and chr(65+k) in given), None); q = P["seq"][i]
        if k is None:
            p = j.D/f"part-{i}.mp4"; print("C++ scene", q["id"]); render(j, P, q["start"], q["start"]+q["frames"], W, p, 12); i += 1
        else:
            clip, g = given[chr(65+k)]; p = j.D/f"part-{i}.mp4"; print("AI clip", chr(65+k)); retime(clip, [P["seq"][x]["t0"]-q["t0"] for x in C[k]]+[P["seq"][C[k][-1]]["t1"]-q["t0"]], p, g)
            i = C[k][-1]+1
        parts.append(p)
    for i, q in enumerate(P["seq"]):                         # best take per scene: laid over the assembled video
        if q["id"] not in pick: continue
        p = j.D/f"take-{i}.mp4"; t = pick[q["id"]]; print("take for", q["id"], t or "C++")
        if t: r = q["frames"]/FPS/(t[2]-t[1]); print(f"  speed x{1/r:.2f}"); run("ffmpeg", "-v", "error", "-y", "-i", t[0], "-vf", f"trim={t[1]}:{t[2]},setpts=(PTS-STARTPTS)*{r:.6f},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},tpad=stop_mode=clone:stop_duration=0.5,trim=end_frame={q['frames']}", "-an", "-c:v", "libx264", "-crf", 10, "-preset", "ultrafast", "-pix_fmt", "yuv420p", p)
        else: render(j, P, q["start"], q["start"]+q["frames"], W, p, 12)
        pick[q["id"]] = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(p), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    ov = P["ov"]; wav = audio(j, P); T = P["total"]/FPS; cache = {}
    dst = j.R/f"out/{j.v['id']}.mp4"; tmp = j.D/"final.mp4"; (j.D/"parts.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    a = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(j.D/"parts.txt"), "-vf", f"fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    b = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *(["-i", str(wav)] if wav else []), "-t", f"{T:.4f}", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-maxrate", "8M", "-bufsize", "16M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(tmp)], stdin=subprocess.PIPE)
    last = None
    for f in range(P["total"]):
        r = a.stdout.read(W*H*3)
        if len(r) < W*H*3:
            if P["total"]-f > 2 or last is None: die(f"footage ran out at frame {f} of {P['total']}")
            r = last
        q = next(q for q in P["seq"] if q["start"] <= f < q["start"]+q["frames"])
        if q["id"] in pick: r = pick[q["id"]].stdout.read(W*H*3); len(r) == W*H*3 or die(f"the take for {q['id']} is too short")
        last = r; im = np.frombuffer(r, np.uint8).reshape(H, W, 3).copy(); t = f/FPS
        for o in ov:
            if not o["a"]-1e-6 <= t < o["b"]-1e-6: continue
            k = smooth((t-o["a"]+.017)/o["fi"]) if o["fi"] else 1; al = k*(1-smooth((t-o["b"]+o["fo"])/o["fo"]) if o["fo"] else 1); y = o["y"]+int(o["dy"]*(1-k))
            if o["f"] not in cache: cache[o["f"]] = np.fromfile(j.D/"ov"/o["f"], np.uint8).reshape(o["h"], o["w"], 4).astype(np.float32)
            p = cache[o["f"]][:H-y]; z = im[y:y+p.shape[0], o["x"]:o["x"]+o["w"]]; z[:] = (z+(p[..., :3]-z)*(p[..., 3:]/255*al)+.5).astype(np.uint8)
        b.stdin.write(im.tobytes())
    b.stdin.close(); a.kill()
    if b.wait(): die("the encoder failed")
    shutil.move(tmp, dst); print("done", dst, f"{T:.1f} s")


def check(j):
    P = j.plan(); p = j.R/f"out/{j.v['id']}.mp4"; T = P["total"]/FPS; bad = []
    info = out("ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,duration", "-of", "csv=p=0", p); print(info.strip()); abs(length(p)-T) < .1 or bad.append(f"length {length(p):.2f}, planned {T:.2f}")
    if "1080,1920" not in info: bad.append("not 1080x1920")
    if "aac" not in info: bad.append("no sound")
    else:
        L = out("ffmpeg", "-hide_banner", "-i", p, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"); I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", L)[-1]); pk = float(re.findall(r"Peak:\s+(-?[\d.]+)", L)[-1]); print(f"loudness {I} LUFS, peak {pk} dBFS"); -16.5 < I < -12 or bad.append("loudness should be near -14"); pk < -.5 or bad.append("peak too hot")
    d = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", "scale=54:96", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 96, 54).astype(np.float32)
    dark = [i for i in range(len(d)) if d[i].max() < 24]; dark and bad.append(f"black frames: {dark[:8]}")
    j1 = np.abs(d[1:]-d[:-1]).mean((1, 2)); j2 = np.abs(d[2:]-d[:-2]).mean((1, 2)); fl = [i+1 for i in range(len(j2)) if min(j1[i], j1[i+1]) > 6 and j2[i] < .35*min(j1[i], j1[i+1])]; fl and bad.append(f"one-frame flashes at frames {fl[:8]}")
    if P["draft"]: bad.append("draft timings, no real voice")
    t = np.arange(.5, T, max(1, T/40)); fr = frames(p, t, 180); fr += [np.zeros_like(fr[0])]*(-len(fr) % 8); grid([fr[i:i+8] for i in range(0, len(fr), 8)], j.D/"final-sheet.jpg")
    print("PROBLEMS:\n  "+"\n  ".join(bad) if bad else "measurements OK. Now look at the sheet: does every picture match its caption?"); sys.exit(bool(bad))


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    cmd, camp, r = a[0], a[1], a[2:]
    if cmd == "sfx": sfx(Job(camp)); sys.exit()
    if not r: sys.exit(__doc__)
    j = Job(camp, r[0]); r = r[1:]
    if cmd == "voice": voice(j, "--draft" in r)
    elif cmd == "plan": plan(j)
    elif cmd == "guide": guide(j, float(r[r.index("--max")+1]) if "--max" in r else 30)
    elif cmd == "sheet": sheet(j, r[0] if r else None, r[1] if len(r) > 1 else "A")
    elif cmd == "finish": finish(j, [r[i+1] for i, x in enumerate(r) if x == "--clip"], [r[i+1] for i, x in enumerate(r) if x == "--take"])
    elif cmd == "check": check(j)
    else: sys.exit(__doc__)
