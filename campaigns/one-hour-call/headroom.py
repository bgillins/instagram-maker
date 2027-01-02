#!/usr/bin/env python3
"""Gives shots 2 and 3 room above his cap for the caption without changing his shape.

In both takes the phone stands perfectly still. The picture is made a little smaller, and the room that is
missing on the right and at the top is filled by stretching the empty background there. Where his elbow swings
into the right-hand strip, it is cut out against the empty background and laid over the strip in its true shape.

usage: python3 campaigns/one-hour-call/headroom.py      (needs ffmpeg, numpy and opencv-python)"""
import subprocess
from pathlib import Path
import cv2
import numpy as np

K = Path(__file__).resolve().parent / 'assets/clips'
W0, H0, EXTRA = 720, 1280, 24          # size of a take; how far left of the strip his arm is followed


def writer(path, w, h, fmt):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', fmt, '-s', f'{w}x{h}', '-r', '24', '-i', '-',
                             '-c:v', 'ffv1', '-threads', '2', str(path)], stdin=subprocess.PIPE)


def build(src, out, x0, graph, seconds):
    """x0: first column of the strip that gets stretched, in the take's own pixels"""
    w = W0 - x0 + EXTRA
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '2', '-i', str(K / src), '-an', '-t', str(seconds), '-vf',
                          f'format=yuv444p,crop={w}:{H0}:{x0 - EXTRA}:0', '-f', 'rawvideo', '-pix_fmt', 'yuv444p', '-'], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, 3, H0, w)
    diff = lambda a, b: np.max(np.abs(a.astype(np.float32) - b.astype(np.float32)) * np.array([1, 2.2, 2.2], np.float32)[:, None, None], axis=0)
    rough = np.median(F[::3], axis=0)
    inside = [i for i in range(len(F)) if (diff(F[i], rough)[:, EXTRA:] > 40).mean() > .002]
    plate = rough
    if inside:                         # the empty background, from the quiet frames just before and after
        near = [i for i in range(max(0, inside[0] - 20), min(len(F), inside[-1] + 21)) if i < inside[0] - 3 or i > inside[-1] + 3]
        plate = np.median(F[near], axis=0)
    busy = range(inside[0] - 5, inside[-1] + 6) if inside else range(0)
    clean, alpha = K / 'tmp-strip.mkv', K / 'tmp-alpha.mkv'
    wc, wa = writer(clean, W0 - x0, H0, 'yuv444p'), writer(alpha, W0, H0, 'gray')
    edge = np.zeros((H0, W0), np.float32)
    edge[:, :x0 + 1] = 1
    edge[:, x0 + 1:x0 + 5] = [.8, .6, .4, .2]
    oval = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    for i, f in enumerate(F):
        strip, a = f[:, :, EXTRA:], edge
        if i in busy:
            m = (cv2.GaussianBlur(diff(f, plate), (0, 0), 1.0) > 13).astype(np.uint8)
            m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, oval(9))
            n, lab, st, _ = cv2.connectedComponentsWithStats(m)
            arm = np.zeros_like(m)
            for k in range(1, n):      # his arm always comes in from the left
                if st[k, cv2.CC_STAT_LEFT] <= EXTRA and st[k, cv2.CC_STAT_AREA] > 150:
                    arm |= (lab == k).astype(np.uint8)
            outline, _ = cv2.findContours(arm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            cv2.drawContours(arm, outline, -1, 1, -1)
            arm = cv2.morphologyEx(arm, cv2.MORPH_OPEN, oval(7))
            soft = cv2.GaussianBlur(cv2.dilate(arm, oval(3)).astype(np.float32), (0, 0), 1.1)
            a = edge.copy()
            a[:, x0:] = np.maximum(a[:, x0:], soft[:, EXTRA:])
            gone = cv2.GaussianBlur(cv2.dilate(arm, oval(17)).astype(np.float32), (0, 0), 3)[:, EXTRA:]
            strip = strip * (1 - gone) + plate[:, :, EXTRA:] * gone
        wc.stdin.write(np.clip(np.rint(strip), 0, 255).astype(np.uint8).tobytes())
        wa.stdin.write(np.clip(np.rint(a * 255), 0, 255).astype(np.uint8).tobytes())
    for p in (wc, wa):
        p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(K / src), '-i', str(clean), '-i', str(alpha), '-an', '-filter_complex', graph, '-map', '[o]',
                    '-t', str(seconds), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-threads', '2', str(K / out)], check=True)
    clean.unlink(); alpha.unlink()
    print(out, len(F), 'frames; arm laid back over the strip in', f'{inside[0]}-{inside[-1]}' if inside else 'none')


over = lambda w, h: f'[0:v]scale={w}:{h}:flags=lanczos,format=yuv444p[u];[2:v]scale={w}:{h}:flags=bilinear,format=gray[m];[u][m]alphamerge[ua];[base][ua]overlay=0:0:format=yuv444,split=2[t][b];'
# shot 2: 56 columns of wall, hedge and sky on the right; the hedge is tiled, not stretched
build('shot2-squat-take2.mp4', 'shot2-squat-headroom.mp4', 664,
      '[1:v]split=2[r][h];[r]scale=230:1640:flags=bicubic[r1];[h]crop=56:70:0:368,scale=72:90:flags=lanczos,split=4[h1][h2][h3][h4];[h2]hflip[h2f];[h4]hflip[h4f];'
      '[h1][h2f][h3][h4f]hstack=4,crop=230:90:0:0[hh];[r1][hh]overlay=0:471:format=yuv444,pad=1080:1640:850:0[base];' + over(922, 1640) +
      '[t]crop=1080:58:0:0,scale=1080:460:flags=bilinear,gblur=sigma=18,noise=alls=3:allf=t[t1];[b]crop=1080:1460:0:58[b1];[t1][b1]vstack,setsar=1,format=yuv420p[o]', 6.5)
# shot 3: 116 columns of wall, slab pieces and bench on the right
build('shot3-bench-take1.mp4', 'shot3-bench-headroom.mp4', 604,
      '[1:v]scale=274:1708:flags=bicubic,pad=1080:1708:806:0[base];' + over(961, 1708) +
      '[t]crop=1080:240:0:0,scale=1080:452:flags=bicubic[t1];[b]crop=1080:1468:0:240[b1];[t1][b1]vstack,setsar=1,format=yuv420p[o]', 6)
