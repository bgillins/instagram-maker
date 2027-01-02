"""The original music stops dead at 9.74 s. This lets its last chord ring out under the end card:
a 3-second room echo of the last second, joined at the same loudness.
python3 ring-out.py original.wav music-with-ring-out.wav   (needs numpy and scipy)"""
import sys
import numpy as np
import scipy.io.wavfile as wf
import scipy.signal as sg

STOP, LAST, TOTAL = 9.735, 1.3, 12.2  # where the music stops, how much of it feeds the echo, final length (s)
sr, x = wf.read(sys.argv[1])
x = x.astype(float) / 32768
n = int(STOP * sr)
x = x[:n]
rng = np.random.default_rng(7)
t = np.arange(int(3.2 * sr)) / sr
env = 10 ** (-3 * t / 6)                                     # falls 60 dB in 6 s
env[:int(.02 * sr)] *= np.linspace(0, 1, int(.02 * sr))
ir = rng.standard_normal((len(t), 2)) * env[:, None]
ir = sg.sosfilt(sg.butter(2, [90, 5200], 'bandpass', fs=sr, output='sos'), ir, axis=0)
m = int(LAST * sr)
send = x[n - m:] * np.clip(np.linspace(0, 2.2, m), 0, 1)[:, None]   # the echo builds up slowly, unheard
wet = np.stack([sg.fftconvolve(send[:, c], ir[:, c]) for c in (0, 1)], 1)
rms = lambda a: np.sqrt((a ** 2).mean())
k = int(.25 * sr)
wet *= rms(x[n - k:]) * .9 / rms(wet[m:m + k])                      # same loudness at the join
out = np.zeros((int(TOTAL * sr), 2))
f = int(.07 * sr)
dry = x.copy()
dry[-f:] *= np.cos(np.linspace(0, np.pi / 2, f))[:, None] ** 2
out[:n] = dry
ramp = np.clip(np.linspace(0, 1, m) - .55, 0, .45) / .45 * .35
ramp[-f:] = .35 + .65 * np.sin(np.linspace(0, np.pi / 2, f)) ** 2
w = wet[:len(out) - (n - m)].copy()
w[:m] *= ramp[:, None]
out[n - m:n - m + len(w)] += w
e = int(.5 * sr)
out[-e:] *= np.linspace(1, 0, e)[:, None] ** 1.5
out *= min(1, .97 / np.abs(out).max())
wf.write(sys.argv[2], sr, (out * 32767).astype(np.int16))
