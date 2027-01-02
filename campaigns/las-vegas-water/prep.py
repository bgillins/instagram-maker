#!/usr/bin/env python3
"""Prepares the lifted film clip for this reel.   python3 campaigns/las-vegas-water/prep.py <original reel .mp4>
Writes assets/clips/film-clip.mp4 (the film picture on black, the original's label blacked out) and
assets/audio/film-sound.wav (its own sound, the rude noise replaced by 0.4 s of the same strings)."""
import pathlib, subprocess, sys
import numpy as np, soundfile as sf
C = pathlib.Path(__file__).resolve().parent
REF, A, B = sys.argv[1], 116 / 30, 263 / 30        # frames 114-115 still carry the original's first caption

subprocess.run(['ffmpeg', '-v', 'error', '-y', '-threads', '2', '-ss', f'{A - .01:.4f}', '-i', REF, '-an', '-vf',
                'scale=1080:1920:flags=lanczos,drawbox=0:0:1080:680:black:fill,drawbox=0:1734:1080:186:black:fill,setpts=N/30/TB',
                '-frames:v', '147', '-r', '30', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
                '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', str(C / 'assets/clips/film-clip.mp4')], check=True)

x, sr = sf.read(C / 'assets/audio/original-reel-sound.wav')
a, b, src, fade = 7.47, 7.97, 5.37, .055            # noise 7.535-7.91; quiet strings from 5.37 on, 1.5 dB up
i = lambda t: int(round(t * sr))
n, f = i(b) - i(a), i(fade)
patch = x[i(src):i(src) + n] * 10 ** (1.5 / 20)
env = np.ones(n); r = np.sin(np.linspace(0, np.pi / 2, f)); env[:f] = r; env[-f:] = r[::-1]
inv = np.zeros(n); inv[:f] = r[::-1]; inv[-f:] = r
x[i(a):i(b)] = x[i(a):i(b)] * inv[:, None] + patch * env[:, None]
sf.write(C / 'assets/audio/film-sound.wav', x[i(A):], sr)

# two drips from the generated kitchen clip for the end card, the refrigerator hum filtered out
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.80', '-t', '1.6', '-i', str(C / 'assets/clips/wiping-r1-take1.mp4'), '-vn', '-af',
                'highpass=f=900,highpass=f=900,volume=12dB,afade=t=in:d=0.05,afade=t=out:st=1.3:d=0.3', '-ar', '48000', '-ac', '2',
                str(C / 'assets/audio/drips.wav')], check=True)
