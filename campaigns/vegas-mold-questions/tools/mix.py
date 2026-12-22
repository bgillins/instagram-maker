"""Narration + sound effects -> build/v<N>/mix.wav at -14 LUFS.  Usage: mix.py 1|2"""
import json, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent; n = sys.argv[1]; J = json.load(open(R/f"build/v{n}/shots.json")); Q = {s["id"]: s for s in J["seq"]}; T = J["total"]/J["fps"]; X = R/"assets/sfx"; inp, fl, v, fx = [], [], [], []
def add(p, at, vol, dur=None, loop=False, fi=.05, fo=.15, voice=False):
    i = len(fl); inp.extend((["-stream_loop", "-1"] if loop else [])+(["-t", f"{dur:.3f}"] if dur else [])+["-i", str(p)]); s = f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol}"
    if not voice: s += f",afade=t=in:d={fi}"+(f",afade=t=out:st={max(0, dur-fo):.3f}:d={fo}" if dur else "")
    fl.append(s+f",adelay={int(max(0, at)*1000)}:all=1[a{i}]"); (v if voice else fx).append(f"[a{i}]")
def on(k, f, vol, off=0, tail=0, **kw): add(X/f"{f}.mp3", Q[k]["t0"]+off, vol, Q[k]["t1"]-Q[k]["t0"]-off+tail, True, **kw)
for s in J["seq"]: add(R/f"assets/vo/{s['vo']}.mp3", s["vo_at"], 1, voice=True)
add(X/"bed.mp3", 0, .26, T, True, .4, 1.6)
if n == "1":
    on("desert", "desert", .42, tail=.9, fo=.6); add(X/"wallbreak.mp3", Q["wall"]["t0"]-.15, .8); on("wall", "drip", .6, off=1.5); add(X/"whoosh.mp3", Q["xray"]["t0"], .45); on("slab", "trickle", .6); on("ac", "drip", .8); on("cooler", "drip", .7); on("cooler", "desert", .22); on("monsoon", "rain", .75, fo=.1); on("split", "drip", .5); on("split", "desert", .18); add(X/"whoosh.mp3", Q["paper"]["t0"]-.05, .3); on("dry", "fan", .30, tail=.8, fo=.7)
else:
    add(X/"boxes.mp3", .1, .8); add(X/"dive.mp3", Q["dive"]["t0"]-.1, .7); on("stachy", "drip", .4)
    for i in range(1): add(X/"whoosh.mp3", Q["three"]["t0"]-.05, .35); add(X/"whoosh.mp3", Q["merge"]["t0"]+1.0, .4)
    on("ask", "trickle", .35, off=1.6, fi=.6); add(X/"tape.mp3", Q["ask"]["t0"]+3.5, .7); add(X/"tape.mp3", Q["size"]["t0"]+.25, .3); add(X/"roller.mp3", Q["paint"]["t0"], .7, 1.6)
fc = ";".join(fl)+f";{''.join(v)}amix={len(v)}:normalize=0,asplit=2[vo][key];{''.join(fx)}amix={len(fx)}:normalize=0[fx];[fx][key]sidechaincompress=threshold=.03:ratio=3.5:attack=20:release=350[fd];[vo][fd]amix=2:normalize=0,apad,atrim=0:{T:.3f},loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", fc, "-map", "[o]", "-c:a", "pcm_s16le", str(R/f"build/v{n}/mix.wav")], check=True); print("mix", n, round(T, 2), "s")
