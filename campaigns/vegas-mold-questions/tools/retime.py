"""Stretch or squeeze each shot of an AI clip so its cuts land on our timeline.
Usage: retime.py <in.mp4> <out.mp4> <clip cuts, e.g. 0,8.67,...,23> <timeline cuts, same count>"""
import subprocess, sys
i, o, a, b = sys.argv[1:5]; a = [float(x) for x in a.split(",")]; b = [float(x) for x in b.split(",")]; assert len(a) == len(b)
f = []
for k in range(len(a)-1):
    r = (b[k+1]-b[k])/(a[k+1]-a[k]); print(f"shot {k+1}: speed x{1/r:.2f}"); mi = f",minterpolate=fps=30:mi_mode=blend" if r > 1.15 else ",fps=30"
    f.append(f"[0:v]trim={a[k]}:{a[k+1]},setpts=(PTS-STARTPTS)*{r:.5f}{mi},tpad=stop_mode=clone:stop_duration=0.3,trim=duration={b[k+1]-b[k]:.4f},setpts=PTS-STARTPTS[s{k}]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", i, "-filter_complex", ";".join(f)+";"+"".join(f"[s{k}]" for k in range(len(a)-1))+f"concat=n={len(a)-1}:v=1:a=0[v]", "-map", "[v]", "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", o], check=True)
