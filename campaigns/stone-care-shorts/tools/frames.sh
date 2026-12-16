#!/bin/sh
# Extract 30 fps frames from every clip in assets/clips/ into build/frames/<clip>/ (render.js reads these).
cd "$(dirname "$0")/.." || exit 1
for f in assets/clips/*.mp4; do
  c=$(basename "$f" .mp4)
  [ -d "build/frames/$c" ] && continue
  mkdir -p "build/frames/$c" && ffmpeg -v error -i "$f" -vf fps=30,scale=1080:1920 -q:v 3 "build/frames/$c/%04d.jpg" && echo "frames: $c"
done
