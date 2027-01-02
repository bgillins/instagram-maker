#!/usr/bin/env python3
"""Build out/rough-day-goat.mp4: Robert walks out and points up, the original goat section, then the end card.
Run: python3 campaigns/rough-day-goat/build.py   (needs ffmpeg, node + playwright)"""
import base64, json, pathlib, subprocess, tempfile
from fractions import Fraction
H = pathlib.Path(__file__).resolve().parent
S = json.loads((H / 'spec.json').read_text())
T = pathlib.Path(tempfile.mkdtemp())
W, HT, FPS = 1080, 1920, S['fps']
R = float(Fraction(FPS))
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
pf = b64(H.parent / 'rexpro-etch-guard/fonts/playfair.woff2')
bc = b64(H / 'assets/fonts/barlow-condensed-latin-500-normal.woff2')
b, e, c, g, t = S['brand'], S['end'], S['clip'], S['goats'], S['tail']
assert c['frames'] == g['start_frame'], 'the cut must land on the original cut, or the goats lose sync'
css = "*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:Inter;text-align:center}"
overlay = f"""<style>@font-face{{font-family:BC;src:url(data:font/woff2;base64,{bc})}}{css}
p{{position:absolute;top:204px;left:20px;right:20px;font:500 76px/1.12 BC;color:#fff;white-space:pre-line;-webkit-text-stroke:9px #111;paint-order:stroke fill;stroke-linejoin:round}}</style><p>{S['overlay']}</p>"""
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
join, d2 = g['end_frame'] / R, e['frames'] / R   # goats end / end-card length, seconds
at = join + d2
pts = f"setpts=N/({FPS})/TB,fps={FPS},setsar=1,format=yuv420p,settb=AVTB"
fc = [
    f"[0:v]trim=start_frame={c['start_frame']}:end_frame={c['start_frame'] + c['frames']},scale={W}:{HT}:flags=lanczos,unsharp=5:5:0.5,{pts}[c]",
    f"[c][3:v]overlay=format=auto,format=yuv420p,settb=AVTB[v0]",
    f"[1:v]trim=start_frame={g['start_frame']}:end_frame={g['end_frame']},{pts}[v1]",
    f"[2:v]trim=end_frame={e['frames']},{pts},fade=t=in:d=0.2[v2]",
    "[v0][v1][v2]concat=n=3:v=1[vo]",
    # the reference's own sound, untouched, up to the last goat frame; then its opening swell again under the end card
    f"[1:a]atrim=0:{join},asetpts=PTS-STARTPTS,afade=t=out:st={join - .04}:d=0.04[a0]",
    f"[4:a]atrim={t['from']}:{t['from'] + d2},asetpts=PTS-STARTPTS,volume={t['gain_db']}dB,afade=t=in:d={t['fade_in']},afade=t=out:st={d2 - t['fade_out']}:d={t['fade_out']},adelay={round(join * 1000 - 40)}:all=1[a1]",
    f"[a0][a1]amix=inputs=2:normalize=0:duration=longest,volume={S['gain_db']}dB,aresample=48000,apad[ao]",
]
out = H / 'out' / (S['id'] + '.mp4')
ref = str(H / g['src'])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(H / c['src']), '-i', ref, '-loop', '1', '-framerate', FPS, '-t', str(d2 + 1), '-i', str(T / 'e.png'), '-i', str(T / 'o.png'),
  '-i', ref, '-filter_complex', ';'.join(fc), '-map', '[vo]', '-map', '[ao]', '-t', f'{at:.4f}',
  '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(out)], check=True)
print(out, round(at, 2), 's')
