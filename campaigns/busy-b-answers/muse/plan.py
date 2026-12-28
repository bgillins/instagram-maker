#!/usr/bin/env python3
"""january.txt + voiceover timing -> Muse requests and an edit list per video.
  python3 plan.py images   reference photo requests (people and places)
  python3 plan.py clips    clip requests, uses ids.json {ref name: Higgsfield id}
Runs here or in the Higgsfield sandbox (needs times.json, written by `plan.py times`)."""
import json,re,sys,os,math
H=os.path.dirname(os.path.abspath(__file__));P=lambda f:os.path.join(H,f)
CAST=dict(
 cleaner=('the cleaner','a woman in her thirties, dark hair tied back in a low bun, black polo with thin yellow trim, navy work trousers, blue nitrile gloves'),
 coworker=('the second cleaner','a Black man in his thirties, short hair, black polo with thin yellow trim, navy work trousers, blue nitrile gloves'),
 marcus=('Marcus','a Latino man in his mid forties, short dark beard, olive green button-up shirt with rolled sleeves, dark jeans, brown leather shoes'),
 greg=('Greg','a white man in his fifties, short grey hair, clean shaven, light grey button-up shirt, black trousers, black shoes'),
 malik=('Malik','a tall athletic Black man in his late thirties, shaved head, short beard, plain charcoal t-shirt, black track pants, white trainers'),
 andre=('Andre','a Black man in his late fifties, close-cropped grey hair and grey beard, navy knitted jumper over a white collar, khaki trousers'),
 kim=('Kim','a Korean American woman in her thirties, chin-length black bob, teal blouse, cream cardigan, black trousers, flat shoes'),
 tech=('the vet tech','a white woman in her fifties, curly red hair, plain burgundy medical scrubs, white trainers'),
 renee=('Renee','a Black woman in her early forties, natural shoulder-length curls, burgundy blazer over a white top, dark trousers, flat brown shoes'),
 bea=('Bea','a white woman in her sixties, silver hair in a bun, reading glasses, white t-shirt, flour-dusted denim apron, grey trousers'),
 hire=('the new hire','a young man of about twenty-two, wavy sandy hair, white t-shirt, clean denim apron, black trousers'),
 sofia=('Sofia','a Latina woman in her thirties, long wavy dark hair, round tortoiseshell glasses, mustard yellow sweater, blue jeans, white trainers'),
 floorguy=('the flooring installer','a bald white man in his fifties with a thick grey moustache, tan canvas work shirt, dark work trousers with knee pads'),
 sal=('Sal','an Italian American man in his sixties, thick silver hair, white chef jacket with sleeves rolled, long black apron, black trousers'),
 ray=('Ray','a white man in his fifties, brown and grey full beard, dark grey mechanic coveralls, black work boots'),
 owen=('Owen','a white man in his thirties, neat red beard and short red hair, white shirt with rolled sleeves, black barber apron, dark jeans'),
 dana=('Dana','a South Asian woman in her forties, long dark hair in a low ponytail, navy blouse, tailored grey trousers, flat black shoes'),
 theo=('Theo','a white man in his late twenties, short brown hair, clean shaven, light blue shirt, dark chinos, black backpack'),
 winpro=('the window cleaner','an Asian American woman in her forties, black hair in a ponytail, plain light grey long-sleeve work shirt, dark work trousers, tool belt'))
SETS=dict(
 restmen='a commercial men\'s restroom: a row of three white urinals on a white tiled wall, small square pale grey floor tiles with recessed grout lines, a round chrome floor drain',
 office='a small modest nonprofit office suite: white walls, grey carpet tiles, wood desks, a glass front door, a small break room with a steel sink',
 restroom2='a clean commercial office restroom: large pale grey floor tiles with a round chrome floor drain in the middle, white wall tiles, a row of three sinks, grey stall doors',
 officefront='the front lobby of a small modern office: glass front door with a long steel handle, pale stone floor, a wooden reception counter, one elevator with a round button, a short stair with a steel rail, white walls with a light switch',
 gym='an independent neighbourhood gym: black rubber floor, black vinyl benches, a rack of dumbbells, treadmills by a brick wall, big windows',
 corridor2='a long apartment building corridor: warm white walls, tall white painted baseboards, light oak-look hard floor, numberless doors, wall lamps',
 lobby='an apartment building lobby: polished pale stone floor, white baseboards, elevator doors, a bench and a plant, tall windows',
 vetrest='a small veterinary clinic with pale green walls: a staff restroom with a white toilet, and a supply closet with metal shelves of plain bottles',
 culobby='a small credit union lobby: warm wood-look vinyl plank floor, a service counter, white walls, large front windows',
 vcthall='a back office hallway: speckled beige square VCT floor tiles, off-white walls, ceiling light panels, plain doors',
 bakery='a small artisan bakery kitchen: steel prep tables, a big steel mixer with a wire guard, white tiled walls, deck oven, sacks of flour',
 shop='a small street-front retail shop: warm wood-look vinyl plank floor, white walls, big shop window, simple wood shelves',
 restrest='the restroom of a cosy Italian restaurant: small square tan floor tiles with wide recessed grout lines, cream wall tiles, a dark wood door, a wall sconce',
 garage='the front of a two-bay auto repair shop with roll-up doors, a pale concrete apron and a steel storm drain grate near the curb, bright desert daylight',
 barber='a classic barbershop on a quiet shopping street with one huge front window, two leather barber chairs inside, wood and brass details',
 bench='a clean plumber\'s workbench with a pegboard of tools softly out of focus behind it')
LOOK=("Live-action documentary footage on a full-frame cinema camera, natural skin with pores and small imperfections, real fabric creases, true-to-life colour, soft practical light, shallow depth of field, slight handheld breathing, the camera always moving slowly. "
"Real-world physics; hands grip things firmly with five fingers and do one simple action at a time. Unposed behaviour; nobody looks into the lens.")
NO=("Sound: room tone and the real sounds of the action only. No talking to camera, no music. No on-screen text, captions, logos or brand names; paper, screens and labels are blurred and unreadable; all packaging is plain, unbranded and unprinted. "
"No ghost or duplicate objects, no extra or fused fingers, no CGI look, no morphing between shots.")
def plan():
    vids=[];v=c=None
    for l in open(P('january.txt')):
        l=l.rstrip('\n')
        if l.startswith('==='): i,s=[z.strip() for z in l[3:].split('|')];v=dict(id=i,set=s,clips=[]);vids.append(v)
        elif l.startswith('@'):
            m=re.match(r'@ (\d+)-(\d+)(?: \| (\w+))?',l);c=dict(n=len(v['clips'])+1,scenes=list(range(int(m[1]),int(m[2])+1)),set=m[3] or v['set'],shots=[]);v['clips'].append(c)
        elif l.strip():
            n,r=l.split(':',1);r,*t=r.split('##');sh=[z.strip() for z in r.split(' / ')]
            for k,z in enumerate(sh): c['shots'].append(dict(scene=int(n),k=k,of=len(sh),text=z,term=t[0].strip() if t else None))
    T=json.load(open(P('times.json')))
    for v in vids:
        t=T[v['id']];got=[s for c in v['clips'] for s in c['scenes']];assert got==list(range(len(t)-1)),(v['id'],got,len(t))
        for c in v['clips']:
            c['t0'],c['t1']=t[c['scenes'][0]][0],t[c['scenes'][-1]][1];c['dur']=max(4,math.ceil(c['t1']-c['t0']-.1))
            assert {s['scene'] for s in c['shots']}==set(c['scenes']),(v['id'],c['n'])
            for s in c['shots']: a,b=t[s['scene']];s['at']=round(a+(b-a)*s['k']/s['of'],2)
            for a,b in zip(c['shots'],c['shots'][1:]+[None]): a['end']=b['at'] if b else c['t1']
    return vids
def prompt(v,c,ids):
    names=[];[names.append(k) for s in c['shots'] for k in re.findall(r'{(\w+)}',s['text']) if k not in names]
    refs=names+[c['set']];ref=[(k,ids[k]) for k in refs if k in ids];num={k:i+1 for i,(k,_) in enumerate(ref)}
    def f(s):
        for k in names: s=s.replace('{%s}'%k,CAST[k][0])
        return s[0].upper()+s[1:]
    L=[LOOK]
    if names: L.append('Cast, matched exactly to the references in every shot: '+'; '.join(f'{CAST[k][0]} is the person in reference image {num.get(k,"?")}: same face, {CAST[k][1]}' for k in names)+'.')
    L.append(f'Setting (reference image {num[c["set"]]}): {SETS[c["set"]]}.' if c['set'] in num else f'Setting: {SETS[c["set"]]}.')
    for i,s in enumerate(c['shots']):
        e=c['dur'] if i==len(c['shots'])-1 else s['end']-c['t0'];L.append(f"Shot {i+1} ({s['at']-c['t0']:.1f}-{e:.1f}s): {f(s['text'])}.")
    return '\n'.join(L+[NO]),[dict(role='image_references',value=x) for _,x in ref]
if __name__=='__main__':
    m=sys.argv[1]
    if m=='times':
        T={}
        for l in open(P('january.txt')):
            if l.startswith('==='): i=l[3:].split('|')[0].strip();T[i]=[[s['t0'],s['t1']] for s in json.load(open(P(f'../build/{i}.json')))['scenes']]
        json.dump(T,open(P('times.json'),'w'));plan()
    if m=='images':
        q=[(k,f'Full-body studio photograph of {d}. Standing relaxed, facing the camera, neutral friendly expression, plain light grey backdrop, soft even light, natural skin texture, sharp focus, no text, no logos.') for k,(_,d) in CAST.items() if k not in('cleaner','coworker')]
        q+=[(k,f'Photograph of {d}. Eye level, natural light, realistic, slightly lived-in, no people, no text, no signs, no logos, sharp focus.') for k,d in SETS.items()]
        o=[dict(index=i,params=dict(model='z_image',aspect_ratio='9:16',prompt=p)) for i,(k,p) in enumerate(q)]
        json.dump([k for k,_ in q],open(P('image_keys.json'),'w'))
        for n in range(0,len(o),12): json.dump(dict(requests=o[n:n+12]),open(P(f'img{n//12}.json'),'w'))
        print(len(o),[k for k,_ in q])
    if m=='clips':
        ids=json.load(open(P('ids.json')));o=[];tot=0;need=set(CAST)|set(SETS);assert need-set(ids)=={'bench'},need-set(ids)
        for a,v in enumerate(plan()):
            for c in v['clips']: p,md=prompt(v,c,ids);tot+=c['dur'];o.append(dict(index=(a+1)*100+c['n'],params=dict(model='muse_video_2_0',mode='generate',duration=c['dur'],aspect_ratio='9:16',medias=md,prompt=p)))
        for n in range(0,len(o),12): json.dump(dict(requests=o[n:n+12]),open(P(f'clips{n//12}.json'),'w'))
        json.dump(o,open(P('january.requests.json'),'w'),indent=1);print(len(o),'clips',tot,'credits',max(len(x['params']['prompt']) for x in o),'max chars')
