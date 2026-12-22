"""Best take of every scene -> one caption-free video on our timeline (then run dress.py on it).
Usage: bestof.py <video#> <takes.json> <out.mp4>
takes.json: [["desert,wall", "muse.mp4", 0, 8.667], ["slab", "wan.mp4", 12.625, 15.0], ...]  scenes, file, in, out (seconds in that file; the speed is fitted)"""
import json, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent; n, tk, out = sys.argv[1:4]; J = json.load(open(R/f"build/v{n}/shots.json")); T = json.load(open(tk)); B = pathlib.Path(tk).parent
Q = {s["id"]: s for s in J["seq"]}; assert [k for t in T for k in t[0].split(",")] == [s["id"] for s in J["seq"]], "takes must cover every scene once, in order"
inp, fl = [], []
for i, (k, f, a, b) in enumerate(T):
    N = sum(Q[x]["frames"] for x in k.split(",")); r = N/30/(b-a); print(f"{k:28s} {f:14s} speed x{1/r:.2f}"); inp += ["-i", str(B/f)]
    fl.append(f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{r:.6f},fps=30,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=0.5,trim=end_frame={N},setpts=PTS-STARTPTS[s{i}]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fl)+";"+"".join(f"[s{i}]" for i in range(len(T)))+f"concat=n={len(T)}:v=1:a=0[v]", "-map", "[v]", "-c:v", "libx264", "-crf", "10", "-preset", "veryfast", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], check=True)
