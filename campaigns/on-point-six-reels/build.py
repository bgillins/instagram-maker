#!/usr/bin/env python3
"""Build On Point Plumbing's six reels from spec.json.
Run: python3 campaigns/on-point-six-reels/build.py [id ...]   (needs ffmpeg, node + playwright)
Scene `start` is in seconds of the source, `frames` in output frames at the reel's fps."""
import base64, json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
S = json.loads((H / 'spec.json').read_text())
T = pathlib.Path(tempfile.mkdtemp())
W, HT = 1080, 1920
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
face = lambda n, f: f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{b64(H / 'assets/fonts' / f)});font-weight:100 900}}"
FONTS = (face('BC', 'barlow-condensed-latin-500-normal.woff2') + face('PP', 'poppins-latin-700-normal.woff2')
         + face('FT', 'figtree-latin-800-normal.woff2') + face('MR', 'manrope-latin-700-normal.woff2'))
CSS = FONTS + "*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:Inter,MR;text-align:center}p{white-space:pre-line}"
STYLE = {
    'pov': "p{position:absolute;top:205px;left:40px;right:40px;font-weight:700;font-size:60px;line-height:1.22;color:#fff;-webkit-text-stroke:9px #000;paint-order:stroke fill;text-shadow:0 3px 12px rgba(0,0,0,.55)}",
    'red': "p{position:absolute;top:1310px;left:20px;right:20px;font-weight:600;font-size:69px;line-height:1.22;letter-spacing:-1.5px;color:#f00606;-webkit-text-stroke:13px #fff;paint-order:stroke fill;filter:drop-shadow(0 2px 6px rgba(0,0,0,.35))}",
    'illegal': "body{background:linear-gradient(transparent 38%,rgba(0,0,0,.5) 52%,rgba(0,0,0,.5) 80%,transparent)}p{position:absolute;top:885px;left:40px;right:40px;font:500 84px/1.03 BC;color:#fff;text-shadow:3px 4px 3px rgba(0,0,0,.85),0 0 14px rgba(0,0,0,.5)}",
    'goat': "p{position:absolute;top:160px;left:20px;right:20px;font:500 68px/1.12 BC;color:#fff;-webkit-text-stroke:9px #111;paint-order:stroke fill;stroke-linejoin:round}",
    'stress': "body{display:flex;align-items:center;justify-content:center}p{font:700 53.6px/76px PP;color:#fff;-webkit-text-stroke:11px #0b0b0b;paint-order:stroke fill;stroke-linejoin:round}",
    'hard': "body{background:linear-gradient(transparent 58%,rgba(0,0,0,.5) 70%,rgba(0,0,0,.5) 84%,transparent)}p{position:absolute;top:1290px;left:50px;right:50px;font:700 66px/1.25 PP;color:#fff;text-shadow:0 3px 8px rgba(0,0,0,.8),0 0 24px rgba(0,0,0,.5)}",
    'caught': "p{position:absolute;top:984px;left:0;right:0;font:800 73px/108px FT;letter-spacing:2px;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.6),0 0 26px rgba(0,0,0,.5)}",
}
b = S['brand']
END = f"""<style>{CSS}body{{background:{b['paper']};color:{b['ink']};display:flex;flex-direction:column;align-items:center;justify-content:center}}
img{{width:800px}}i{{width:130px;height:5px;background:{b['accent']};margin:80px 0 60px}}.p{{font:700 92px MR;color:{b['accent']}}}.l{{font:700 40px MR;margin-top:28px;color:{b['ink']}}}.c{{font:700 27px MR;margin-top:22px;color:{b['ink']};opacity:.72}}</style>
<img src="data:image/png;base64,{b64(H / b['logo'])}"><i></i><div class=p>{b['phone']}</div><div class=l>{b['area']}</div><div class=c>{b['license']}</div>"""


def shoot(pages):
    for n, h in pages.items():
        (T / f'{n}.html').write_text('<!doctype html><meta charset=utf8>' + h)
    js = f"""const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{HT}}}}});
for(const n of{json.dumps(list(pages))}){{await p.goto('file://{T}/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{T}/'+n+'.png',omitBackground:true}})}}await b.close()}})()"""
    subprocess.run(['node', '-e', js], check=True)


def soft(s):   # turn one noise in the take down, e.g. the phone landing
    q = s.get('soften')
    return f"volume='if(between(t,{q['from']},{q['to']}),{10 ** (q['db'] / 20):.3f},1)':eval=frame," if q else ''


def build(v):
    R, inp, fc, n = v['fps'], [], [], 0
    def add(*a):
        nonlocal n
        inp.extend(map(str, a)); n += 1
        return n - 1
    at, sounds = 0.0, []
    for i, s in enumerate(v['scenes']):
        d = s['frames'] / R
        tail = f"trim=end_frame={s['frames']},setpts=N/{R}/TB,setsar=1,format=yuv420p,settb=AVTB"
        if s['src'] == 'end':
            k = add('-loop', '1', '-framerate', R, '-t', d + 1, '-i', T / 'end.png')
            fc.append(f"[{k}:v]{tail},fade=t=in:d=0.2[v{i}]")
        else:
            k = add('-i', H / 'assets/clips' / s['src'])
            z = s.get('zoom', 1)
            rate = f"setpts=N/{R}/TB" if s.get('frame_for_frame') else 'setpts=PTS-STARTPTS'
            fc.append(f"[{k}:v]trim=start={s['start']},{rate},fps={R},scale={round(W*z)}:{round(HT*z)}:force_original_aspect_ratio=increase:flags=lanczos,"
                      f"crop={W}:{HT}:'(iw-ow)*{s.get('x', .5)}':'(ih-oh)*{s.get('y', .5)}',unsharp=5:5:0.5,{s['grade'] + ',' if 'grade' in s else ''}{tail}[{'r' if 'text' in s else 'v'}{i}]")
            if 'text' in s:
                o = add('-i', T / f"{v['id']}-{s['text']}.png")
                until = f":enable='lt(t,{s['text_until'] / R - .001})'" if 'text_until' in s else ''
                fc.append(f"[r{i}][{o}:v]overlay=format=auto{until},{tail}[v{i}]")
            if 'gain_db' in s:
                f, hold = s.get('fade', .04), s.get('ring', 0)   # ring: let the sound run on under the next scene
                fc.append(f"[{k}:a]{soft(s)}atrim=start={s['start']}:end={s['start']+d+hold},asetpts=PTS-STARTPTS,aresample=48000,volume={s['gain_db']}dB,"
                          f"afade=t=in:d=0.02,afade=t=out:st={d+hold-max(f, hold)}:d={max(f, hold)},adelay={round(at*1000)}:all=1[s{i}]")
                sounds.append(f'[s{i}]')
        if 'sound' in s:   # a clip's sound alone, e.g. room tone under the end card; `seconds` lets it run on past the scene
            q = s['sound']; L, fo = q.get('seconds', d), q.get('fade_out', 1); j = add('-i', H / 'assets/clips' / q['src'])
            fc.append(f"[{j}:a]atrim=start={q['start']}:end={q['start']+L},asetpts=PTS-STARTPTS,aresample=48000,volume={q['gain_db']}dB,"
                      f"afade=t=in:d={q.get('fade_in', .2)},afade=t=out:st={L-fo}:d={fo},adelay={round(at*1000)}:all=1[q{i}]")
            sounds.append(f'[q{i}]')
        at += d
    fc.append(''.join(f'[v{i}]' for i in range(len(v['scenes']))) + f"concat=n={len(v['scenes'])}:v=1[vo]")
    if 'music' in v:   # the trend's own track; an earlier matching bar is joined on so it lasts under the end card
        m = v['music']; J, F = m['join_at'], m['join_fade']
        a0, a1 = (add('-i', H / 'assets/clips' / m['src']) for _ in '01')
        fc.append(f"[{a0}:a]atrim=0:{J+F},asetpts=PTS-STARTPTS,aresample=48000,afade=t=out:st={J}:d={F}[m0]")
        fc.append(f"[{a1}:a]atrim={m['join_from']}:{m['join_from']+at-J},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d={F},adelay={round(J*1000)}:all=1[m1]")
        duck = m.get('duck', {'from': 0, 'to': 0, 'db': 0})
        fc.append(f"[m0][m1]amix=inputs=2:normalize=0:duration=longest,afade=t=out:st={at-m['fade_out']}:d={m['fade_out']},"
                  f"volume='pow(10,({m.get('gain_db', 0)}+{duck['db']}*min(1,max(0,min((t-{duck['from']})/0.08,({duck['to']}-t)/0.25))))/20)':eval=frame[bed]")
        sounds.append('[bed]')
    fc.append(''.join(sounds) + f"amix=inputs={len(sounds)}:normalize=0:duration=longest,aresample=192000,alimiter=limit=0.8:level=0:attack=2:release=50,aresample=48000,apad[ao]")
    out = H / 'out' / f"{v['id']}.mp4"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[vo]', '-map', '[ao]', '-t', f'{at:.4f}',
      '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(out)], check=True)
    print(out, round(at, 2), 's', flush=True)


want = [v for v in S['videos'] if not sys.argv[1:] or v['id'] in sys.argv[1:]]
(H / 'out').mkdir(exist_ok=True)
shoot({'end': END} | {f"{v['id']}-{k}": f"<style>{CSS}{STYLE[v['style']]}</style><p>{t}</p>" for v in want for k, t in v['texts'].items()})
for v in want:
    build(v)
