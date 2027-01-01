#!/usr/bin/env python3
"""Build out/robert-discount.mp4: Robert's truck clip intercut with the house pans.
Run: python3 campaigns/ask-for-discount/build.py   (needs ffmpeg, node + playwright)"""
import base64, json, pathlib, subprocess, tempfile
H = pathlib.Path(__file__).resolve().parent
S = json.loads((H / 'spec.json').read_text())
T = pathlib.Path(tempfile.mkdtemp())
W, HT, FPS = 1080, 1920, 24
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
font = b64(H.parent / 'rexpro-etch-guard/fonts/playfair.woff2')
logo = b64(H / S['brand']['logo'])
b = S['brand']
css = "*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:Inter;text-align:center}"
overlay = f"<style>{css}p{{position:absolute;top:205px;left:40px;right:40px;font-weight:700;font-size:60px;line-height:1.22;color:#fff;white-space:pre-line;-webkit-text-stroke:9px #000;paint-order:stroke fill;text-shadow:0 3px 12px rgba(0,0,0,.55)}}</style><p>{S['overlay']}</p>"
end = f"""<style>@font-face{{font-family:PF;src:url(data:font/woff2;base64,{font});font-weight:400 900}}{css}
body{{background:#14120f;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center}}
img{{width:620px;margin-bottom:70px}}h1{{font:600 76px/1.15 PF;margin:0 70px}}i{{width:130px;height:4px;background:{b['accent']};margin:54px}}
.p{{font-size:72px;font-weight:700;color:{b['accent']}}}.l{{font-size:36px;margin-top:30px;color:#d8d2c6}}</style>
<img src="data:image/png;base64,{logo}"><h1>{S['end']['headline']}</h1><i></i><div class=p>{b['phone']}</div><div class=l>{b['license']} &nbsp;·&nbsp; {S['end']['area']}</div>"""
(T / 'o.html').write_text('<!doctype html><meta charset=utf8>' + overlay)
(T / 'e.html').write_text('<!doctype html><meta charset=utf8>' + end)
js = f"""const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{HT}}}}});
for(const n of['o','e']){{await p.goto('file://{T}/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{T}/'+n+'.png',omitBackground:true}})}}await b.close()}})()"""
subprocess.run(['node', '-e', js], check=True)
inputs, v, a, n, at = [], [], [], 0, 0.0
clip = H / S['clip']
for s in S['scenes']:
    d = s['frames'] / FPS
    if s['type'] == 'clip':
        inputs += ['-i', clip]
        st = s['start']
        v.append(f"[{n}:v]trim=start_frame={st}:end_frame={st+s['frames']},setpts=PTS-STARTPTS,scale={W}:{HT}:flags=lanczos,unsharp=5:5:0.5,setsar=1,format=yuv420p[v{n}]")
        t0 = st / FPS
        a.append(f"[{n}:a]atrim={t0}:{t0+d},asetpts=PTS-STARTPTS,volume={s.get('gain_db',0)}dB,afade=t=in:d=0.02,afade=t=out:st={d-0.04}:d=0.04,adelay={round(at*1000)}:all=1[a{n}]")
    elif s['type'] == 'pan':
        inputs += ['-i', H / s['src']]
        # source is 30 fps; played frame for frame at 24 so the pan stays smooth
        v.append(f"[{n}:v]trim=start_frame={s['start']}:end_frame={s['start']+s['frames']},setpts=N/{FPS}/TB,crop=ih*9/16:ih:(iw-ow)*{s.get('x',.5)}:0,scale={W}:{HT}:flags=lanczos,setsar=1,format=yuv420p,fps={FPS}[v{n}]")
    else:
        inputs += ['-loop', '1', '-framerate', str(FPS), '-t', str(d), '-i', T / 'e.png']
        v.append(f"[{n}:v]setsar=1,format=yuv420p,fade=t=in:d=0.25[v{n}]")
        end_at = at
    n += 1; at += d
inputs += ['-i', T / 'o.png', '-i', H / S['music']['src'], '-i', H / S['music']['src']]
fc = v + a
fc.append(''.join(f'[v{i}]' for i in range(n)) + f'concat=n={n}:v=1[vc]')
fc.append(f"[vc][{n}:v]overlay=enable='lt(t,{end_at-0.01})',fps={FPS}[vo]")
# original reel's track; its end is joined to an earlier matching part so it lasts under the end card
m = S['music']; J, F = m['join_at'], m['join_fade']
d0, d1 = m['duck']
fc.append(f"[{n+1}:a]atrim=0:{J+F},asetpts=PTS-STARTPTS,afade=t=out:st={J}:d={F}:curve=qsin[m3]")
fc.append(f"[{n+2}:a]atrim={m['join_from']}:{m['join_from']+at-J},asetpts=PTS-STARTPTS,afade=t=in:d={F}:curve=qsin,adelay={round(J*1000)}:all=1[m4]")
fc.append(f"[m3][m4]amix=inputs=2:normalize=0:duration=longest,afade=t=out:st={m['fade_out_at']}:d={at-m['fade_out_at']},"
          f"volume='pow(10,({m['gain_db']}+{m['duck_db']}*min(1,max(0,min((t-{d0})/0.08,({d1}-t)/0.25))))/20)':eval=frame[bed]")
fc.append(''.join(f'[a{i}]' for i, s in enumerate(S['scenes']) if s['type'] == 'clip') + f"[bed]amix=inputs={len(a)+1}:normalize=0:duration=longest,volume={S['gain_db']}dB,alimiter=limit=0.84:level=0,aresample=48000[ao]")
out = H / 'out' / (S['id'] + '.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, inputs), '-filter_complex', ';'.join(fc), '-map', '[vo]', '-map', '[ao]', '-t', f'{at:.4f}',
  '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(out)], check=True)
print(out, round(at, 2), 's')
