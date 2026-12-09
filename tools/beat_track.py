#!/usr/bin/env python3
"""
Build the music track for beat-cut videos: python3 tools/beat_track.py campaigns/<campaign> [video_id ...]

A beat-cut video has no voiceover. Its track is a music hook (assets/hooks/hooks.json) re-arranged
by whole beats: each part of the video names a beat range of the hook, and can repeat it.
Parts are joined just before the beat with a short crossfade, so loops land on the grid.

Writes build/<id>.track.wav and build/<id>.track.json (part times, cut times, and a per-frame
pulse the renderer uses to make the picture hit with the music).
Needs: ffmpeg, numpy.
"""
import json, os, subprocess, sys, wave
import numpy as np

SR, FPS = 48000, 30
PRE = 0.012      # join this long before the beat, so the hit itself is never cut
XF = 0.010       # crossfade length at each join


def decode(path, start, end):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{start:.4f}', '-to', f'{end:.4f}', '-i', path,
                          '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)


def build(root, spec, video):
    hooks_file = os.path.join(root, spec.get('hooks', 'assets/hooks/hooks.json'))
    lib = json.load(open(hooks_file))
    hook = lib['hooks'][video['hook']]
    beat, phase = hook['beat'], hook['phase']
    # Decode a little more than the hook so joins can reach either side of it.
    pad = 0.5
    t0 = max(0.0, hook['start'] - pad)
    src = decode(os.path.join(os.path.dirname(hooks_file), lib['source']), t0, hook['end'] + pad)
    at = lambda b: int(round((phase + b * beat - PRE - t0) * SR))   # sample index of "just before beat b"
    xf = int(XF * SR)

    out = np.zeros((0, 2))
    parts, t = [], 0.0
    plays = [(p, r) for p in video['parts'] for r in range(p.get('repeat', 1))]
    for k, (p, r) in enumerate(plays):
        a, b = at(p['from']), at(p['to'])
        last = k == len(plays) - 1
        if last:
            b += int(p.get('tail', 0.0) * SR)
        seg = src[a - xf:b].copy()             # xf samples of lead-in, used for the crossfade
        if k == 0:
            seg = seg[xf:]
            n = int(0.02 * SR); seg[:n] *= np.linspace(0, 1, n)[:, None]
        else:
            ramp = np.linspace(0, 1, xf)[:, None]
            out[-xf:] = out[-xf:] * (1 - ramp) + seg[:xf] * ramp
            seg = seg[xf:]
        if last:
            n = int(min(p.get('tail', 0.0), 0.25) * SR) or int(0.02 * SR)
            seg[-n:] *= np.linspace(1, 0, n)[:, None]
        dur = (p['to'] - p['from']) * beat
        if r == 0:
            parts.append({'name': p['name'], 'start': t, 'beats': p['to'] - p['from'], 'repeat': p.get('repeat', 1),
                          'src': phase + p['from'] * beat - PRE})
        out = np.concatenate([out, seg])
        t += dur
    hold = plays[-1][0].get('hold', 0.0)         # seconds of silence after the music, for the end card
    out = np.concatenate([out, np.zeros((int(hold * SR), 2))])
    out *= 0.89 / (np.abs(out).max() + 1e-9)     # peak at -1 dBFS; no compressor, so the groove is untouched
    total = len(out) / SR

    # Per-frame pulse: low-end thump and overall hit, each 0..1, for the renderer.
    mono = out.mean(axis=1)
    win, n_frames = 2048, int(np.ceil(total * FPS))
    low, full = np.zeros(n_frames), np.zeros(n_frames)
    freqs = np.fft.rfftfreq(win, 1 / SR)
    hann = np.hanning(win)
    for f in range(n_frames):
        c = int(f / FPS * SR)
        chunk = mono[c:c + win]
        if len(chunk) < win:
            chunk = np.pad(chunk, (0, win - len(chunk)))
        mag = np.abs(np.fft.rfft(chunk * hann))
        low[f], full[f] = mag[freqs < 150].sum(), mag.sum()

    def follow(x, decay):
        x = x / (np.percentile(x, 99) + 1e-9)
        rise = np.clip(np.diff(x, prepend=x[0]), 0, None)       # only the attacks
        rise = np.clip(rise / (np.percentile(rise, 99) + 1e-9), 0, 1)
        y, v = np.zeros_like(rise), 0.0
        for i, r in enumerate(rise):
            v = max(r, v * decay); y[i] = v
        return y

    info = {'total': total, 'beat': beat, 'fps': FPS, 'parts': parts,
            'kick': [round(float(v), 3) for v in follow(low, 0.80)],
            'hit': [round(float(v), 3) for v in follow(full, 0.72)]}
    os.makedirs(os.path.join(root, 'build'), exist_ok=True)
    base = os.path.join(root, 'build', video['id'] + '.track')
    pcm = (np.clip(out, -1, 1) * 32767).astype('<i2')
    with wave.open(base + '.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    json.dump(info, open(base + '.json', 'w'))
    print(f"{video['id']}: {total:.2f}s, {sum(p['beats'] * p['repeat'] for p in parts):g} beats at {60 / beat:.1f} BPM")
    for p in parts:
        print(f"  {p['start']:6.2f}s  {p['name']}  ({p['beats']:g} beats x{p['repeat']})")


if __name__ == '__main__':
    root = os.path.abspath(sys.argv[1])
    spec = json.load(open(os.path.join(root, 'spec.json')))
    only = sys.argv[2:]
    for v in spec['videos']:
        if v.get('hook') and (not only or v['id'] in only):
            build(root, spec, v)
