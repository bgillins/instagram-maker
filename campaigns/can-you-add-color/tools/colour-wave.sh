#!/bin/bash
# Black and white until the slap, then colour floods out from his hand. Run from the campaign folder:  bash tools/colour-wave.sh
# 24 fps, 244 frames (10.17 s). Palm lands on frame 120 (5.00 s), colour starts on frame 126 (5.25 s) and fills the picture 10 frames later.
# The hand rests from 5.00 to 5.67 s: that piece is stretched by 4 frames so the clip is as long as the original.
set -e
IN=assets/clips/r2-take1.mp4; OUT=assets/clips/colour-wave.mp4
U='clip((N-125)/10,0,1)'                                                   # 0 before the slap, 1 when colour has reached the corners
EDGE="(15+230*pow($U,1.15)+8*sin(X/11+1.3*sin(Y/17))+6*sin(Y/9+X/23)-hypot(X-110,Y-156))"   # quarter size: distance behind the front, from his palm
BW="colorchannelmixer=.45:.40:.15:0:.45:.40:.15:0:.45:.40:.15:0,curves=all='0/0 .25/.15 .55/.50 .82/.90 1/1'"
COL="vibrance=intensity=0.42,huesaturation=colors=c+g:saturation=.12:strength=1,huesaturation=colors=r+m:hue=14:saturation=-.34:strength=1.5,huesaturation=colors=b:saturation=-.45:strength=1,curves=all='0/0 .25/.235 .6/.63 1/1'"   # rich stone, natural skin, charcoal pants
ffmpeg -v error -y -threads 2 -i $IN -an -filter_complex "
[0:v]split=3[x][y][z];[x]trim=end_frame=120,setpts=PTS-STARTPTS[a];
[y]trim=start_frame=120:end_frame=136,setpts=(PTS-STARTPTS)*1.25,fps=24,trim=end_frame=20[b];
[z]trim=start_frame=136,setpts=PTS-STARTPTS[c];
[a][b][c]concat=n=3:v=1,format=gbrp,settb=1/24,setpts=N,split=3[g][h][i];
[g]$BW[bw];[h]$COL[col];[i]$COL,curves=all='0/.04 .5/.66 1/1'[lit];
color=black:s=180x320:r=24:d=10.1667,format=gray,settb=1/24,setpts=N,split[m][n];
[m]geq=lum='if(gt($U,0),255*clip($EDGE/22,0,1),0)',scale=720:1280:flags=bicubic,format=gbrp[mask];
[n]geq=lum='if(gt($U,0),235*(1-.75*$U)*exp(-pow(($EDGE-14)/13,2)),0)',scale=720:1280:flags=bicubic,format=gbrp[rim];
[col][lit][rim]maskedmerge[c2];[bw][c2][mask]maskedmerge,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" \
 -map "[v]" -frames:v 244 -r 24 -c:v libx264 -crf 11 -preset veryfast -color_primaries bt709 -color_trc bt709 -colorspace bt709 $OUT
