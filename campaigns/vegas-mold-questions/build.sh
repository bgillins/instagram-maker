#!/bin/bash
# Full build. ./build.sh 1  or  ./build.sh 2  (needs g++, ffmpeg with x264, python3 + Pillow, numpy, scipy)
set -eo pipefail; cd "$(dirname "$0")"; N=$1; ID=$(python3 -c "import json,sys;print(json.load(open('spec.json'))['videos'][int(sys.argv[1])-1]['id'])" "$N")
[ -d build/raw ] || python3 tools/prep.py; [ -f build/v$N/shots.txt ] || python3 tools/overlay.py; [ -f build/v$N/mix.wav ] || python3 tools/mix.py "$N"
[ build/render -nt engine/render.cpp ] || g++ -O3 -march=native -ffast-math -mrecip=none -fno-finite-math-only -std=c++17 -w -o build/render engine/render.cpp -lpthread
build/render . "$N" | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -i build/v$N/mix.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 18 -maxrate 12M -bufsize 24M -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -shortest -movflags +faststart "build/$ID.mp4"
mv "build/$ID.mp4" "out/$ID.mp4"; echo "done $ID"
