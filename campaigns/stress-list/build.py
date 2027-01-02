#!/usr/bin/env python3
"""Build out/stress-list.mp4: nine real job clips, one caption each, then the end card.
Run: python3 campaigns/stress-list/build.py   (needs ffmpeg, node + playwright)"""
import base64, json, pathlib, subprocess, tempfile
H = pathlib.Path(__file__).resolve().parent
S = json.loads((H / 'spec.json').read_text())
T = pathlib.Path(tempfile.mkdtemp())
W, HT, FPS = 1080, 1920, 30
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
pf = b64(H.parent / 'rexpro-etch-guard/fonts/playfair.woff2')
pp = b64(H / 'assets/fonts/poppins-latin-700-normal.woff2')
b, e, m, scenes = S['brand'], S['end'], S['music'], S['scenes']
css = "*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:Inter;text-align:center}"
caption = lambda t: f"""<style>@font-face{{font-family:PP;src:url(data:font/woff2;base64,{pp});font-weight:700}}{css}
body{{display:flex;align-items:center;justify-content:center}}
p{{font:700 53.6px/76px PP;color:#fff;white-space:pre;-webkit-text-stroke:11px #0b0b0b;paint-order:stroke fill;stroke-linejoin:round}}</style><p>{t}</p>"""
end = f"""<style>@font-face{{font-family:PF;src:url(data:font/woff2;base64,{pf});font-weight:400 900}}{css}
body{{background:#14120f;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center}}
img{{width:620px;margin-bottom:70px}}h1{{font:600 76px/1.15 PF;margin:0 70px}}i{{width:130px;height:4px;background:{b['accent']};margin:54px}}
.p{{font-size:72px;font-weight:700;color:{b['accent']}}}.l{{font-size:36px;margin-top:30px;color:#d8d2c6}}</style>
<img src="data:image/png;base64,{b64(H / b['logo'])}"><h1>{e['headline']}</h1><i></i><div class=p>{b['phone']}</div><div class=l>{b['license']} &nbsp;·&nbsp; {e['area']}</div>"""
pages = {f'c{i}': caption(s['text']) for i, s in enumerate(scenes)} | {'e': end}
for n, h in pages.items():
    (T / f'{n}.html').write_text('<!doctype html><meta charset=utf8>' + h)
js = f"""const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{HT}}}}});
for(const n of{json.dumps(list(pages))}){{await p.goto('file://{T}/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{T}/'+n+'.png',omitBackground:true}})}}await b.close()}})()"""
subprocess.run(['node', '-e', js], check=True)
inputs, fc, N = [], [], len(scenes)
for i, s in enumerate(scenes):
    inputs += ['-ss', str(s['start']), '-i', H / s['src'], '-i', T / f'c{i}.png']
    fc.append(f"[{2*i}:v]setpts=PTS-STARTPTS,fps={FPS},trim=end_frame={s['frames']},hqdn3d=1:1:3:3,"
              f"scale={round(W*s.get('zoom', 1))}:{round(HT*s.get('zoom', 1))}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{HT}:(iw-ow)*{s.get('x', .5)}:(ih-oh)*{s.get('y', .5)},"
              f"unsharp=5:5:0.5,setsar=1,format=yuv420p[p{i}]")
    fc.append(f"[p{i}][{2*i+1}:v]overlay=format=auto,format=yuv420p,setpts=N/{FPS}/TB[v{i}]")
d2 = e['frames'] / FPS
at = sum(s['frames'] for s in scenes) / FPS + d2
inputs += ['-loop', '1', '-framerate', str(FPS), '-t', str(d2), '-i', T / 'e.png', '-i', H / m['src'], '-i', H / m['src']]
fc.append(f"[{2*N}:v]setsar=1,format=yuv420p,fade=t=in:d=0.2[v{N}]")
fc.append(''.join(f'[v{i}]' for i in range(N + 1)) + f'concat=n={N+1}:v=1[vo]')
# the original's track; 16 beats earlier is joined on just before a beat, so it lasts under the end card
J, F, B = m['join_at'], m['join_fade'], m['join_at'] - m['join_back']
fc.append(f"[{2*N+1}:a]atrim=0:{J+F},asetpts=PTS-STARTPTS,afade=t=out:st={J}:d={F}[a0]")
fc.append(f"[{2*N+2}:a]atrim={B}:{B+at-J},asetpts=PTS-STARTPTS,afade=t=in:d={F},adelay={round(J*1000)}:all=1[a1]")
fc.append(f"[a0][a1]amix=inputs=2:normalize=0:duration=longest,volume={m['gain_db']}dB,aresample=192000,alimiter=limit={m['peak']}:level=0:attack=2:release=40,"
          f"afade=t=out:st={at-m['fade_out']}:d={m['fade_out']},aresample=48000[ao]")
out = H / 'out' / (S['id'] + '.mp4')
out.parent.mkdir(exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, inputs), '-filter_complex', ';'.join(fc), '-map', '[vo]', '-map', '[ao]', '-t', f'{at:.4f}',
  '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(out)], check=True)
print(out, round(at, 2), 's')
