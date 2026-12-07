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

# Output lengths follow the hits in the reference track (cuts at 1.87, 3.12, 4.42, 5.21, 6.47, 7.28, 8.32, 9.77, 11.64, 13.0, 14.19, 15.29, 16.42s).
ramp v01-kitchen  m01-kitchen-to-meter.mp4 0.0  8.0  1.87
ramp v02-pickup   m02-meter-to-door.mp4    0.0  2.95 1.25
ramp v03-door     m02-meter-to-door.mp4    3.1  8.0  1.3
ramp v04-aim      m04-spy-shot.mp4         0.0  1.95 0.79 0
lin  v05-shot     m04-spy-shot.mp4         1.95 3.2  1.26 0
lin  v06-whip     m04-spy-shot.mp4         3.6  5.0  0.81 0
ramp v07-tape     m05-tape-to-wall.mp4     0.0  5.0  1.04
ramp v08-wall     m05-tape-to-wall.mp4     5.1  10.0 1.45
ramp v09-knife    m06-knife-to-zipper.mp4  0.0  4.05 1.87
ramp v10-zipper   m06-knife-to-zipper.mp4  4.12 7.95 1.36
ramp v11-zipwall  m06-knife-to-zipper.mp4  8.05 12.0 1.19
ramp v12-pullout  m09-pull-out.mp4         0.0  5.95 2.23
ramp v13-freed    m09-pull-out.mp4         6.05 8.0  0.77
# Ending (v7+): launcher blast (m12) and green air movers (m13). m12 cuts at 2.0 and 4.0, fires at 2.62; m13 cuts at 4.0.
ramp v14-aim      m12-launcher-blast.mp4   0.0  1.95 1.05
lin  v14b-sight   m12-launcher-blast.mp4   2.02 2.62 0.56
lin  v15-blast    m12-launcher-blast.mp4   2.62 3.98 0.8
# Reveal is punched in from the top so the blue machine at the bottom of the real photo stays out of frame.
ffmpeg -v error -y -ss 4.04 -t 2.06 -i "$C/m12-launcher-blast.mp4" -an \
  -vf "setpts=(PTS-STARTPTS)*0.8/2.06,fps=30,scale=1382:2458,crop=1080:1920:151:0,$G" -t 0.8 \
  -c:v libx264 -pix_fmt yuv420p -crf 17 -g 15 media/v15b-reveal.mp4
ramp v16-setdown  m13-air-movers.mp4       0.0  3.95 1.59
ramp v17-drying   m13-air-movers.mp4       4.05 8.05 1.49
hold_photo h07-dry      media/newsletter/2026-11/dishwasher-air-scrubber.webp
hold_photo h06-counters media/newsletter/2026-11/dishwasher-counter-supports.webp
cp "$P/logo.png" media/logo.png
# Audio bed. REVIEW ONLY: the reference reel's own track (copyrighted) with shot + whoosh effects.
# Set REF_VIDEO to the reference reel. Without it, falls back to the original generated track.
REF=${REF_VIDEO:-}
if [ -n "$REF" ]; then MUSIC="$REF"; else MUSIC=../assets/music/spy-theme-original.mp3; fi
ffmpeg -v error -y -i "$MUSIC" -i ../assets/sfx/suppressed-shot.mp3 -i ../assets/sfx/whoosh.mp3 -i ../assets/sfx/air-blast.mp3 \
  -filter_complex "[0:a]atrim=0:26.1,volume=0.9,afade=t=out:st=25.2:d=0.9[m];[1]adelay=5210:all=1,volume=1.4[s];[2]adelay=6400:all=1[w];[3]adelay=18800:all=1,volume=1.3[b];[m][s][w][b]amix=4:normalize=0,atrim=0:26.1[o]" \
  -map "[o]" -c:a aac -b:a 192k media/v3-audio.m4a
echo "prep v3 done"; ls media

# Intro audio for the case-file opening (3.6s): folder slide, teletype under the typed lines, stamp, menu confirm.
ffmpeg -v error -y -i ../assets/sfx/folder-slide.mp3 -i ../assets/sfx/teletype.mp3 -i ../assets/sfx/stamp.mp3 -i ../assets/sfx/menu-confirm.mp3 \
  -filter_complex "[0]volume=0.9[a];[1]atrim=0:1.5,afade=t=out:st=1.42:d=0.08,adelay=500:all=1,volume=0.8[b];[2]adelay=2100:all=1,volume=1.5[c];[3]adelay=3300:all=1[d];[a][b][c][d]amix=4:normalize=0,apad,atrim=0:3.6[o]" \
  -map "[o]" -c:a aac -b:a 192k media/intro-audio.m4a

# Short intro audio (1.2s): stamp, then menu confirm on the punch-in.
ffmpeg -v error -y -i ../assets/sfx/folder-slide.mp3 -i ../assets/sfx/stamp.mp3 -i ../assets/sfx/menu-confirm.mp3 \
  -filter_complex "[0]atrim=0:0.3,volume=0.7[a];[1]adelay=300:all=1,volume=1.5[c];[2]adelay=850:all=1[d];[a][c][d]amix=3:normalize=0,apad,atrim=0:1.2[o]" \
  -map "[o]" -c:a aac -b:a 192k media/intro-audio-short.m4a
