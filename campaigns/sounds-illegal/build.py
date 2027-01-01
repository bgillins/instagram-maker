#!/usr/bin/env python3
"""Build out/sounds-illegal.mp4: one polishing take with the joke on screen, then the end card.
Run: python3 campaigns/sounds-illegal/build.py   (needs ffmpeg, node + playwright)"""
import base64, json, pathlib, subprocess, tempfile
H = pathlib.Path(__file__).resolve().parent
S = json.loads((H / 'spec.json').read_text())
T = pathlib.Path(tempfile.mkdtemp())
W, HT, FPS = 1080, 1920, 30
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
pf = b64(H.parent / 'rexpro-etch-guard/fonts/playfair.woff2')
bc = b64(H / 'assets/fonts/barlow-condensed-latin-500-normal.woff2')
b, e, c, m = S['brand'], S['end'], S['clip'], S['music']
css = "*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:Inter;text-align:center}"
overlay = f"""<style>@font-face{{font-family:BC;src:url(data:font/woff2;base64,{bc})}}{css}
body{{background:linear-gradient(transparent 38%,rgba(0,0,0,.42) 52%,rgba(0,0,0,.42) 80%,transparent)}}
p{{position:absolute;top:885px;left:40px;right:40px;font:500 84px/1.03 BC;color:#fff;white-space:pre-line;text-shadow:3px 4px 3px rgba(0,0,0,.85),0 0 14px rgba(0,0,0,.5)}}</style><p>{S['overlay']}</p>"""
end = f"""<style>@font-face{{font-family:PF;src:url(data:font/woff2;base64,{pf});font-weight:400 900}}{css}
body{{background:#14120f;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center}}
img{{width:620px;margin-bottom:70px}}h1{{font:600 76px/1.15 PF;margin:0 70px}}i{{width:130px;height:4px;background:{b['accent']};margin:54px}}
.p{{font-size:72px;font-weight:700;color:{b['accent']}}}.l{{font-size:36px;margin-top:30px;color:#d8d2c6}}</style>
<img src="data:image/png;base64,{b64(H / b['logo'])}"><h1>{e['headline']}</h1><i></i><div class=p>{b['phone']}</div><div class=l>{b['license']} &nbsp;·&nbsp; {e['area']}</div>"""
(T / 'o.html').write_text('<!doctype html><meta charset=utf8>' + overlay)
(T / 'e.html').write_text('<!doctype html><meta charset=utf8>' + end)
js = f"""const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{HT}}}}});
for(const n of['o','e']){{await p.goto('file://{T}/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{T}/'+n+'.png',omitBackground:true}})}}await b.close()}})()"""
subprocess.run(['node', '-e', js], check=True)
d1, d2 = c['frames'] / FPS, e['frames'] / FPS
at, J, F = d1 + d2, m['join_at'], m['join_fade']
fc = [
    f"[0:v]trim=start={c['start']},setpts=PTS-STARTPTS,fps={FPS},trim=end_frame={c['frames']},setpts=PTS-STARTPTS,hqdn3d=1.5:1.5:4:4,"
    f"scale={W}:{HT}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{HT},unsharp=5:5:0.6,setsar=1,format=yuv420p[c]",
    f"[c][2:v]overlay=format=auto,format=yuv420p[v0]",
    f"[1:v]setsar=1,format=yuv420p,fade=t=in:d=0.2[v1]",
    "[v0][v1]concat=n=2:v=1[vo]",
    # the original's track; an earlier matching bar is joined on, on the beat, so it lasts under the end card
    f"[3:a]atrim=0:{J+F},asetpts=PTS-STARTPTS,afade=t=out:st={J}:d={F}[a0]",
    f"[4:a]atrim={m['join_from']}:{m['join_from']+at-J},asetpts=PTS-STARTPTS,afade=t=in:d={F},adelay={round(J*1000)}:all=1[a1]",
    f"[a0][a1]amix=inputs=2:normalize=0:duration=longest,afade=t=out:st={at-m['fade_out']}:d={m['fade_out']},aresample=48000[ao]",
]
out = H / 'out' / (S['id'] + '.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(H / c['src']), '-loop', '1', '-framerate', str(FPS), '-t', str(d2), '-i', str(T / 'e.png'), '-i', str(T / 'o.png'),
  '-i', str(H / m['src']), '-i', str(H / m['src']), '-filter_complex', ';'.join(fc), '-map', '[vo]', '-map', '[ao]', '-t', f'{at:.4f}',
  '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(out)], check=True)
print(out, round(at, 2), 's')
