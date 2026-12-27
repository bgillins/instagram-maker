#!/usr/bin/env python3
"""Cut Muse clips to the finished voiceover: captions, key terms, labels, end card, music.
  python3 muse/cut.py <id>     reads muse/<id>.edl.json, clips in build/muse/<id>/, writes out/<id>.muse.mp4"""
import json,subprocess as sp,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent.parent;A=R.parent.parent/'tools/anim/assets';MUS=R.parent/'rexpro-etch-guard/assets/music/bed.mp3'
i=sys.argv[1];C=R/'build/muse'/i;E=json.loads((R/'muse'/f'{i}.edl.json').read_text());V=json.loads((R/'build'/f'{i}.json').read_text());D=V['dur'];W,H=1080,1920
AMB='#fab314';INK='#171717';CREAM='#faf5ea'
F=lambda w,s:ImageFont.truetype(str(A/f'Rubik-{w}.ttf'),s)
def label():
    im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);s=Image.open(A/'shield.png').convert('RGBA');s.thumbnail((78,88));im.alpha_composite(s,(52,132))
    for t,w,z,y in(('Busy B Answers',700,34,136),('Dramatization',500,28,178)): d.text((144,y),t,font=F(w,z),fill='white',stroke_width=3,stroke_fill=(0,0,0,150))
    im.save(C/'label.png')
def card():
    im=Image.new('RGBA',(W,H),(0,0,0,70));d=ImageDraw.Draw(im);d.rounded_rectangle((80,520,1000,1290),44,fill=CREAM)
    g=Image.open(A/'logo-h.png').convert('RGBA');g=g.crop(g.getbbox());g=g.resize((800,round(g.height*800/g.width)),Image.LANCZOS);im.alpha_composite(g,(140,580));y=580+g.height+44
    for t,w,z,c in(('Built and sponsored by Busy B',700,42,INK),('Commercial cleaning in Las Vegas and Henderson',500,33,'#444')): d.text((540,y),t,font=F(w,z),fill=c,anchor='ma');y+=z+24
    d.rounded_rectangle((150,1070,930,1240),36,fill=AMB);d.text((540,1088),'busybnv.com',font=F(800,66),fill=INK,anchor='ma');d.text((540,1172),'(702) 330-1300',font=F(600,44),fill=INK,anchor='ma');im.save(C/'card.png')
def ass():
    tc=lambda t:'%d:%02d:%05.2f'%(t//3600,t//60%60,t%60);L=[];c=[]
    for w in V['words']:
        if c and (len(' '.join(x['w'] for x in c))+len(w['w'])>19 or w['a']-c[-1]['b']>.4 or c[-1]['w'][-1] in '.?!'): L.append(c);c=[]
        c.append(w)
    L.append(c);ev=[]
    for n,x in enumerate(L):
        end=min(x[-1]['b']+.3,L[n+1][0]['a'] if n+1<len(L) else D)
        for k,w in enumerate(x):
            a=w['a'];b=x[k+1]['a'] if k+1<len(x) else end
            ev.append(f"Dialogue: 0,{tc(a)},{tc(b)},Cap,,0,0,0,,"+' '.join(('{\\c&H14B3FA&}'+z['w']+'{\\c&HFFFFFF&}') if q==k else z['w'] for q,z in enumerate(x)))
    for t in E.get('terms',[]): ev.append(f"Dialogue: 1,{tc(t['a'])},{tc(t['b'])},Term,,0,0,0,,{{\\fad(120,120)\\pos(540,{t.get('y',300)})}}{t['text']}")
    (C/'cap.ass').write_text(f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Cap,Rubik Light,82,&H00FFFFFF,&H00FFFFFF,&H00171717,&H80000000,0,0,0,0,100,100,0,0,1,6,2,2,60,60,470,1
Style: Term,Rubik Light,62,&H00FFFFFF,&H00FFFFFF,&H00171717,&H00171717,-1,0,0,0,100,100,0,0,3,20,0,8,60,60,300,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""+'\n'.join(ev)+'\n')
def main():
    import shutil;(R/'build/fonts').mkdir(exist_ok=True);shutil.copy(A/'Rubik-800.ttf',R/'build/fonts')
    label();card();ass();S=E['shots'];FR=E.get('fps',24);inp=[];fc=[];t=0
    for n,s in enumerate(S):
        e=S[n+1]['at'] if n+1<len(S) else D;fr=round(e*FR)-round(s['at']*FR);sp_=s.get('speed',1)
        if s.get('blur'): sp_=min(sp_,(float(sp.check_output(['ffprobe','-v','error','-show_entries','stream=duration','-select_streams','v','-of','csv=p=0',str(C/f"{s['clip']}.mp4")]))-s['from']-.15)*FR/fr)   # the end card must outlast the voice
        inp+=['-ss',str(s['from']),'-t',str(fr/FR*sp_+.3),'-i',str(C/f"{s['clip']}.mp4")]
        z=s.get('zoom',1);x=s.get('x',.5);y=s.get('y',.5);bl=',gblur=sigma=14' if s.get('blur') else ''
        fc.append(f"[{n}:v]setpts=(PTS-STARTPTS)/{sp_},fps={FR},scale={round(W*z/2)*2}:{round(H*z/2)*2}:flags=lanczos:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-ow)*{x}:(ih-oh)*{y},unsharp=5:5:0.45{bl},tpad=stop_mode=clone:stop_duration=1,trim=end_frame={fr},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[s{n}]")
    N=len(S);T=V['scenes'][-1]['t0'];inp+=['-loop','1','-framerate',str(FR),'-i',str(C/'label.png'),'-loop','1','-framerate',str(FR),'-i',str(C/'card.png'),'-i',str(R/'build'/f'{i}.wav'),'-stream_loop','-1','-i',str(MUS)]
    fc.append(''.join(f'[s{n}]' for n in range(N))+f'concat=n={N}:v=1:a=0[b]');fc.append(f"[b][{N}:v]overlay=enable='lt(t,{T})':shortest=1[c]");fc.append(f"[{N+1}:v]format=rgba,fade=t=in:st={T}:d=0.35:alpha=1[k];[c][k]overlay=enable='gte(t,{T})':shortest=1[d]")
    fc.append(f"[d]ass={C/'cap.ass'}:fontsdir={R/'build/fonts'},format=yuv420p[v]")
    fc.append(f"[{N+2}:a]loudnorm=I=-16:TP=-1.5:LRA=9,aresample=44100,asplit[w][q];[{N+3}:a]volume=0.30,afade=t=in:d=0.6,afade=t=out:st={D-1.8:.2f}:d=1.8[m];[m][q]sidechaincompress=threshold=0.03:ratio=7:attack=60:release=500[md];[w][md]amix=2:duration=first:normalize=0,apad,alimiter=limit=0.89[a]")
    sp.run(['ffmpeg','-y','-v','error',*inp,'-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-maxrate','4M','-bufsize','8M','-r',str(FR),'-c:a','aac','-b:a','160k','-t',f'{D:.3f}','-movflags','+faststart',str(R/'out'/f'{i}.muse.mp4')],check=True)
main()
