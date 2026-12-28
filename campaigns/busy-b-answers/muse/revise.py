#!/usr/bin/env python3
"""Add or change scenes in a finished Muse video and keep the rest of its footage.
REV: new scene -> old scene (footage from muse/v1/<id>.edl.json), or new clips. Scene numbers are the new script's.
  python3 revise.py clips   -> revise.requests.json      python3 revise.py edl   -> <id>.edl.json"""
import json,sys,math,plan,edl
P=plan.P
REV={
'why-does-my-bathroom-smell-like-sewage':dict(n=2,keep={**{k:k for k in range(12)},**{k:k-4 for k in range(16,20)}},
 clips=[(9,'restmen',{12:['{greg} stands in a men\'s restroom beside a row of white urinals, sniffs and frowns, looking down at the floor. Slow push-in','Close-up from floor height: clean water sits visible inside a round chrome floor drain, then focus moves to the tile grout lines beside it. Slow slide'],
   13:['Macro along square floor tiles with recessed darkened grout lines under a urinal, small clear drops landing on the tile. Slow glide','Extreme macro of a yellowish liquid drop sinking into a porous sandy grout line between two glazed tiles. Slow push-in']}),
  (10,'restmen',{14:['{greg} kneels beside the round floor drain and leans in to sniff, considering. Slow push-in','{greg} crouches by the base of a urinal, sniffs and pulls his head back sharply, nose wrinkled. Slow orbit'],
   15:['{coworker} kneels and scrubs dark grout lines with a stiff long-bristled hand brush, clear foam along the lines. Close tracking shot','{coworker} guides a wet vacuum floor tool over the wet tile, lifting the dirty water and leaving clean grout lines. Low close-up, tracking']}),
  (11,'restmen',{100:['Low macro glide along stained, darkened grout lines between small square floor tiles under a white urinal'],101:['{greg} crouches with a small flashlight and looks closely at the grout lines on a restroom floor, nodding. Slow push-in']})],
 extra={0:(11,100),19:(11,101)},terms={12:'Drain full? Check the grout',13:'Grout soaks it up',14:'Sewer smell: drain. Ammonia smell: grout',15:'Enzyme cleaner, time, rinse'}),
'how-to-clean-gym-equipment':dict(n=3,keep={**{k:k for k in range(6)},**{k:k-2 for k in range(8,18)}},
 clips=[(9,'gym',{5:['','Close-up of two fingers pressing into a smooth new black vinyl bench pad, the supple vinyl dents softly and springs back. Slow push-in'],
   6:['Close-up of clear liquid cleaner sprayed onto black bench vinyl, drying into dull pale patches. Slow slide','Extreme macro of dried-out dull black vinyl, a hairline crack slowly opening along a seam as the pad flexes. Slow push-in']}),
  (10,'gym',{7:['{cleaner} and {malik} at the gym front desk turn a plain white spray bottle around and read the back label together. Slow orbit','Close-up of a finger in a blue nitrile glove moving slowly down the blurred small print on the back of a plain white bottle. Slow push-in']})],
 extra={},terms={6:'Alcohol dries out vinyl',7:'Read the ingredients'})}
def scenes(i): return [(x['t0'],x['t1']) for x in json.load(open(P(f'../build/{i}.json')))['scenes']]
def clip(i,r,num,st,S):
    t=scenes(i);c=dict(n=num,set=st,shots=[]);o=0
    for sc,sh in S.items():
        a,b=t[sc] if sc<100 else (0,4.5)
        for k,x in enumerate(sh):
            d=(b-a)/len(sh)
            if x: c['shots'].append(dict(scene=sc,k=k,text=x,at=o,end=o+d,len=d));o+=d
    c['t0']=0;c['dur']=max(4,math.ceil(o+.2));return c
if __name__=='__main__':
    ids=json.load(open(P('ids.json')));out=[]
    for i,r in REV.items():
        cl=[clip(i,r,*c) for c in r['clips']]
        if sys.argv[1]=='clips':
            for c in cl:
                p,m=plan.prompt(dict(id=i),c,ids);out.append(dict(index=r['n']*100+c['n'],params=dict(model='muse_video_2_0',mode='generate',duration=c['dur'],aspect_ratio='9:16',medias=m,prompt=p)))
            continue
        V1=json.load(open(P(f'v1/{i}.edl.json')));old=json.load(open(P('times.json')))[i];t=scenes(i);S=[];T=[];src={}
        for c in cl:
            G=edl.segs(P(f"../build/muse/{i}/{c['n']}.mp4"),[s['at'] for s in c['shots'][1:]])
            for s,g in zip(c['shots'],G): f=edl.FX.get(f"{r['n']}{c['n']:02d}.{c['shots'].index(s)+1}",{});src[s['scene'],s['k']]=dict(clip=f.get('clip',str(c['n'])),a=f.get('from',g[0]+.09),b=f.get('to',g[1]-.12))
        sh=V1['shots'];ends=[z['at'] for z in sh[1:]]+[1e9]
        for n,(a,b) in enumerate(t[:-1]):
            L=[]
            if n in r['keep']:
                oa,ob=old[r['keep'][n]]
                for z,e in zip(sh,ends):
                    if oa-.06<=z['at']<ob-.06: L.append(dict(clip=z['clip'],a=z['from'],b=z['from']+(e-z['at'])*z['speed'],**{q:z[q] for q in('zoom','x','y') if q in z}))
                for z in V1['terms']:
                    if oa-.06<=z['a']<ob and n not in r['terms']: k=(b-a)/(ob-oa);T.append(dict(z,a=round(a+(z['a']-oa)*k,2),b=round(a+(z['b']-oa)*k,2)))
            for k in range(3):
                if (n,k) in src: L[k:k+1]=[dict(src[n,k])] if k<len(L) else [dict(src[n,k])]
            if n in r['extra']: L.append(dict(src[r['extra'][n][1],0]))
            assert L,(i,n)
            d=(b-a)/len(L)
            for k,z in enumerate(L):
                x,y=z.pop('a'),z.pop('b');sp=min(1,round((y-x)/d,3));S.append(dict(z,at=round(a+k*d,2),speed=sp,**{'from':round(x,2)}))
                if sp<.75: print('  slow',i,n,k,sp)
            if n in r['terms']: T.append(dict(a=round(a+.5,2),b=round(b-.25,2),text=r['terms'][n],y=1190 if f'{n}' in edl.FX.get('low_'+i,[]) else 300))
        S.append(dict(at=round(t[-1][0],2),clip=S[-1]['clip'],speed=.5,blur=1,zoom=1.2,**{'from':S[-1]['from']}))
        json.dump(dict(fps=24,shots=S,terms=sorted(T,key=lambda z:z['a'])),open(P(i+'.edl.json'),'w'),indent=1);print(i,len(S),'shots',len(T),'labels')
    if out: json.dump(dict(requests=out),open(P('revise.requests.json'),'w'),indent=1);print(len(out),'clips',sum(x['params']['duration'] for x in out),'credits')
