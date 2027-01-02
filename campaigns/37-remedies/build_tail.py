#!/usr/bin/env python3
"""One small thing tools/reel.py has no option for. Needs numpy.   python build_tail.py
assets/audio/tail.wav: the last second of the original sound ringing out softly under the end card (the song stops at 7.15 s in the original).
   The original sound itself is not touched.
"""
import pathlib, wave
import numpy as np
C = pathlib.Path(__file__).resolve().parent
w = wave.open(str(C / 'assets/audio/original-reel-sound.wav')); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).astype(float) / 32768
CUT, LEN = 7.15, 1.87                                         # where the song stops in the original, up to the end of the end card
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
