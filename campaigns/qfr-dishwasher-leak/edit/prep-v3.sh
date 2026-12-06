#!/usr/bin/env bash
# Rough cut v3: speed-ramped segments from the MAGI-2 motion clips, plus real-photo holds and audio.
# Each ramped segment starts fast and eases into a near-freeze ("quick move, then pause").
# Usage: bash prep-v3.sh
set -euo pipefail
cd "$(dirname "$0")"
C=../assets/clips
P=${QF_REPO:-/home/user/quality1stresportation}/public
mkdir -p media
G="colorbalance=rs=-0.06:gs=0.0:bs=0.08:rh=0.08:gh=0.03:bh=-0.07,eq=contrast=1.14:saturation=1.12:gamma=0.96,vignette=PI/5"
FIT="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"

ramp() { # name clip from to out_seconds [grade=1]
  local L; L=$(python3 -c "print($4-$3)")
  local g="$G"; [ "${6:-1}" = "0" ] && g="null"
  ffmpeg -v error -y -ss "$3" -t "$L" -i "$C/$2" -an \
    -vf "setpts='$5*(1-sqrt(1-min(T/$L\,1)))/TB',fps=30,$FIT,$g" -t "$5" \
    -c:v libx264 -pix_fmt yuv420p -crf 17 -g 15 "media/$1.mp4"; }
lin() { # name clip from to out_seconds [grade=1]
  local L; L=$(python3 -c "print($4-$3)")
  local g="$G"; [ "${6:-1}" = "0" ] && g="null"
  ffmpeg -v error -y -ss "$3" -t "$L" -i "$C/$2" -an \
    -vf "setpts=(PTS-STARTPTS)*$5/$L,fps=30,$FIT,$g" -t "$5" \
    -c:v libx264 -pix_fmt yuv420p -crf 17 -g 15 "media/$1.mp4"; }
hold_photo() { ffmpeg -v error -y -i "$P/$2" -frames:v 1 -vf "$FIT,$G" "media/$1.jpg"; }

ramp v01-kitchen  m01-kitchen-to-meter.mp4 0.0  8.0  2.0
ramp v02-pickup   m02-meter-to-door.mp4    0.0  2.95 1.0
ramp v03-door     m02-meter-to-door.mp4    3.1  8.0  2.0
ramp v04-aim      m04-spy-shot.mp4         0.0  1.9  1.0 0
lin  v05-shot     m04-spy-shot.mp4         1.9  2.9  1.0 0
lin  v06-whip     m04-spy-shot.mp4         3.9  5.0  0.5 0
ramp v07-tape     m05-tape-to-wall.mp4     0.0  5.0  1.5
ramp v08-wall     m05-tape-to-wall.mp4     5.1  10.0 1.5
ramp v09-knife    m06-knife-to-zipper.mp4  0.0  4.05 2.0
ramp v10-zipper   m06-knife-to-zipper.mp4  4.12 7.95 1.5
ramp v11-zipwall  m06-knife-to-zipper.mp4  8.05 12.0 1.0
hold_photo h07-dry      media/newsletter/2026-11/dishwasher-air-scrubber.webp
hold_photo h06-counters media/newsletter/2026-11/dishwasher-counter-supports.webp
cp "$P/logo.png" media/logo.png
# Audio bed: original generated track + shot and whoosh effects, mixed to one file.
ffmpeg -v error -y -i ../assets/music/spy-theme-original.mp3 -i ../assets/sfx/suppressed-shot.mp3 -i ../assets/sfx/whoosh.mp3 \
  -filter_complex "[0]volume=0.8,afade=t=out:st=18.6:d=0.9[m];[1]adelay=6080:all=1,volume=1.4[s];[2]adelay=6950:all=1[w];[m][s][w]amix=3:normalize=0,atrim=0:19.5[o]" \
  -map "[o]" -c:a aac -b:a 192k media/v3-audio.m4a
echo "prep v3 done"; ls media
