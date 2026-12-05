# "Forget your headphones" meme (real footage)

Remake of a trending format: the hook "What do you listen to when you forget your headphones?" plays over the work, then it cuts to "ME:" and the saw noise.

- Final: `out/headphones.mp4`, 1080x1920, 30fps, 8.8s.
- Footage: the real iPhone clip IMG_3238.MOV (4K HLG, 20s) from the shared iCloud album "Oct 27, 2026". No AI footage, so no Dramatization label is needed.
- Audio: the reference video's own audio, unchanged. The cut at 6.5s matches the reference cut, where the saw gets loud.
- Edit: tone-mapped HLG to SDR. Shot 1 is source 7.2–13.7s, cropped to cut out the curtain, with a 10% push-in. Shot 2 is source 13.0–15.3s, a 1.5x punch-in on the hands and the blade.
- Text: HyperFrames composition in `hyperframes/` (Anton font, GSAP pop-ins, inside the platform safe areas).

## Rebuild

```bash
SRC=IMG_3238.MOV
TM="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
ffmpeg -ss 7.2 -t 6.5 -i $SRC -an -vf "$TM,crop=1215:2160:30:250,scale=1080:1920:flags=lanczos,fps=30,zoompan=z='1+0.10*on/195':x='iw/2-(iw/zoom/2)':y='ih*0.55-(ih/zoom*0.55)':d=1:s=1080x1920:fps=30" -crf 16 hyperframes/assets/shot1.mp4
ffmpeg -ss 13.0 -t 2.3 -i $SRC -an -vf "$TM,crop=720:1280:530:650,scale=1080:1920:flags=lanczos,fps=30" -crf 16 hyperframes/assets/shot2.mp4
ffmpeg -i reference.mp4 -vn -c:a pcm_s16le hyperframes/assets/ref-audio.wav
cd hyperframes && npx hyperframes check && npx hyperframes render -o ../out/headphones.mp4
```

## Before posting
- Confirm which client this is for and add its end card or license line if the state requires one.
- The audio comes from someone else's video. Use the platform's original sound (Remix / "Use audio") when posting so the audio is credited and licensed, instead of uploading it baked in.
