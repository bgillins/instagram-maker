#!/usr/bin/env python3
"""Post-production for a finished Seedance clip, in HyperFrames.

Adds the hook text, and swaps any word the model said wrong for the person's
real recording of it (from their word bank). Never adds a "Dramatization"
label (Bowtie, 2026-12-08).
The picture itself is never regenerated.

Usage:  python3 post-kit/build.py campaigns/<campaign>              build, check, render
        python3 post-kit/build.py campaigns/<campaign> --preview    build, check, stills only

Reads   campaigns/<campaign>/post.json                (see CLAUDE.md for the fields)
        clients/<client_slug>/brand/brand.json        (colours, font file)
Writes  campaigns/<campaign>/post/                    HyperFrames project (generated, gitignored)
        campaigns/<campaign>/post/snapshots/          stills, with --preview
        campaigns/<campaign>/<output>                 the final MP4

Needs Node 22+, FFmpeg and network for the first `npx hyperframes` install.
Telemetry and update checks are turned off.
"""
import argparse, html, json, math, os, shutil, subprocess, sys
from pathlib import Path

KIT = Path(__file__).resolve().parent
REPO = KIT.parent
HF = os.environ.get("HYPERFRAMES_BIN", "npx --yes hyperframes@0.10.25").split()
ENV = {**os.environ, "DO_NOT_TRACK": "1", "HYPERFRAMES_NO_TELEMETRY": "1", "HYPERFRAMES_NO_UPDATE_CHECK": "1"}

# Area that TikTok, Reels and Shorts all leave clear on 1080x1920 (HyperFrames' outside_safe_zone check).
W, H = 1080, 1920
SAFE_LEFT, SAFE_RIGHT, SAFE_TOP, SAFE_BOTTOM = 120, 888, 288, 1248

EQ_PRESETS = {
    # A word recorded indoors on a phone, dropped into bright outdoor AI audio (Justin's word bank).
    "indoor-to-outdoor": [
        {"type": "highpass", "id": "hp", "label": "Remove room rumble", "params": {"frequency": 90}},
        {"type": "lowshelf", "id": "ls", "label": "Less boom (indoor source)", "params": {"frequency": 200, "gain": -4}},
        {"type": "peaking", "id": "pk", "label": "Presence", "params": {"frequency": 2000, "gain": 5, "q": 0.7}},
    ],
    "none": [],
}


def attr_json(obj):
    return html.escape(json.dumps(obj, separators=(",", ":")), quote=True)


def probe_duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def probe_size(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                          "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True).stdout
    w, h = out.strip().split(",")
    return int(w), int(h)


def hf(args, cwd, capture=False):
    cmd = HF + args
    if capture:
        return subprocess.run(cmd, cwd=cwd, env=ENV, capture_output=True, text=True)
    return subprocess.run(cmd, cwd=cwd, env=ENV)


def build_project(c, cfg):
    brand_dir = REPO / "clients" / cfg["client_slug"] / "brand"
    brand = json.loads((brand_dir / "brand.json").read_text())
    src = (c / cfg["source"]).resolve()
    if probe_size(src) != (W, H):
        sys.exit(f"{src.name} is {probe_size(src)}, post-kit expects {W}x{H} (finalize the draft first)")
    duration = math.floor(probe_duration(src) * 100) / 100

    proj = c / "post"
    assets = proj / "assets"
    if assets.exists():
        shutil.rmtree(assets)
    (assets / "fonts").mkdir(parents=True)
    (assets / "words").mkdir()
    os.symlink(os.path.relpath(src, assets), assets / "source.mp4")
    font = brand["font"]
    shutil.copy(brand_dir / font["file"], assets / "fonts" / Path(font["file"]).name)

    clips, tweens = [], []

    # Source video with its own sound; a volume lane mutes each word being replaced.
    fixes = sorted(cfg.get("word_fixes", []), key=lambda f: f["at"])
    points = [{"t": 0, "v": 1}]
    for f in fixes:
        a, b, cc, d = f["mute"]  # full until a, silent from b to cc, full again at d
        points += [{"t": a, "v": 1}, {"t": b, "v": 0}, {"t": cc, "v": 0}, {"t": d, "v": 1}]
    lane = {"version": 1, "lanes": [{"target": "volume", "points": points}]}
    clips.append(f'''      <video id="source" class="clip" src="assets/source.mp4" playsinline data-has-audio="true"
        data-start="0" data-duration="{duration}" data-track-index="0" data-volume="1"
        data-automation="{attr_json(lane)}"
        style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover"></video>''')

    # Word fixes: the person's real recording of the word, EQ'd and level-matched.
    for i, f in enumerate(fixes):
        clip_src = REPO / f["clip"]
        name = f"{i + 1:02d}-{clip_src.name}"
        shutil.copy(clip_src, assets / "words" / name)
        clip_in = f.get("clip_in", 0)
        clip_len = round(f.get("clip_out", probe_duration(clip_src)) - clip_in, 3)
        gain = f.get("gain_db", 0)
        nodes = [dict(n) for n in EQ_PRESETS[f.get("eq", "none")]] if isinstance(f.get("eq", "none"), str) else f["eq"]
        first_gain = gain[0][1] if isinstance(gain, list) else gain
        nodes.append({"type": "gain", "id": "g", "label": "Level match", "params": {"gain": first_gain}})
        chain = {"version": 1, "nodes": nodes}
        auto = ""
        if isinstance(gain, list):
            glane = {"version": 1, "lanes": [{"target": "fx.g.gain", "points": [{"t": t, "v": v} for t, v in gain]}]}
            auto = f'\n        data-automation="{attr_json(glane)}"'
        clips.append(f'''      <!-- {html.escape(f["word"])}: {html.escape(f.get("why", ""))} -->
      <audio id="fix-{i + 1}" src="assets/words/{name}" data-start="{f["at"]}" data-duration="{clip_len}"
        data-media-start="{clip_in}" data-track-index="1" data-volume="{f.get("volume", 1)}"
        data-fade-in="{f.get("fade_in", 0.03)}" data-fade-out="{f.get("fade_out", 0.05)}"{auto}
        data-fx-chain="{attr_json(chain)}"></audio>''')

    # Hook: on screen from frame 0 (it is the thumbnail), fades out before `end`.
    hook = cfg.get("hook")
    if hook:
        end = hook.get("end", duration)
        lines = "\n".join(f'        <span class="line">{html.escape(t)}</span>' for t in hook["lines"])
        clips.append(f'''      <div id="hook" class="clip" data-start="0" data-duration="{end}" data-track-index="2" data-track-kind="graphics">
{lines}
      </div>''')
        if end < duration:
            tweens.append(f'      tl.fromTo("#hook .line", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.33, ease: "power2.in" }}, {end - 0.36:.2f});')

    # End line: company, license number (where the state requires it in ads) and phone, from `start` to the end.
    endl = cfg.get("end_line")
    if endl:
        start = endl["start"]
        if not 0 <= start < duration - 1:
            sys.exit(f"end_line.start {start} must leave at least 1s before the clip ends ({duration}s)")
        lines = "\n".join(f'        <span class="line">{html.escape(t)}</span>' for t in endl["lines"])
        clips.append(f'''      <div id="end-line" class="clip" data-start="{start}" data-duration="{round(duration - start, 2)}" data-track-index="3" data-track-kind="graphics">
{lines}
      </div>''')
        tweens.append(f'      tl.fromTo("#end-line .line", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power2.out", stagger: 0.08 }}, {start:.2f});')

    font_face = (f'@font-face {{ font-family: "{font["family"]}"; src: url("assets/fonts/{Path(font["file"]).name}") '
                 f'format("woff2"); font-weight: {font.get("weights", "400 800")}; font-style: normal; }}')
    page = (KIT / "template.html").read_text()
    for k, v in {
        "__FONT_FACE__": font_face, "__INK__": brand["ink"], "__PAPER__": brand["paper"],
        "__FONT_FAMILY__": font["family"], "__W__": str(W), "__H__": str(H), "__DURATION__": str(duration),
        "__SAFE_LEFT__": str(SAFE_LEFT), "__SAFE_WIDTH__": str(SAFE_RIGHT - SAFE_LEFT),
        "__HOOK_BOTTOM__": str(H - (hook or {}).get("bottom", SAFE_BOTTOM - 8)),
        "__HOOK_SIZE__": str((hook or {}).get("size", 70)),
        "__END_BOTTOM__": str(H - (endl or {}).get("bottom", SAFE_BOTTOM - 8)),
        "__END_SIZE__": str((endl or {}).get("size", 40)),
        "__CLIPS__": "\n\n".join(clips), "__TWEENS__": "\n".join(tweens),
    }.items():
        page = page.replace(k, v)
    (proj / "index.html").write_text(page)
    return proj, duration


def check(proj):
    r = hf(["check", "--json"], proj, capture=True)
    try:
        report = json.loads(r.stdout)
    except json.JSONDecodeError:
        sys.exit("hyperframes check failed:\n" + r.stdout[-2000:] + r.stderr[-2000:])
    bad = 0
    for part in ("lint", "runtime", "layout", "craft"):
        for f in (report.get(part) or {}).get("findings", []):
            if f["severity"] in ("error", "warning"):
                print(f"  {f['severity']}: {f['code']}: {f['message'][:200]}")
                bad += f["severity"] == "error"
    print("check:", "ok" if report.get("ok") and not bad else "FAILED")
    if bad or not report.get("ok"):
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("campaign")
    ap.add_argument("--preview", action="store_true", help="stills only, no render")
    a = ap.parse_args()
    c = Path(a.campaign).resolve()
    cfg = json.loads((c / "post.json").read_text())
    if "label" in cfg:
        sys.exit('post.json has "label": on-screen labels like "Dramatization" are never placed (Bowtie, 2026-12-08). Remove it.')
    proj, duration = build_project(c, cfg)
    print(f"Built {proj / 'index.html'} ({duration}s)")
    check(proj)
    if a.preview:
        hook_end = (cfg.get("hook") or {}).get("end", duration)
        times = cfg.get("preview_at") or [0, round(hook_end - 0.8, 2), round(min(hook_end + 0.3, duration - 0.1), 2), round(duration - 0.6, 2)]
        if cfg.get("end_line") and not cfg.get("preview_at"):
            times.insert(-1, round(cfg["end_line"]["start"] + 0.6, 2))
        out = proj / "snapshots"
        if hf(["snapshot", "--at", ",".join(str(t) for t in times), "--no-end", "-o", str(out)], proj).returncode:
            sys.exit("snapshot failed")
        print("Stills in", out)
        return
    output = c / cfg["output"]
    if hf(["render", "--fps", str(cfg.get("fps", 24)), "--quality", "delivery", "--crf", str(cfg.get("crf", 18)),
           "-o", str(output)], proj).returncode:
        sys.exit("render failed")
    print("Rendered", output)


if __name__ == "__main__":
    main()
