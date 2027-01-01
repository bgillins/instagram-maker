#!/usr/bin/env python3
"""Build out/not-the-right-time.mp4: Robert on the job, then the original skydiver shot, then the end card.
Run: python3 campaigns/not-the-right-time/build.py   (needs ffmpeg, node + playwright)"""
import base64, json, pathlib, subprocess, tempfile
H = pathlib.Path(__file__).resolve().parent
S = json.loads((H / 'spec.json').read_text())
T = pathlib.Path(tempfile.mkdtemp())
W, HT, FPS = 1080, 1920, 30
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
font = b64(H.parent / 'rexpro-etch-guard/fonts/playfair.woff2')
b = S['brand']
css = "*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:Inter;text-align:center}"
overlay = f"<style>{css}p{{position:absolute;top:1310px;left:20px;right:20px;font-weight:600;font-size:69px;line-height:1.22;letter-spacing:-1.5px;color:#f00606;white-space:pre-line;-webkit-text-stroke:13px #fff;paint-order:stroke fill;filter:drop-shadow(0 2px 6px rgba(0,0,0,.35))}}</style><p>{S['overlay']}</p>"
end = f"""<style>@font-face{{font-family:PF;src:url(data:font/woff2;base64,{font});font-weight:400 900}}{css}
body{{background:#14120f;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center}}
img{{width:620px;margin-bottom:70px}}h1{{font:600 76px/1.15 PF;margin:0 70px}}i{{width:130px;height:4px;background:{b['accent']};margin:54px}}
.p{{font-size:72px;font-weight:700;color:{b['accent']}}}.l{{font-size:36px;margin-top:30px;color:#d8d2c6}}</style>
<img src="data:image/png;base64,{b64(H / b['logo'])}"><h1>{S['end']['headline']}</h1><i></i><div class=p>{b['phone']}</div><div class=l>{b['license']} &nbsp;·&nbsp; {S['end']['area']}</div>"""
(T / 'o.html').write_text('<!doctype html><meta charset=utf8>' + overlay)
(T / 'e.html').write_text('<!doctype html><meta charset=utf8>' + end)
js = f"""const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{HT}}}}});
for(const n of['o','e']){{await p.goto('file://{T}/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{T}/'+n+'.png',omitBackground:true}})}}await b.close()}})()"""
subprocess.run(['node', '-e', js], check=True)
inputs, fc, n, at, text_end = [], [], 0, 0.0, 0.0
for s in S['scenes']:
    d = s['frames'] / FPS
    if s['type'] == 'end':
        inputs += ['-loop', '1', '-framerate', str(FPS), '-t', str(d), '-i', T / 'e.png']
        f = 'fade=t=in:d=0.2'
    else:
        inputs += ['-i', H / s['src']]
        f = f"trim=start={s['start']},setpts=PTS-STARTPTS,fps={FPS},crop=ih*9/16:ih:'(iw-ow)*{s.get('x', .5)}':0,scale={W}:{HT}:flags=lanczos"
        if s['type'] == 'clip':
            f += ',unsharp=5:5:0.4'
            text_end = at + d
    fc.append(f"[{n}:v]{f},trim=end_frame={s['frames']},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v{n}]")
    n += 1; at += d
m = S['music']; J = m['join_at']
inputs += ['-i', T / 'o.png', '-i', H / m['src'], '-i', H / m['src']]
fc.append(''.join(f'[v{i}]' for i in range(n)) + f'concat=n={n}:v=1[vc]')
fc.append(f"[vc][{n}:v]overlay=enable='lt(t,{text_end - 0.01})',fps={FPS}[vo]")
# the original's track, unbroken; a later phrase is added at its end so it lasts under the end card
fc.append(f"[{n+1}:a]atrim=0:{J},asetpts=PTS-STARTPTS,afade=t=out:st={J-0.05}:d=0.05[a0]")
fc.append(f"[{n+2}:a]atrim={m['join_from']}:{m['join_from']+at-J},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,adelay={round(J*1000)}:all=1[a1]")
fc.append(f"[a0][a1]amix=inputs=2:normalize=0:duration=longest,afade=t=out:st={at-m['fade']}:d={m['fade']},aresample=48000[ao]")
out = H / 'out' / (S['id'] + '.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, inputs), '-filter_complex', ';'.join(fc), '-map', '[vo]', '-map', '[ao]', '-t', f'{at:.4f}',
  '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(out)], check=True)
print(out, round(at, 2), 's')
