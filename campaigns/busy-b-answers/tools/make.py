#!/usr/bin/env python3
"""script JSON -> ElevenLabs voiceover -> timed scenes -> C++ animation -> final MP4 + SRT.
  python3 tools/make.py voice  id ...   voiceover and timing only (cached; re-run is free)
  python3 tools/make.py render id ...   render and mix (voices first if needed)
  python3 tools/make.py finish id ...   mix again from frames already rendered
Env: SCALE (render scale, .667), FPS (24), JOBS (parallel pieces, 1), ENC (x264|nvenc)"""
import base64,hashlib,json,os,re,ssl,subprocess as sp,sys,urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parent.parent;AN=R.parent.parent/'tools/anim';B=R/'build';O=R/'out';MUS=R.parent/'rexpro-etch-guard/assets/music/bed.mp3'
VOICE=os.environ.get('VOICE','iP95p4xoKVk53GoZ742B');MODEL=os.environ.get('MODEL','eleven_turbo_v2_5') # "Chris": warm, down to earth
SAY=[(r'busybnv dot com','busy B N V dot com'),(r'\bBusy B\b','Busy Bee'),(r'\bAPPA\b','Appa')]
SPEED=.94;GAP=.42;LEAD=.25
def spans(ps):
    o=0
    for p in ps: yield o,o+len(p);o+=len(p)+2
def norm(w): return re.sub(r'[^a-z0-9]','',w.lower())
def spoken(t):
    for a,b in SAY: t=re.sub(a,b,t)
    return t
def shown(ws):
    """undo the phonetic spellings for the captions"""
    o=[];i=0
    while i<len(ws):
        n=[norm(x['w']) for x in ws[i:i+6]];tail=re.sub(r'^[\w]+','',ws[min(i+5,len(ws)-1)]['w'])
        if n==['busy','b','n','v','dot','com']: o.append(dict(w='busybnv.com'+tail,a=ws[i]['a'],b=ws[i+5]['b']));i+=6;continue
        w=dict(ws[i])
        if n[0]=='bee' and o and norm(o[-1]['w'])=='busy': w['w']=re.sub('Bee','B',w['w'])
        w['w']=w['w'].replace('Appa','APPA');o.append(w);i+=1
    return o
def tts(text):
    h=hashlib.sha1((VOICE+MODEL+str(SPEED)+text).encode()).hexdigest()[:14];d=B/'vo';d.mkdir(parents=True,exist_ok=True);m,j=d/f'{h}.mp3',d/f'{h}.json'
    if not(m.exists() and j.exists()):
        ca='/root/.ccr/ca-bundle.crt';ctx=ssl.create_default_context(cafile=ca if os.path.exists(ca) else None)
        q=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128',method='POST',headers={'xi-api-key':os.environ.get('ELEVENLABS_API_KEY','proxy-injected'),'Content-Type':'application/json'},
            data=json.dumps(dict(text=text,model_id=MODEL,voice_settings=dict(stability=.5,similarity_boost=.8,style=.1,use_speaker_boost=True,speed=SPEED))).encode())
        with urllib.request.urlopen(q,context=ctx,timeout=180) as r: x=json.loads(r.read());print('  credits',r.headers.get('character-cost'),'characters',len(text))
        m.write_bytes(base64.b64decode(x['audio_base64']));j.write_text(json.dumps(x['alignment']))
    return m,json.loads(j.read_text())
def voice(i):
    s=json.loads((R/'scripts'/f'{i}.json').read_text());parts=[spoken(c['say'].strip()) for c in s['scenes']];text='\n\n'.join(parts);mp3,al=tts(text)
    ch,st,en=al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds'];assert ''.join(ch)==text,'alignment differs from text'
    # cut the take at scene breaks and re-space the scenes, so every picture change lands in a breath
    body=sum(en[p1-1]-st[p0] for p0,p1 in spans(parts))+.24*len(parts);GAP=min(max(.42,(122.5-LEAD-1.9-body)/(len(parts)-1)),.8) # never under two minutes
    pos=0;out=[];words=[];cuts=[];t=LEAD
    for k,p in enumerate(parts):
        a,b=pos,pos+len(p);pos=b+2;sa=st[a];se=en[b-1];nx=st[b+2] if b+2<len(ch) else se+.6;pv=cuts[-1][1] if cuts else 0
        c0=max(sa-.08,pv);c1=min(se+.16,max(nx-.08,se));cuts.append((c0,c1));off=t-c0;ws=[]
        for m in re.finditer(r'\S+',p): ws.append(dict(w=m.group(),a=round(st[a+m.start()]+off,3),b=round(en[a+m.end()-1]+off,3)))
        ws=shown(ws);sc=dict(s['scenes'][k]);sc.pop('say');s0=0 if k==0 else round(t-GAP*.55,3);t+=c1-c0+(GAP if k<len(parts)-1 else 1.9);sc['t0']=s0;out.append(sc)
        nw=[norm(x['w']) for x in ws];last=0;its=[]
        for q,it in enumerate(sc.get('items',[])):
            it=dict(it);cue=[norm(z) for z in spoken(it.pop('cue','') or '').split() if norm(z)];hit=None
            if cue:
                for f in list(range(last,len(nw)))+list(range(last)):
                    if nw[f:f+len(cue)]==cue: hit=f;break
                if hit is None and k!=None: print('  cue not found',i,k,cue)
            if hit is None: at=.3+q*(ws[-1]['b']-s0-.6)/max(len(sc['items']),1)
            else: at=ws[hit]['a']-s0-.12;last=hit
            at=min(at,.6) if q==0 and sc['kind'] in('steps','cycle','compare','ladder','layers','plan') else at;it['at']=round(max(at,.12),3);its.append(it)
        if its: sc['items']=its
        words+=ws
    for k,c in enumerate(out): c['t1']=out[k+1]['t0'] if k<len(out)-1 else round(t,3)
    q=s['q'];q=q[0].upper()+q[1:];q+='' if q.endswith('?') else '?';q=re.sub(r'\b(lvt|lvp|vct|sds|osha|epa|hepa|appa|msds|ph|atp|issa|cdc|usa)\b',lambda m:'pH' if m[0]=='ph' else m[0].upper(),q)
    B.mkdir(exist_ok=True);(B/f'{i}.json').write_text(json.dumps(dict(id=i,question=q,dur=round(t,3),scenes=out,words=words),indent=1))
    f=';'.join(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(b-a-.03,0):.3f}:d=0.03,apad=pad_dur={GAP if n<len(cuts)-1 else 1.9}[a{n}]' for n,(a,b) in enumerate(cuts))
    f+=f";aevalsrc=0:d={LEAD}:s=44100[l];[l]"+''.join(f'[a{n}]' for n in range(len(cuts)))+f'concat=n={len(cuts)+1}:v=0:a=1[o]'
    sp.run(['ffmpeg','-y','-v','error','-i',mp3,'-filter_complex',f,'-map','[o]','-ar','44100',B/f'{i}.wav'],check=True);srt(i,words);print(i,f'{t:.1f}s');return t
def srt(i,ws):
    O.mkdir(exist_ok=True);L=[];c=[]
    for w in ws:
        if c and (len(' '.join(x['w'] for x in c))+len(w['w'])>38 or w['a']-c[-1]['b']>.4 or c[-1]['w'][-1] in '.?!'): L.append(c);c=[]
        c.append(w)
    L.append(c);tc=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
    (O/f'{i}.srt').write_text('\n'.join(f"{n+1}\n{tc(x[0]['a'])} --> {tc(min(x[-1]['b']+.25,L[n+1][0]['a'] if n+1<len(L) else 9e9))}\n{' '.join(z['w'] for z in x)}\n" for n,x in enumerate(L)))
def render(i):
    if not(B/f'{i}.json').exists(): voice(i)
    d=json.loads((B/f'{i}.json').read_text())['dur'];n=int(os.environ.get('JOBS',1));env={**os.environ,'ANIM_ASSETS':str(AN/'assets')};fps=os.environ.get('FPS','24');F=int(d*int(fps));e=[round(F*k/n)/int(fps) for k in range(n+1)]
    def go(k):
        o=B/f'{i}.{k}.mp4'; sp.run([AN/'bin/anim',B/f'{i}.json',o,'--range',str(e[k]),str(e[k+1]),'--fps',fps,'--scale',os.environ.get('SCALE','.667'),'--enc',os.environ.get('ENC','x264')],check=True,env=env,stdout=sp.DEVNULL,stderr=open(B/f'{i}.{k}.log','w'));return o
    with ThreadPoolExecutor(n) as p: fs=list(p.map(go,range(n)))
    (B/f'{i}.txt').write_text(''.join(f"file '{f}'\n" for f in fs));sp.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',B/f'{i}.txt','-c','copy',B/f'{i}.v.mp4'],check=True);finish(i)
def finish(i):
    d=json.loads((B/f'{i}.json').read_text())['dur'];O.mkdir(exist_ok=True)
    fc=f"[1:a]loudnorm=I=-16:TP=-1.5:LRA=9,aresample=44100,asplit[v][k];[2:a]volume=0.30,afade=t=in:d=0.6,afade=t=out:st={d-1.8:.2f}:d=1.8[m];[m][k]sidechaincompress=threshold=0.03:ratio=7:attack=60:release=500[md];[v][md]amix=2:duration=first:normalize=0,alimiter=limit=0.89[a]"
    sp.run(['ffmpeg','-y','-v','error','-i',B/f'{i}.v.mp4','-i',B/f'{i}.wav','-stream_loop','-1','-i',MUS,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-t',f'{d:.3f}','-movflags','+faststart',O/f'{i}.mp4'],check=True);print('done',O/f'{i}.mp4')
if __name__=='__main__':
    f=dict(voice=voice,render=render,finish=finish)[sys.argv[1]]
    for i in sys.argv[2:]: f(i)
