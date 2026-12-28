#!/usr/bin/env python3
"""Planned shots + real cut points in the clips -> muse/<id>.edl.json for cut.py.
fix.json: {"<clip index>.<shot>": {"clip":"1b","from":0.2,"to":4.0,"zoom":1.1,"y":.4}} replaces the source range of one shot.
  "scenes":{"<video id>":{"<scene>":[{"clip","from","to","cue"},...]}} replaces every shot of a scene; cue = the spoken words a shot starts on
  "drop_term":["<clip>.<shot>"] hides a label, "low":[...] moves it down off a face.   python3 edl.py [video number...]"""
import json,re,sys,subprocess,os
import plan,check
FX=json.load(open(plan.P('fix.json'))) if os.path.exists(plan.P('fix.json')) else {}
dur=lambda p:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def cue(i,c,t0,t1):              # when these words are spoken in this scene
    n=lambda w:re.sub(r'[^a-z0-9]','',w.lower());W=[w for w in json.load(open(plan.P(f'../build/{i}.json')))['words'] if t0<=w['a']<t1];c=[n(x) for x in c.split()]
    return next(W[k]['a'] for k in range(len(W)) if [n(w['w']) for w in W[k:k+len(c)]]==c)-.12
def segs(p,want):
    D=dur(p);c=[];E=[]          # snap each planned cut to the nearest detected one, or take them in order when the counts match
    for x in check.cuts(p,.12):
        if not c or x-c[-1]>.3: c.append(x)
    if len(c)==len(want) and max((abs(a-b) for a,b in zip(c,want)),default=0)<2.2: B=[0]+c+[D];return [(B[k],B[k+1]) for k in range(len(B)-1)]
    for w in want:
        n=min(c,key=lambda x:abs(x-w),default=w);E.append(n if abs(n-w)<1.3 else w)
        if abs(n-w)>=1.3: print('  no cut near',p[-40:],w,c)
    B=[0]+E+[D];return [(B[k],B[k+1]) for k in range(len(B)-1)]
for a,v in enumerate(check.V if __name__=='__main__' else []):
    if sys.argv[1:] and str(a+1) not in sys.argv[1:]: continue
    S=[];T=[]
    for c in v['clips']:
        i=(a+1)*100+c['n'];G=segs(check.path(i),[s['at']-c['t0'] for s in c['shots'][1:]])
        for k,(s,g) in enumerate(zip(c['shots'],G)):
            key=f'{i}.{k+1}';f=FX.get(key,{});x,y=(f['from'],f['to']) if 'from' in f else (g[0]+.09,g[1]-.12)
            need=s['end']-s['at'];sp=min(1,round((y-x)/need,3))
            if sp<.7: print('  slow',key,sp)
            S.append(dict(at=s['at'],clip=f.get('clip',str(c['n'])),speed=sp,**{'from':round(x,2)},**{q:f[q] for q in('zoom','x','y') if q in f}))
            if s['term'] and s['k']==0 and key not in FX.get('drop_term',[]):
                e=max(z['end'] for z in c['shots'] if z['scene']==s['scene']);T.append(dict(a=round(s['at']+.5,2),b=round(e-.25,2),text=s['term'],y=1190 if key in FX.get('low',[]) else 300))
    for n,R in FX.get('scenes',{}).get(v['id'],{}).items():   # give one scene its own list of shots
        c=next(c for c in v['clips'] if int(n) in c['scenes']);z=[x for x in c['shots'] if x['scene']==int(n)];t0,t1=z[0]['at'],max(x['end'] for x in z);d=(t1-t0)/len(R)
        at=[t0+k*d if k==0 or 'cue' not in r else cue(v['id'],r['cue'],t0,t1) for k,r in enumerate(R)]+[t1]
        S=[x for x in S if not t0<=x['at']<t1]+[dict(at=round(at[k],2),clip=r['clip'],speed=min(1,round((r['to']-r['from'])/(at[k+1]-at[k]),3)),**{'from':r['from']}) for k,r in enumerate(R)]
    S.sort(key=lambda x:x['at'])
    L=S[-1];end=v['clips'][-1]['t1'];S.append(dict(at=round(end,2),clip=L['clip'],speed=.5,blur=1,zoom=1.2,**{'from':L['from']}))
    json.dump(dict(fps=24,shots=S,terms=T),open(plan.P(v['id']+'.edl.json'),'w'),indent=1);print(v['id'],len(S),'shots',len(T),'labels')
