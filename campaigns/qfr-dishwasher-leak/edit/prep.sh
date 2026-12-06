#!/usr/bin/env bash
# Builds the graded holds (stills) and snaps (sped-up moves) for the rough cut.
# Usage: bash prep.sh   (run from anywhere; needs ffmpeg and the quality1stresportation repo next to this one)
set -euo pipefail
cd "$(dirname "$0")"
C=../assets/clips
P=${QF_REPO:-/home/user/quality1stresportation}/public
mkdir -p media
# 90s spy-thriller grade: teal shadows, amber highlights, punchy contrast, light vignette.
G="colorbalance=rs=-0.06:gs=0.0:bs=0.08:rh=0.08:gh=0.03:bh=-0.07,eq=contrast=1.14:saturation=1.12:gamma=0.96,vignette=PI/5"
FIT="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"

hold_clip() { # name clip time
  ffmpeg -v error -y -ss "$3" -i "$C/$2" -frames:v 1 -vf "$FIT,$G" "media/$1.jpg"; }
hold_photo() { # name path
  ffmpeg -v error -y -i "$P/$2" -frames:v 1 -vf "$FIT,$G" "media/$1.jpg"; }
snap() { # name clip from to out_seconds
  local k; k=$(python3 -c "print(($4-$3)/$5)")
  ffmpeg -v error -y -ss "$3" -t "$(python3 -c "print($4-$3)")" -i "$C/$2" -an \
    -vf "setpts=(PTS-STARTPTS)/$k,$FIT,$G,fps=12,fps=30" -t "$5" -c:v libx264 -pix_fmt yuv420p -crf 16 "media/$1.mp4"; }

M2=clip02-moisture-map-containment.mp4
hold_clip  h01-hand     $M2 1.0
snap       s01-setdown  $M2 1.0 3.0 0.4
hold_clip  h02-meter    $M2 3.1
snap       s02-wake     $M2 3.1 5.0 0.67
hold_photo h03-thermal  media/newsletter/2026-11/dishwasher-thermal.webp
snap       s03-scan     $M2 5.0 9.0 1.0
hold_clip  h04-scan     $M2 8.6
snap       s04-plastic  $M2 9.0 12.2 0.3
hold_photo h05-contain  media/newsletter/2026-11/dishwasher-containment.webp
hold_photo h06-counters media/newsletter/2026-11/dishwasher-counter-supports.webp
hold_photo h07-dry      media/newsletter/2026-11/dishwasher-air-scrubber.webp
cp "$P/logo.png" media/logo.png
# Reference track, first 12s, for timing review only (not for publishing).
REF=${REF_VIDEO:-}
if [ -n "$REF" ]; then ffmpeg -v error -y -t 12 -i "$REF" -vn -af "afade=t=out:st=10.6:d=1.4" -c:a aac -b:a 192k media/ref-track.m4a; fi
echo "prep done"; ls media
