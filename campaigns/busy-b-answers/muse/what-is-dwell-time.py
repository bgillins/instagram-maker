#!/usr/bin/env python3
"""Muse Video 2.0 test of "What is dwell time?": 7 sections cut to the existing voiceover. Run to rebuild .json and .md."""
import json,os,re
H=os.path.dirname(os.path.abspath(__file__));VO=json.load(open(H+'/../build/what-is-dwell-time.json'))['scenes']
S={i:s for i,s in enumerate(json.load(open(H+'/../scripts/what-is-dwell-time.json'))['scenes'])}
REF=dict(dana='210f6782-d78e-41a9-9dc3-9b3baab37ba2',cleaner='2ba25e99-6a44-4874-858b-378a45765dd5',coworker='3a78b0eb-e84d-4066-8dd2-bc66034f1c4d',cart='b90a45a3-7544-42b4-9c66-6ade91ab9d04')
WHO=dict(dana='Dana, the woman in reference image {n}: same face, long brown hair, light blue button-up shirt, grey trousers',
 cleaner='the cleaner, the woman in reference image {n}: same face, dark hair tied back, black polo, navy work trousers, wearing blue nitrile gloves',
 coworker='the second cleaner, the man in reference image {n}: same face, short hair, black polo, navy work trousers, wearing blue nitrile gloves',
 cart='the grey janitor cart with the yellow bag in reference image {n}')
LOOK=("Live-action documentary footage, shot on a full-frame cinema camera with a 35mm lens, natural skin with pores and small imperfections, real fabric creases, "
"true-to-life colour, soft practical lighting with gentle falloff, shallow depth of field, slight handheld breathing. Real-world physics: liquid beads, runs and pools, cloth drags and folds, hands grip objects firmly with five fingers. "
"The camera is always moving slowly. Natural, unposed behaviour; nobody looks into the lens.")
NO=("Sound: quiet room tone and the real sounds of the action only. No speech, no lip movement as if talking to camera, no music. "
"No on-screen text, captions, logos or brand names; bottle labels are plain and unreadable. No glossy CGI look, no plastic skin, no extra fingers, no morphing between shots.")
OFFICE="A small modern dental office: pale walls, a white quartz counter with a steel sink, a dental chair behind it, "
X=[
 dict(id='1-hook',scenes=[0,1],refs=['cleaner'],set=OFFICE+'cool morning light through frosted glass.',shots=[
  (0,5,'Low close-up along the counter. {cleaner} sprays clear disinfectant in one slow sweep. Fine mist lands and beads across the stone. Slow push-in.'),
  (5,12,'Extreme macro at counter level. The wet film sits glistening and unbroken on the surface, light moving across it, droplets slowly joining. Nobody touches it. Slow slide sideways.')]),
 dict(id='2-dana',scenes=[2,3],refs=['dana','cleaner'],set=OFFICE+'with a reception desk in front.',shots=[
  (0,6,'Daytime. {dana} stands behind the reception desk looking at two empty office chairs beside her, worried, a hand on the desk. Slow push-in from medium to close.'),
  (6,14,'Night, only the ceiling panels lit. Over the shoulder of Dana in a dark hallway, watching through the open door as {cleaner} sprays the counter, wipes it dry at once with a white cloth and hurries out. Slow drift forward.')]),
 dict(id='3-too-soon',scenes=[4,5],refs=['cleaner'],set=OFFICE+'lit by the ceiling panels at night.',shots=[
  (0,6,'Close-up tracking shot. A gloved hand sprays the counter and, right behind the spray, the other gloved hand drags a white paper towel through the wet film, leaving it dry. Tilt up briefly to {cleaner}, already looking toward the next room.'),
  (6,13,'Extreme macro of the wiped stone. A few faint streaks and tiny specks are left behind as the last moisture disappears. Rake light reveals the residue. Slow push-in.')]),
 dict(id='4-label',scenes=[6,7],refs=['dana'],set='A narrow supply closet with metal shelves of plain white bottles and folded cloths, one warm overhead bulb.',shots=[
  (0,8,'A spray bottle stands on a shelf. A hand reaches in, picks it up and turns it slowly in the light. Close-up, shallow focus, slow orbit.'),
  (8,15,'{dana} holds the bottle close and reads the small print on the back, then stops, eyebrows lifting as she understands. Slow push-in to a close-up of her face.')]),
 dict(id='5-order',scenes=[8,9,10],refs=['coworker'],set='A clean office restroom with white tile, a stone vanity, a wide mirror and a chrome tap.',shots=[
  (0,8,'Medium shot. {coworker} works along the vanity with a cloth, wiping away soap scum and water spots. Warm steam rises from a small bucket. Slow tracking shot beside him.'),
  (8,15,'Close-up of his gloved hands scrubbing one spot hard, knuckles pressing into the cloth. Slow push-in.'),
  (15,19,'He rinses and the vanity is visibly clean. He sprays an even coat of disinfectant over it. Camera glides along the counter.'),
  (19,24,'He puts the bottle down, steps back and leaves it alone. The camera stays low on the wet, shining vanity as he walks out of focus.')]),
 dict(id='6-fix',scenes=[11,12],refs=['cleaner','cart'],set=OFFICE+'lit by the ceiling panels at night.',shots=[
  (0,4,'{cleaner} sprays one counter, then the next, leaving each one wet. Smooth tracking shot following her.'),
  (4,10,'The wet counter glistens in the foreground. Behind it, softly out of focus, she empties a bin into {cart} and mops the floor. Slow slide sideways.'),
  (10,15,'She comes back with a fresh folded cloth and wipes the counter in one calm pass. It is left spotless. Slow push-in.')]),
 dict(id='7-check',scenes=[13,14,15],refs=['dana','cleaner'],set='The same dental office and its hallway in warm early evening light.',shots=[
  (0,8,'Hallway. {dana} walks beside {cleaner}, who carries a plain white spray bottle, and they chat easily. Camera moves backward ahead of them.'),
  (8,15,'Both lean over the bottle to look at the back of it. Then a close-up as Dana touches a wet counter with one fingertip and lifts it, the fingertip wet and shining.'),
  (15,22,'Dana smiles, relieved, and shakes hands with the cleaner beside the clean counter. Slow orbit around them.')])]
def build():
    out=[]
    for x in X:
        a,b=VO[x['scenes'][0]]['t0'],VO[x['scenes'][-1]]['t1'];n=x['shots'][-1][1];assert b-a<=n+.35 and 4<=n<=30,(x['id'],b-a,n)
        w={k:WHO[k].format(n=i+1) for i,k in enumerate(x['refs'])}
        NAME=dict(dana='Dana',cleaner='the cleaner',coworker='the second cleaner',cart='the janitor cart')
        cast='Cast and props, matched exactly to the references in every shot: '+'; '.join(w[k] for k in x['refs'])+'.'
        def fill(s):
            for k,n_ in NAME.items(): s=s.replace('{%s}'%k,n_)
            return re.sub(r'(^|[.] )([a-z])',lambda m:m[1]+m[2].upper(),s)
        P=[LOOK,cast,'Setting: '+x['set']]+[f'Shot {i+1} ({s}-{e}s): {fill(t)}' for i,(s,e,t) in enumerate(x['shots'])]+[NO]
        out.append(dict(id=x['id'],voice_from=round(a,2),voice_to=round(b,2),voice=' '.join(S[i]['say'] for i in x['scenes']),
          params=dict(model='muse_video_2_0',mode='generate',duration=n,aspect_ratio='9:16',medias=[dict(role='image_references',value=REF[k]) for k in x['refs']],prompt='\n'.join(P))))
    return out
if __name__=='__main__':
    o=build();json.dump(o,open(H+'/what-is-dwell-time.json','w'),indent=1)
    with open(H+'/what-is-dwell-time.md','w') as f:
        f.write('# "What is dwell time?" in Muse Video 2.0\n\nSeven clips, cut to the finished voiceover. The end card (113 to 122 s) stays drawn, so the logo, web address and phone number are exact.\nClips are AI footage: add a "Dramatization" label and turn on the platform AI-content label. Muse\'s own sound is room noise only; the voiceover, captions and labels go on in the edit.\n')
        for x in o: f.write(f"\n## {x['id']} ({x['voice_from']} to {x['voice_to']} s, {x['params']['duration']} s clip)\n\n**Voiceover:** {x['voice']}\n\n**Prompt:**\n\n{x['params']['prompt']}\n")
    print([(x['id'],x['params']['duration'],len(x['params']['prompt'])) for x in o],sum(x['params']['duration'] for x in o))
