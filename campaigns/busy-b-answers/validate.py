#!/usr/bin/env python3
"""Checks scripts: python3 validate.py [id ...]   (no ids = all)"""
import json,re,sys,os
H=os.path.dirname(os.path.abspath(__file__));Q={x['id']:x for x in json.load(open(H+'/questions.json'))}
S=set('office lobby corridor restroom kitchen medical warehouse gym classroom conference breakroom retail closet exterior lot night_ext'.split())
A=set('mop flatmop sweep vacuum scrub buff wipe spray glass trash inspect talk think worry wave point meet shake tour walk cart toilet fog extract pressure dust type stock cook empty rag brush wipeglass edges'.split())
W=set('crew0 crew1 crew2 crew3 folk0 folk1 folk2 folk3 folk4 folk5 nurse chef'.split())
F=set('vct lvt carpet tile terrazzo concrete polished epoxy marble rubber quarry'.split())
N=dict(layers=(3,5),timer=(1,1),compare=(2,2),steps=(3,5),cycle=(3,4),ladder=(5,5),calendar=(1,3),bars=(2,4),checklist=(3,6),stat=(1,1),source=(1,1),formula=(3,5),plan=(2,5),doc=(2,5),warning=(2,3),germs=(1,2),extractcut=(1,2),groutcut=(1,2),duct=(1,2),mat=(1,2),trap=(0,3),stain=(0,2),balance=(2,2),dilute=(1,2),end=(0,0),room=(0,2))
I=set('floordrain oil oldspot smear sameknot mixer scrubbrush dumbbell cablebar weightpin skin bottle spray bucket mop flatmop scrubber buffer burnish pad vacuum cart cloth microfiber trash dumpster toilet urinal sink faucet soap paper towel restroom desk chair keyboard computer monitor office door window glass building school kitchen stove hood gym medical van plant clipboard checklist inspect contract quote proposal money coin cost phone calendar schedule clock time crew team janitor porter manager owner client tenant germ virus bacteria shield star quality check cross no warn danger glove hand drop water sun heat temp dust dirt residue sticky leaf green bleach vinegar chemical stripper wax finish sds binder box duct vent hepa air light concrete carpet tile grout lvt vct vinyl plank insurance bond blood software sign'.split())
L=set('concrete adhesive vct lvt core print finish dirt water carpet backing foam tile wood skin oil'.split())
SRC={'APPA','EPA','CDC','OSHA','Carpet and Rug Institute','RFCI','ISSA','Bureau of Labor Statistics','Clark County, Nevada'}
BAN=[r"—|–",r"in today'?s video",r"dive in",r"game.?changer",r"here'?s the thing",r"\bguarantee",r"\bcertified\b",r"\blicen[cs]ed\b",r"\$\d",r"\bstudies show\b",r"\bresearch shows\b",r"\blysol\b|\bclorox\b|\bwindex\b|\bswiffer\b|\bzep\b|\bgojo\b|\bpurell\b|\bmagic eraser\b|\bfabuloso\b|\bbona\b",r"NFPA",r"\bpercent\b|%",r"landscap"]
FACTS=open(H+'/FACTS.md').read();URLS=set(re.findall(r'https?://[^\s)]+',FACTS))
nw=lambda s:re.sub(r'[^a-z0-9 ]+',' ',s.lower().replace("'",'').replace('’','')).split()
def check(i):
    e=[]
    try:d=json.load(open(f'{H}/scripts/{i}.json'))
    except Exception as x:return [str(x)]
    q=Q.get(i)
    if not q:return ['unknown id']
    if d.get('id')!=i or d.get('q')!=q['q']:e.append('id/q mismatch')
    for k in('title','caption','tags','also','sources','scenes'):
        if not d.get(k):e.append('missing '+k)
    if len(d.get('title',''))>70:e.append('title>70')
    for s in d.get('sources',[]):
        if s['url'] not in URLS:e.append('source url not in FACTS: '+s['url'])
    sc=d['scenes'];tot=sum(len(s.get('say','')) for s in sc)
    if not 1750<=tot<=2750:e.append(f'say total {tot} (want 1750-2150, up to 2750 when the answer needs it)')
    if not 14<=len(sc)<=21:e.append(f'{len(sc)} scenes')
    a,b=nw(q['q']),nw(sc[0]['say'])
    if b[:len(a)]!=a:e.append('scene 1 must start with the exact question')
    if sc[-1]['kind']!='end' or 'busybnv dot com' not in sc[-1]['say'].lower():e.append('end scene')
    rooms=0;pk=None;run=0;used=set()
    for n,s in enumerate(sc,1):
        p=f'scene {n}: ';k=s.get('kind');it=s.get('items',[]);say=s.get('say','')
        if k not in N:e.append(p+f'kind {k}');continue
        if not N[k][0]<=len(it)<=N[k][1]:e.append(p+f'{k} has {len(it)} items, want {N[k]}')
        if not 45<=len(say)<=200:e.append(p+f'say {len(say)} chars')
        if s.get('src') and s['src'] not in SRC:e.append(p+'src '+s['src'])
        if s.get('src'):used.add(s['src'])
        if len(s.get('title',''))>26:e.append(p+'title>26')
        if k=='room':
            rooms+=1;run+=1
            if s.get('set') not in S:e.append(p+f"set {s.get('set')}")
            if s.get('act') not in A:e.append(p+f"act {s.get('act')}")
            if s.get('who') and s['who'] not in W:e.append(p+'who '+s['who'])
            if s.get('floor') and s['floor'] not in F:e.append(p+'floor '+s['floor'])
            if s.get('act')=='toilet' and s['set']!='restroom':e.append(p+'toilet needs restroom')
            if s.get('act')=='cook' and s['set']!='kitchen':e.append(p+'cook needs kitchen')
            if s.get('act')=='pressure' and s['set'] not in('exterior','lot','night_ext'):e.append(p+'pressure needs exterior/lot')
            if run>3:e.append(p+'4 rooms in a row')
        else:
            run=0
            if k==pk and k not in('trap','stain'):e.append(p+'same explainer twice in a row')
        pk=k;pos=0;w=nw(say)
        for t in it:
            if len(t.get('text',''))>(30 if k=='source' else 24):e.append(p+'text too long: '+t['text'])
            if len(t.get('sub',''))>34:e.append(p+'sub too long: '+t['sub'])
            if k=='layers' and t.get('icon') not in L:e.append(p+f"layer icon {t.get('icon')}")
            elif t.get('icon') and k!='layers' and t['icon'] not in I:e.append(p+'icon '+t['icon'])
            if k in('compare','steps','cycle','plan') and not t.get('icon'):e.append(p+'needs icon: '+t['text'])
            if k!='source':
                c=nw(t.get('cue',''));f=[j for j in range(pos,len(w)-len(c)+1) if c and w[j:j+len(c)]==c]
                if not f:e.append(p+f"cue not found in order: {t.get('cue')!r}")
                else:pos=f[0]
        for r in BAN:
            if re.search(r,say+' '+' '.join(t.get('text','')+' '+t.get('sub','') for t in it),re.I):e.append(p+'banned: '+r)
    if not 5<=rooms<=11:e.append(f'{rooms} room scenes (want 5-11)')
    if sum(bool(s.get('chapter')) for s in sc)>4:e.append('too many chapters')
    if '—' in d.get('caption','')+d.get('title',''):e.append('em dash in caption/title')
    return e
if __name__=='__main__':
    ids=sys.argv[1:] or sorted(f[:-5] for f in os.listdir(H+'/scripts') if f.endswith('.json'));bad=0
    for i in ids:
        e=check(i)
        if e:bad+=1;print(i);[print('   ',x) for x in e]
    print(f'{len(ids)-bad}/{len(ids)} ok');sys.exit(bad>0)
