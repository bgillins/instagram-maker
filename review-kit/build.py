#!/usr/bin/env python3
"""Assemble a client review page for one campaign.

Usage:  python3 review-kit/build.py campaigns/<campaign>

Reads   campaigns/<campaign>/review.json   (page config, see CLAUDE.md; optional "review_width": 720
                                            puts smaller copies of the videos on the page,
                                            "review_suffix": ".muse" uses out/<id>.muse.mp4)
        campaigns/<campaign>/out/<id>.mp4  (one per video in review.json)
Writes  campaigns/<campaign>/review-dist/  index.html, review.json, <id>.mp4, <id>.jpg
Then publish review-dist/ with the artifacts publish_files tool (see CLAUDE.md).
"""
import json, shutil, subprocess, sys
from pathlib import Path

KIT = Path(__file__).resolve().parent


def main(campaign):
    c = Path(campaign).resolve()
    cfg = json.loads((c / "review.json").read_text())
    dist = c / "review-dist"
    dist.mkdir(exist_ok=True)
    shutil.copy(KIT / "template.html", dist / "index.html")
    shutil.copy(c / "review.json", dist / "review.json")
    missing = []
    for v in cfg["videos"]:
        src = c / "out" / f"{v['id']}{cfg.get('review_suffix', '')}.mp4"
        if not src.exists():
            missing.append(src.name); continue
        if cfg.get("review_width"):  # lighter copies for the page (limits: 32 MB a file, 256 MB in all); out/ keeps the full-size files
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", f"scale={cfg['review_width']}:-2",
                            "-c:v", "libx264", "-crf", "25", "-maxrate", "1050k", "-bufsize", "2100k", "-preset", "medium", "-threads", "2", "-pix_fmt", "yuv420p", "-c:a", "copy",
                            "-movflags", "+faststart", str(dist / f"{v['id']}.mp4")], check=True)
        else:
            shutil.copy(src, dist / f"{v['id']}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(v.get("poster_at", 1.6)), "-i", str(src),
                        "-frames:v", "1", "-vf", "scale=540:-1", "-q:v", "4", str(dist / f"{v['id']}.jpg")], check=True)
    if missing:
        sys.exit("Missing videos: " + ", ".join(missing))
    files = sorted(p.name for p in dist.iterdir())
    print(f"Built {dist} ({len(files)} files):")
    for f in files:
        print("  ", f, f"{(dist / f).stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
