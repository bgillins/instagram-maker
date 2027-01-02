#!/usr/bin/env python3
"""Two small things tools/reel.py has no option for. Needs numpy.   python build_extras.py [path to aboreto-latin-400-normal.woff2]
1. assets/audio/tail.wav: the last drone of the original ringing out under the end card (the original stops dead at 6.92 s).
   The original sound itself is not touched.
2. puts the title font (Aboreto, SIL Open Font License, npm package @fontsource/aboreto) into spec.json, if its path is given
"""
import base64, json, pathlib, re, sys, wave
import numpy as np
C = pathlib.Path(__file__).resolve().parent
w = wave.open(str(C / 'assets/audio/ref.wav')); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).astype(float) / 32768
CUT, LEN = 166 / 24, 1.8                                     # last frame of the picture, length of the end card
x = x[:int(CUT * sr)]
src = x[-int(1.2 * sr):] * np.linspace(0, 1, int(1.2 * sr))[:, None] ** .5
t = np.arange(int(2.2 * sr)) / sr
rng = np.random.default_rng(4)
tail = []
for c in range(x.shape[1]):
    ir = rng.normal(0, 1, len(t)) * np.exp(-t / .42)          # a big dark room
    k = np.exp(-np.arange(400) / 26.); ir = np.convolve(ir, k / k.sum())[:len(t)]
    n = len(src) + len(ir)
    y = np.fft.irfft(np.fft.rfft(src[:, c], n) * np.fft.rfft(ir, n), n)
    tail.append(y[len(src):len(src) + int(LEN * sr)])
tail = np.stack(tail, 1)
rms = lambda a: np.sqrt((a ** 2).mean())
tail *= .62 * rms(x[-int(.25 * sr):]) / rms(tail[:int(.12 * sr)])
tail *= np.clip((LEN - np.arange(len(tail)) / sr) / .5, 0, 1)[:, None]
o = wave.open(str(C / 'assets/audio/tail.wav'), 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr)
o.writeframes((np.clip(tail if tail.shape[1] == 2 else np.repeat(tail, 2, 1), -1, 1) * 32767).astype(np.int16).tobytes()); o.close()
print('tail', round(len(tail) / sr, 2), 's')
if len(sys.argv) > 1:
    b = base64.b64encode(pathlib.Path(sys.argv[1]).read_bytes()).decode()
    s = (C / 'spec.json').read_text()
    (C / 'spec.json').write_text(re.sub(r'base64,[^)]*\)', lambda m: f'base64,{b})', s, count=1)); json.loads((C / 'spec.json').read_text())
    print('font in spec.json')
