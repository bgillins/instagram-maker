#!/usr/bin/env python3
"""Build out/caught-filming.mp4: one POV take with its own sound and the caption, then the end card.
Run: python3 campaigns/caught-filming/build.py   (needs ffmpeg, node + playwright)
Frames and seconds in spec.json are times in the source take."""
import base64, json, pathlib, subprocess, tempfile
H = pathlib.Path(__file__).resolve().parent
S = json.loads((H / 'spec.json').read_text())
T = pathlib.Path(tempfile.mkdtemp())
W, HT, FPS = 1080, 1920, S['fps']
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
pf = b64(H.parent / 'rexpro-etch-guard/fonts/playfair.woff2')
ft = b64(H / 'assets/fonts/figtree-latin-800-normal.woff2')
b, e, c, s = S['brand'], S['end'], S['clip'], S['sound']
css = "*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:Inter;text-align:center}"
overlay = f"""<style>@font-face{{font-family:FT;src:url(data:font/woff2;base64,{ft})}}{css}
p{{position:absolute;top:984px;left:0;right:0;font:800 73px/108px FT;letter-spacing:2px;color:#fff;white-space:pre-line;text-shadow:0 2px 6px rgba(0,0,0,.6),0 0 26px rgba(0,0,0,.5)}}</style><p>{S['overlay']}</p>"""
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
t0, d1, d2 = c['start_frame'] / FPS, (c['end_frame'] - c['start_frame']) / FPS, e['frames'] / FPS
at, L = d1 + d2, s['landing']
fc = [
    f"[0:v]trim=start_frame={c['start_frame']}:end_frame={c['end_frame']},setpts=N/{FPS}/TB,scale={W}:{HT}:flags=lanczos,unsharp=5:5:0.5,setsar=1,format=yuv420p[c]",
    f"[c][2:v]overlay=format=auto:enable='lt(n,{S['overlay_end_frame'] - c['start_frame']})',format=yuv420p,setpts=N/{FPS}/TB,settb=AVTB[v0]",
    f"[1:v]setsar=1,format=yuv420p,settb=AVTB,fade=t=in:d=0.2[v1]",
    "[v0][v1]concat=n=2:v=1[vo]",
    # the take's own sound; the phone's landing is softened, and the room runs on and fades under the end card
    f"[0:a]volume='if(between(t,{L['from']},{L['to']}),{10 ** (L['gain_db'] / 20):.3f},1)':eval=frame,atrim=start={t0},asetpts=PTS-STARTPTS,"
    f"afade=t=in:d=0.05,volume={s['gain_db']}dB,aresample=192000,alimiter=limit={10 ** (s['ceiling_db'] / 20):.4f}:attack=2:release=60:level=0,aresample=48000,"
    f"afade=t=out:st={d1}:d={s['fade_out']},apad[ao]",
]
out = H / 'out' / (S['id'] + '.mp4')
out.parent.mkdir(exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(H / c['src']), '-loop', '1', '-framerate', str(FPS), '-t', str(d2), '-i', str(T / 'e.png'), '-i', str(T / 'o.png'),
  '-filter_complex', ';'.join(fc), '-map', '[vo]', '-map', '[ao]', '-t', f'{at:.4f}',
  '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(out)], check=True)
print(out, round(at, 2), 's')
