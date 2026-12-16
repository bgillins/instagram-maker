#!/usr/bin/env python3
"""Render text-on-screen reels (no voiceover): python3 tools/render.py [video_id ...]
Reads spec.json; clips from assets/clips/<name>.mp4; writes out/<id>.mp4.
Each scene: {clip, clipStart, dur, badge?, bubble?, text} or {end: true, dur, text}."""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / "spec.json").read_text())
BUILD = ROOT / "build"; BUILD.mkdir(exist_ok=True)
OUT = ROOT / "out"; OUT.mkdir(exist_ok=True)
W, H, FPS = 1080, 1920, 30
FONT = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
f = lambda weight, size: ImageFont.truetype(FONT % weight, size)

def shadow_text(img, xy, text, font, fill="white", anchor="la", spacing=10, align="left"):
    d = ImageDraw.Draw(img)
    d.multiline_text(xy, text, font=font, fill=fill, anchor=anchor, spacing=spacing, align=align,
                     stroke_width=max(4, font.size // 14), stroke_fill=(0, 0, 0, 235))

def badge(img, label):
    d = ImageDraw.Draw(img); font = f("SemiBold", 30)
    w = d.textlength(label, font=font)
    d.rounded_rectangle((60, 110, 60 + w + 64, 172), 31, fill=(0, 0, 0, 150))
    d.ellipse((82, 134, 96, 148), fill=(245, 180, 40, 255))
    d.text((110, 141), label, font=font, fill="white", anchor="lm")

def bubble(img, msg):
    d = ImageDraw.Draw(img); font = f("Medium", 44)
    words, lines, cur = msg.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) > 720: lines.append(cur); cur = w_
        else: cur = t
    lines.append(cur)
    bw = max(d.textlength(l, font=font) for l in lines) + 80; bh = len(lines) * 58 + 56
    x, y = 70, 250
    d.rounded_rectangle((x, y, x + bw, y + bh), 44, fill=(229, 229, 234, 250))
    d.polygon([(x + 30, y + bh - 12), (x - 6, y + bh + 22), (x + 74, y + bh - 4)], fill=(229, 229, 234, 250))
    for i, l in enumerate(lines): d.text((x + 40, y + 30 + i * 58), l, font=font, fill=(20, 20, 22))

def scene_overlay(sc, path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    grad = Image.new("L", (1, H), 0)
    for y in range(H):
        grad.putpixel((0, y), int(150 * max(0, (y - H * 0.52) / (H * 0.48)) ** 1.3))
    img.paste(Image.new("RGBA", (W, H), (0, 0, 0, 255)), (0, 0), grad.resize((W, H)))
    if sc.get("badge"): badge(img, sc["badge"])
    if sc.get("bubble"): bubble(img, sc["bubble"])
    n = sc["text"].count("\n") + 1
    font = f("Black", 104 if n <= 2 else 88)
    shadow_text(img, (70, H - 400), sc["text"], font, anchor="ld")
    img.save(path)

def end_card(sc, path):
    b = SPEC["brand"]; img = Image.new("RGBA", (W, H), (24, 25, 28, 255)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=(245, 180, 40)); cx = W // 2
    d.multiline_text((cx, 640), b["company"].upper().replace(" ", "\n"), font=f("Black", 150), fill="white", anchor="mm", spacing=0, align="center")
    d.text((cx, 850), b["city"].upper(), font=f("SemiBold", 40), fill=(245, 180, 40), anchor="mm")
    d.multiline_text((cx, 1090), sc["text"], font=f("Bold", 72), fill="white", anchor="mm", spacing=14, align="center")
    y = 1330
    for key, weight, size in (("phone", "Black", 84), ("url", "SemiBold", 48), ("license", "Medium", 36)):
        if b.get(key):
            d.text((cx, y), b[key], font=f(weight, size), fill="white" if key != "license" else (200, 200, 205), anchor="mm"); y += size + 46
    d.text((cx, H - 150), SPEC["disclosure"], font=f("Regular", 28), fill=(160, 160, 166), anchor="mm")
    img.convert("RGB").save(path)

def run(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)

def render(v):
    parts = []
    for i, sc in enumerate(v["scenes"]):
        part = BUILD / f"{v['id']}.{i}.mp4"; png = BUILD / f"{v['id']}.{i}.png"; d = sc["dur"]
        enc = ["-r", FPS, "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-an", "-t", d, part]
        if sc.get("end"):
            end_card(sc, png)
            run("-loop", "1", "-i", png, "-vf", f"fade=t=in:d=0.35,format=yuv420p", *enc)
        else:
            scene_overlay(sc, png)
            run("-ss", sc.get("clipStart", 0), "-i", ROOT / "assets/clips" / (sc["clip"] + ".mp4"), "-loop", "1", "-i", png, "-filter_complex",
                f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1[bg];"
                f"[1:v]format=rgba,fade=t=in:st=0.15:d=0.3:alpha=1[ov];[bg][ov]overlay=0:0:shortest=0", *enc)
        parts.append(part)
    lst = BUILD / f"{v['id']}.txt"; lst.write_text("".join(f"file '{p}'\n" for p in parts))
    total = sum(s["dur"] for s in v["scenes"]); out = OUT / f"{v['id']}.mp4"
    run("-f", "concat", "-safe", "0", "-i", lst, "-stream_loop", "-1", "-i", ROOT / "assets" / v["music"], "-filter_complex",
        f"[1:a]atrim=0:{total},afade=t=in:d=0.3,afade=t=out:st={total - 1.2}:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", total, "-movflags", "+faststart", out)
    print("wrote", out.relative_to(ROOT), f"{total:.1f}s")

only = sys.argv[1:]
for v in SPEC["videos"]:
    if not only or v["id"] in only: render(v)
