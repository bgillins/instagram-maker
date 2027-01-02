#!/usr/bin/env python3
"""Build a reel from campaigns/<slug>/spec.json.   python3 tools/reel.py campaigns/<slug> [--draft]
Needs ffmpeg, node + playwright, Pillow. All times are seconds on the finished reel unless they say "in"/"out" (source seconds).

spec.json
  id, fps (30)
  main    picture track, played one after another with hard cuts. Each item is one of
            {"src": "assets/clips/a.mp4", "in": 0, "out": 3.2}      a video
            {"image": "assets/b.jpg", "dur": 2}                     a still
            {"color": "#000000", "dur": 1}                          a plain colour
          options: speed, freeze (hold the last frame this long), reverse, flip,
            fit "cover" | "contain" | "blur" (blurred copy behind, for landscape clips), x y (0-1, what the crop is centred on),
            zoom, zoom_to (slow push; 1 = whole frame), grade (raw ffmpeg video filter), fade_in, fade_out,
            sound (true/false), gain_db
  layers  pictures on top: same source options, plus at, dur, left, top, w, h (pixels), radius, opacity,
            slide "up|down|left|right" (comes in from there), pop, alpha true for cut-outs with transparency,
            left/top may be an ffmpeg expression in t (seconds on the reel)
  texts   {"text": "line\\nline", "at": 0, "to": 3, "style": "...", "top": 700 | "mid": 960 | "bottom": 1500}
          style  outline  white with black edge (TikTok)      shadow  white with soft shadow (Instagram)
                 box      black text on white label           dark    white text on black label
                 sub      subtitle                            plain   nothing added
          options: font, weight, size, color, bg, stroke, spacing, lh, left, width, align, rotate, upper, css, html,
            keep_lines (default true: with \n in the text, the size drops until no line wraps),
            anim none|pop|fade|type|words|rise, out none|fade, word_times [..] (seconds, for anim words), hl (colour of the newest word)
  sound   extra audio: {"src", "in", "out", "at", "gain_db", "fade_in", "fade_out", "mute": [[from,to],..]}
  sound_gain_db, clip_sound (default true)
  end     {"dur": 2.3, "headline": "..."} or false. music_under_end true keeps the sound going
  lufs    -14
"""
import base64, json, math, os, pathlib, re, subprocess, sys, tempfile
R = pathlib.Path(__file__).resolve().parent
C = pathlib.Path(sys.argv[1]).resolve()
DRAFT = '--draft' in sys.argv
S = json.loads((C / 'spec.json').read_text())
W, H, FPS = 1080, 1920, S.get('fps', 30)
T = pathlib.Path(tempfile.mkdtemp(prefix='reel_'))
run = lambda *a: subprocess.run([str(x) for x in a], check=True, capture_output=True, text=True)


def ff(*a):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, a)], capture_output=True, text=True)
    if r.returncode or 'rror' in r.stderr:
        sys.exit('ffmpeg: ' + r.stderr[-1800:])


def probe(p):
    j = json.loads(run('ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p).stdout)
    return j


has_audio = lambda p: any(s['codec_type'] == 'audio' for s in probe(p)['streams'])
fr = lambda sec: int(round(sec * FPS))


def frames(i):
    if 'src' in i:
        n = (i['out'] - i.get('in', 0)) / i.get('speed', 1)
    else:
        n = i['dur']
    return fr(n + i.get('freeze', 0))


def picture(i, n, w, h, alpha=False):
    """ffmpeg inputs and filter that turn one item into exactly n frames of w x h"""
    px = 'rgba' if alpha else 'yuv420p'
    if 'color' in i:
        return ['-f', 'lavfi', '-t', n / FPS + 1, '-i', f"color=c={i['color'].replace('#', '0x')}:s={w}x{h}:r={FPS}"], f'setsar=1,format={px},trim=end_frame={n},setpts=N/{FPS}/TB'
    f = []
    if 'image' in i:
        src = ['-loop', '1', '-framerate', FPS, '-t', n / FPS + 1, '-i', C / i['image']]
    else:
        p = C / i['src']
        dec = ['-c:v', 'libvpx-vp9'] if alpha and p.suffix == '.webm' else []
        src = [*dec, '-ss', i.get('in', 0), '-t', i['out'] - i.get('in', 0) + 0.2, '-i', p]
        if i.get('reverse'):
            f += [f"trim=end={i['out'] - i.get('in', 0)}", 'reverse']
        f += [f"setpts=(PTS-STARTPTS)/{i.get('speed', 1)}", f'fps={FPS}']
        nf = fr((i['out'] - i.get('in', 0)) / i.get('speed', 1))
        f += ['tpad=stop_mode=clone:stop=-1', f'trim=end_frame={nf}', 'tpad=stop_mode=clone:stop=-1']
    if i.get('flip'):
        f.append('hflip')
    z, z2 = i.get('zoom', 1), i.get('zoom_to', i.get('zoom', 1))
    zm, x, y = max(z, z2, 1), i.get('x', .5), i.get('y', .5)
    fit = i.get('fit', 'cover')
    ew, eh = math.ceil(w * zm / 2) * 2, math.ceil(h * zm / 2) * 2
    if fit == 'cover':
        f += [f'scale={ew}:{eh}:force_original_aspect_ratio=increase:flags=lanczos', f'crop={ew}:{eh}:(iw-ow)*{x}:(ih-oh)*{y}']
    elif fit == 'contain':
        c = i.get('bg', '#000000').replace('#', '0x') + ('@0' if alpha else '')
        f += [f'scale={w}:{h}:force_original_aspect_ratio=decrease:flags=lanczos', f'pad={w}:{h}:(ow-iw)/2:(oh-ih)*{y}:color={c}']
    else:
        f += [f"split[a][b];[a]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},boxblur=28:2,eq=brightness=-0.12[bg];"
              f"[b]scale={w}:{h}:force_original_aspect_ratio=decrease:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)*{y}"]
    if fit == 'cover' and (zm > 1):
        k = f'({z}+({z2}-{z})*min(on/{max(n - 1, 1)},1))'  # zoom at this frame
        l, t_ = f'(W*{x}*(1-1/{k}))', f'(H*{y}*(1-1/{k}))'
        rr, bb = f'({l}+W/{k})', f'({t_}+H/{k})'
        f += [f"perspective=x0='{l}':y0='{t_}':x1='{rr}':y1='{t_}':x2='{l}':y2='{bb}':x3='{rr}':y3='{bb}':sense=source:eval=frame:interpolation=cubic", f'scale={w}:{h}:flags=lanczos']
    if i.get('grade'):
        f.append(i['grade'])
    if i.get('sharpen', 'src' in i and not alpha):
        f.append('unsharp=5:5:0.35')
    f += ['setsar=1', f'format={px}', f'trim=end_frame={n}', f'setpts=N/{FPS}/TB']
    if i.get('fade_in'):
        f.append(f"fade=t=in:d={i['fade_in']}" + (':alpha=1' if alpha else ''))
    if i.get('fade_out'):
        f.append(f"fade=t=out:st={n / FPS - i['fade_out']}:d={i['fade_out']}" + (':alpha=1' if alpha else ''))
    return src, ','.join(f)


# ---------- picture track
parts, pos, total = [], 0, 0
enc = ['-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', FPS]
for k, i in enumerate(S['main']):
    n = frames(i)
    src, f = picture(i, n, W, H)
    ff(*src, '-filter_complex', f'[0:v]{f}[v]', '-map', '[v]', '-frames:v', n, *enc, T / f'm{k}.mp4')
    i['_at'], i['_n'] = pos / FPS, n
    parts.append(f"file '{T}/m{k}.mp4'")
    pos += n
body = pos
E_ = S.get('end', {'dur': 2.3})
end_n = fr(E_['dur']) if E_ else 0
total = body + end_n
(T / 'm.txt').write_text('\n'.join(parts))
ff('-f', 'concat', '-safe', 0, '-i', T / 'm.txt', '-c', 'copy', T / 'main.mp4')
got = int(probe(T / 'main.mp4')['streams'][0]['nb_frames'])
if got != body:
    sys.exit(f'picture track is {got} frames, expected {body}')

# ---------- text and end card, drawn by the browser
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
fonts = {}
for p in sorted((R / 'fonts').glob('*.woff2')):
    fam, wt = re.match(r'(.+)-latin-(\d+)-normal', p.stem).groups()
    fonts.setdefault(fam, []).append((wt, p))
ST = {
    'outline': dict(font='tiktok-sans', weight=800, size=72, color='#fff', stroke=10, lh=1.22),
    'shadow': dict(font='figtree', weight=800, size=72, color='#fff', shadow='0 2px 6px rgba(0,0,0,.6),0 0 26px rgba(0,0,0,.5)', lh=1.35),
    'box': dict(font='tiktok-sans', weight=700, size=62, color='#111', bg='#fff', lh=1.46),
    'dark': dict(font='tiktok-sans', weight=700, size=62, color='#fff', bg='#111', lh=1.46),
    'sub': dict(font='montserrat', weight=800, size=66, color='#fff', stroke=9, shadow='0 4px 14px rgba(0,0,0,.45)', lh=1.2),
    'plain': dict(font='figtree', weight=600, size=64, color='#fff', lh=1.3),
}
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;')
used, divs, meta = set(), [], []
for k, t in enumerate(S.get('texts', [])):
    o = {**ST[t.get('style', 'outline')], **t}
    used.add((o['font'], str(o['weight'])))
    a, b = o.get('at', 0), o.get('to', o.get('at', 0) + o['dur'] if 'dur' in o else body / FPS)
    al = o.get('align', 'center')
    w_, l_ = o.get('width', 920), o.get('left', (W - o.get('width', 920)) // 2)
    css = f"left:{l_}px;width:{w_}px;text-align:{al};font:{o['weight']} {o['size']}px/{o['lh']} '{o['font']}','Noto Color Emoji';color:{o['color']};letter-spacing:{o.get('spacing', 0)}px;"
    css += f"text-transform:{'uppercase' if o.get('upper') else 'none'};text-shadow:{o.get('shadow', 'none')};"
    ty = 'translateY(0)'
    if 'mid' in o: css += f"top:{o['mid']}px;"; ty = 'translateY(-50%)'
    elif 'bottom' in o: css += f"top:{o['bottom']}px;"; ty = 'translateY(-100%)'
    else: css += f"top:{o.get('top', 700)}px;"
    sp = ''
    if o.get('stroke'): sp += f"-webkit-text-stroke:{o['stroke']}px {o.get('stroke_color', '#000')};paint-order:stroke fill;stroke-linejoin:round;"
    if o.get('bg'): sp += f"background:{o['bg']};padding:{o.get('pad', '.13em .38em .17em')};border-radius:{o.get('round', .2 * o['size']):.0f}px;-webkit-box-decoration-break:clone;box-decoration-break:clone;"
    raw = o.get('html') or esc(o['text']).replace('\n', '<br>')
    if o.get('anim') in ('words', 'type') and not o.get('html'):
        toks, c = [], 0
        for ln in o['text'].split('\n'):
            row = []
            for w in (ln.split(' ') if o['anim'] == 'words' else list(ln)):
                row.append(f'<b data-i="{c}" style="font-weight:inherit">{esc(w) if w != " " else "&nbsp;" if o["anim"] == "type" else " "}</b>'); c += 1
            toks.append((' ' if o['anim'] == 'words' else '').join(row))
        raw = '<br>'.join(toks)
    divs.append(f'<div class=t id=t{k} data-ty="{ty}" style="{css}{o.get("css", "")}"><span class=s style="{sp}">{raw}</span></div>')
    meta.append(dict(a=fr(a), b=fr(b), anim=o.get('anim', 'none'), out=o.get('out', 'none'), rot=o.get('rotate', 0),
                     wt=[fr(x) for x in o.get('word_times', [])], sp=o.get('type_dur', min(1.2, (b - a) * .5)), hl=o.get('hl'), col=o['color'], size=o['size'], lh=o['lh'],
                     lines=(o['text'].count('\n') + 1 if 'text' in o and '\n' in o['text'] and o.get('keep_lines', True) else 0)))
faces = lambda want: ''.join(f"@font-face{{font-family:'{f}';font-weight:{w};src:url(data:font/woff2;base64,{b64(p)})}}" for f, l in fonts.items() for w, p in l if (f, w) in want)
for f, w in used:
    if not any(w == x for x, _ in fonts.get(f, [])): sys.exit(f'no font {f} {w}; have {[(a, [x for x, _ in b]) for a, b in fonts.items()]}')
base = '*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative}.t{position:absolute;white-space:pre-wrap;display:none}'
js = """
const M=%s,FPS=%d;
function draw(f){let sig='';M.forEach((m,k)=>{const d=document.getElementById('t'+k),on=f>=m.a&&f<m.b;let s='';
 if(on){const n=f-m.a;let sc=1,op=1,dy=0;
  if(m.anim=='pop'){const q=[.6,.82,1,1.07,1.04,1.01,1];sc=q[Math.min(n,6)];op=Math.min(1,(n+1)/3)}
  if(m.anim=='fade')op=Math.min(1,(n+1)/8);
  if(m.anim=='rise'){const p=Math.min(1,(n+1)/9),e=1-Math.pow(1-p,3);op=p;dy=(1-e)*46}
  if(m.out=='fade')op*=Math.min(1,(m.b-f)/8);
  let w=-1;
  if(m.anim=='words'||m.anim=='type'){const B=[...d.querySelectorAll('b')];
   if(m.anim=='words')w=m.wt.length?m.wt.filter(x=>x<=f).length:Math.floor(n/5)+1;else w=Math.ceil((n+1)/(m.sp*FPS)*B.length);
   w=Math.min(w,B.length);B.forEach((b,i)=>{b.style.visibility=i<w?'visible':'hidden';b.style.color=m.hl&&i==w-1?m.hl:''})}
  d.style.display='block';d.style.opacity=op;d.style.transform=d.dataset.ty+` translateY(${dy}px) rotate(${m.rot}deg) scale(${sc})`;
  s=[k,sc,op.toFixed(3),dy.toFixed(1),w].join(',')}
 else d.style.display='none';sig+=s+'|'});return sig}
""" % (json.dumps(meta), FPS)
(T / 'o.html').write_text(f"<!doctype html><meta charset=utf8><style>{faces(used)}{base}</style>{''.join(divs)}<script>{js}</script>")
B = dict(logo=R / 'brand/expert-stone-logo.png', accent='#c5a059', phone='(702) 605-6528', license='License NV-0088050', area='Las Vegas, NV', headline='Natural stone repair<br>& restoration')
if E_:
    B.update({k: v for k, v in E_.items() if k != 'dur'})
    (T / 'e.html').write_text(f"""<!doctype html><meta charset=utf8><style>{faces({('playfair-display', '600'), ('inter', '700'), ('inter', '500')})}*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#14120f;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font-family:inter}}
img{{width:620px;margin-bottom:70px}}h1{{font:600 76px/1.15 'playfair-display';margin:0 70px}}i{{width:130px;height:4px;background:{B['accent']};margin:54px}}
.p{{font-size:72px;font-weight:700;color:{B['accent']}}}.l{{font-size:36px;font-weight:500;margin-top:30px;color:#d8d2c6}}</style>
<img src="data:image/png;base64,{b64(B['logo'])}"><h1>{B['headline']}</h1><i></i><div class=p>{B['phone']}</div><div class=l>{B['license']} &nbsp;·&nbsp; {B['area']}</div>""")
node = f"""const{{chromium}}=require('playwright'),fs=require('fs');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});p.on('console',m=>console.log(m.text()));
await p.goto('file://{T}/o.html');await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>M.forEach((m,k)=>{{if(!m.lines)return;const d=document.getElementById('t'+k);draw(Math.min(m.b-1,m.a+30));const s=d.querySelector('.s');let z=parseFloat(getComputedStyle(d).fontSize);const lines=()=>new Set([...s.getClientRects()].map(r=>Math.round(r.top/8))).size;while(z>46&&lines()>m.lines){{z-=2;d.style.fontSize=z+'px';d.style.lineHeight=m.lh}}if(z<m.size)console.log('note: text '+k+' shrunk to '+z+'px to keep its lines')}}));
const box=await p.evaluate(()=>M.map((m,k)=>{{draw(Math.min(m.b-1,m.a+30));const r=[...document.getElementById('t'+k).querySelector('.s').getClientRects()];return [Math.min(...r.map(q=>q.left)),Math.min(...r.map(q=>q.top)),Math.max(...r.map(q=>q.right)),Math.max(...r.map(q=>q.bottom))].map(Math.round)}}));
fs.writeFileSync('{T}/box.json',JSON.stringify(box));
let last=null,n=0;const seen={{}};for(let f=0;f<{body};f++){{const s=await p.evaluate(f=>draw(f),f);if(!(s in seen)){{seen[s]='{T}/s'+(n++)+'.png';await p.screenshot({{path:seen[s],omitBackground:true}})}}fs.symlinkSync(seen[s],'{T}/o'+String(f).padStart(5,'0')+'.png')}}
{f"await p.goto('file://{T}/e.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{T}/e.png'}});" if E_ else ''}await b.close()}})()"""
print(run('node', '-e', node).stdout.strip() or '', end='')
boxes = json.loads((T / 'box.json').read_text())
for t, bx in zip(S.get('texts', []), boxes):
    if bx[0] < 40 or bx[2] > 1040 or bx[1] < 120 or bx[3] > 1640:
        print('  note: text near the edge', bx, repr((t.get('text') or t.get('html', ''))[:40]))

# ---------- layers, text and end card on the picture track
inp, fc, cur = ['-i', T / 'main.mp4'], [], '0:v'
k = 1
for L in S.get('layers', []):
    w, h = L.get('w', W), L.get('h', H)
    n = fr(L['dur']) if 'dur' in L else frames(L)
    L.setdefault('out', L.get('in', 0) + n / FPS * L.get('speed', 1)) if 'src' in L else None
    src, f = picture({**L, 'dur': n / FPS}, n, w, h, alpha=True)
    inp += src
    me = k; k += 1
    if L.get('radius'):
        from PIL import Image, ImageDraw
        m = Image.new('L', (w * 2, h * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), L['radius'] * 2, fill=255)
        m.resize((w, h), Image.LANCZOS).save(T / f'r{me}.png'); inp += ['-loop', '1', '-framerate', FPS, '-t', n / FPS + 1, '-i', T / f'r{me}.png']
        fc.append(f'[{me}:v]{f}[q{me}];[{k}:v]format=gray[r{me}];[q{me}][r{me}]alphamerge[l{me}]'); k += 1
    else:
        fc.append(f'[{me}:v]{f}[l{me}]')
    at = fr(L.get('at', 0)) / FPS
    op = f",colorchannelmixer=aa={L['opacity']}" if 'opacity' in L else ''
    x, y = str(L.get('left', 0)), str(L.get('top', 0))
    if L.get('slide'):
        e = f'pow(1-min((t-{at})/0.28,1),3)'
        x, y = {'up': (x, f'({y})+{H}*{e}'), 'down': (x, f'({y})-{H}*{e}'), 'left': (f'({x})-{W}*{e}', y), 'right': (f'({x})+{W}*{e}', y)}[L['slide']]
    if L.get('pop'):
        op += f",scale=w='2*trunc({w}*min(1,0.55+2.9*t)/2)':h='2*trunc({h}*min(1,0.55+2.9*t)/2)':eval=frame"
        x, y = f'({x})+({w}-w)/2', f'({y})+({h}-h)/2'
    fc.append(f"[l{me}]null{op},setpts=PTS+{at}/TB[p{me}];[{cur}][p{me}]overlay=x='{x}':y='{y}':format=auto:eof_action=pass:enable='between(n,{fr(L.get('at', 0))},{fr(L.get('at', 0)) + n - 1})'[c{me}]")
    cur = f'c{me}'
inp += ['-framerate', FPS, '-i', T / 'o%05d.png']
fc.append(f'[{cur}][{k}:v]overlay=format=auto:eof_action=pass,format=yuv420p,setsar=1,setpts=N/{FPS}/TB,settb=AVTB[v0]'); k += 1
if E_:
    inp += ['-loop', '1', '-framerate', FPS, '-t', end_n / FPS, '-i', T / 'e.png']
    fc.append(f"[{k}:v]format=yuv420p,setsar=1,trim=end_frame={end_n},setpts=N/{FPS}/TB,settb=AVTB,fade=t=in:d={E_.get('fade', 0.2)}[v1];[v0][v1]concat=n=2:v=1[vo]")
else:
    fc.append('[v0]null[vo]')

# ---------- sound
ain, ac, lab = [], [], []


def tempo(s):
    o = []
    while s > 2: o.append('atempo=2'); s /= 2
    while s < .5: o.append('atempo=0.5'); s *= 2
    return ','.join(o + [f'atempo={s:.5f}'])


def add(path, a, b, at, gain=0, fi=0, fo=0, speed=1, mute=(), length=None):
    j = len(ain) // 2; ain.extend(['-i', str(path)])
    d = length or (b - a) / speed
    f = f'[{j}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo'
    if speed != 1: f += ',' + tempo(speed)
    f += f',apad,atrim=duration={d:.5f},volume={gain}dB'
    for m in mute: f += f",volume=0:enable='between(t,{m[0]},{m[1]})'"
    f += f',afade=t=in:d={max(fi, .004)},afade=t=out:st={max(0, d - max(fo, .008)):.5f}:d={max(fo, .008)}'
    ms = at * 48000
    ac.append(f + f',adelay={int(round(ms))}S:all=1[a{j}]'); lab.append(f'[a{j}]')


for i in S['main'] + [dict(l, _at=l.get('at', 0), _layer=1) for l in S.get('layers', []) if l.get('sound')]:
    if 'src' in i and i.get('sound', S.get('clip_sound', True)) and not i.get('reverse') and has_audio(C / i['src']):
        add(C / i['src'], i.get('in', 0), i['out'], i['_at'], i.get('gain_db', 0), i.get('sound_fade_in', 0), i.get('sound_fade_out', 0), i.get('speed', 1))
for s in S.get('sound', []):
    b = s.get('out') or float(probe(C / s['src'])['format']['duration'])
    add(C / s['src'], s.get('in', 0), b, s.get('at', 0), s.get('gain_db', 0), s.get('fade_in', 0), s.get('fade_out', .05), s.get('speed', 1), s.get('mute', ()))
L_ = total / FPS
if lab:
    fo = E_.get('sound_fade', .5) if E_ else .15
    st = (L_ - fo) if (not E_ or S.get('music_under_end', True)) else body / FPS
    # a silent track of the exact length leads the mix, so the mix always ends
    ac.append(f'anullsrc=r=48000:cl=stereo,atrim=duration={L_:.5f}[z];[z]' + ''.join(lab) + f'amix=inputs={len(lab) + 1}:normalize=0:duration=first,afade=t=out:st={st:.4f}:d={fo}[m]')
    ff(*ain, '-filter_complex', ';'.join(ac), '-map', '[m]', '-t', f'{L_:.5f}', '-c:a', 'pcm_f32le', T / 'mix.wav')
    lufs = lambda p: float(re.findall(r'I:\s+(-?[\d.]+|-inf) LUFS', subprocess.run(['ffmpeg', '-v', 'info', '-i', str(p), '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
    g, tgt = 0, S.get('lufs', -14)
    for _ in range(4):
        ff('-i', T / 'mix.wav', '-af', f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.74:attack=3:release=80:level=0,aresample=48000', '-c:a', 'pcm_s16le', T / 'fin.wav')
        now = lufs(T / 'fin.wav')
        if now == float('-inf') or abs(tgt - now) < .25 or g > 30: break
        g += tgt - now
else:
    ff('-f', 'lavfi', '-t', L_, '-i', 'anullsrc=r=48000:cl=stereo', T / 'fin.wav'); now = None
out = C / 'out' / f"{S['id']}.mp4"; out.parent.mkdir(exist_ok=True)
ff(*inp, '-i', T / 'fin.wav', '-filter_complex', ';'.join(fc), '-map', '[vo]', '-map', f'{k + (1 if E_ else 0)}:a', '-frames:v', total,
   '-c:v', 'libx264', '-crf', 26 if DRAFT else 17, '-preset', 'veryfast' if DRAFT else 'medium', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
   '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out)
j = probe(out); v = next(s for s in j['streams'] if s['codec_type'] == 'video')
print(out, f"{int(v['nb_frames']) / FPS:.2f}s", f"{v['width']}x{v['height']}", f"{os.path.getsize(out) / 1e6:.1f} MB", f'{now} LUFS' if now is not None else 'no sound')
subprocess.run(['rm', '-rf', str(T)])
