#!/usr/bin/env python3
"""Second takes: whole clips that failed (index as is) and single shots that looked wrong (saved as <clip>b.mp4)."""
import json,copy
import plan
R={107:[(5,'Shelf in a supply closet with loose white paper rolls and plain white refill bottles, {marcus} sets one more roll on it. Slow slide')],
306:[(5,'Close-up of a gloved hand with a damp cloth gently wiping a plain treadmill console, a blank dark screen in an unmarked black frame, seen from the side. Slow slide')],
401:[(5,'Macro of a white painted wooden baseboard near the floor: a flat dried-on grey film with drip marks and splash spots along its lower face. Slow slide')],
705:[(5,'Close-up of a hand in a blue glove pouring clear pale-blue liquid cleaner from a plain white jug into a clear measuring cup held at eye level. Slow push-in'),(4,'The blue-gloved hand tips the measuring cup of pale-blue liquid into a plastic bucket of clear water. Close-up')],
807:[(5,'Low close-up of two ordinary flat-soled leather shoes wiping back and forth on a thick dark entry mat at the shop door, sand falling into the fibres')],
1002:[(5,'{ray} stands holding one single garden hose and sprays water on the black puddle in one steady stream. Medium shot, slow push-in')],
1006:[(4,'{ray} scrubs the concrete ground with a long-handled stiff broom in circles, brown foam spreading around the bristles, he nods. Slow orbit'),(4,'Extreme close-up of the broom bristles on the concrete, thick with brown foam. Low angle')],
1103:[(5,'Extreme close-up of a flat vertical window pane backlit by low sun, a hazy dried film with fine dust specks stuck on the glass, street blurred behind. Slow slide')]}
ids=json.load(open(plan.P('ids.json')));V=plan.plan();o=[]
def add(i,v,c):
    p,m=plan.prompt(v,c,ids);o.append(dict(index=i,params=dict(model='muse_video_2_0',mode='generate',duration=c['dur'],aspect_ratio='9:16',medias=m,prompt=p)))
for i in (501,804,808): v=V[i//100-1];add(i,v,v['clips'][i%100-1])
for i,S in R.items():
    v=V[i//100-1];c=copy.deepcopy(v['clips'][i%100-1]);t=0;c['t0']=0;c['shots']=[]
    for d,x in S: c['shots'].append(dict(text=x,at=t,end=t+d));t+=d
    c['dur']=t;add(i,v,c)
json.dump(dict(requests=o),open(plan.P('retakes.requests.json'),'w'),indent=1);print(len(o),sum(x['params']['duration'] for x in o))
