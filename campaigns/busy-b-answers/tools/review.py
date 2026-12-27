#!/usr/bin/env python3
"""Write review.json for one month:  python3 tools/review.py 2027-01   (then review-kit/build.py)"""
import json,re,subprocess,sys
from datetime import date
from pathlib import Path
C=Path(__file__).resolve().parents[1];M=sys.argv[1];name=date.fromisoformat(M+'-01').strftime('%B %Y')
def secs(i): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(C/'out'/f'{i}.muse.mp4')]))
V=[]
for x in json.load(open(C/'calendar.json')):
    if not x['date'].startswith(M): continue
    i=x['id'];s=json.load(open(C/'scripts'/f'{i}.json'));n=round(secs(i));first=s['scenes'][0]['say'];ans=first.split('?',1)[1].strip()
    src=sorted({re.split(r',| \(',k['name'])[0] for k in s.get('sources',[])});d=date.fromisoformat(x['date'])
    V.append(dict(id=i,title=s['title'],length=f'{n//60}:{n%60:02d}',job=ans,audience=f"Posts {d:%b} {d.day}. Answers a question searched about {x['vol']:,} times a month.",
        tags=['AI footage, marked Dramatization']+(['Sources: '+', '.join(src)] if src else []),primary=s['caption']+'\n\n'+' '.join(s['tags']),headline=s['title'],poster_at=4))
R=dict(client='Busy B Groundskeeper & Floor Care',client_slug='busy-b',month=M,title=f'Busy B Answers: {len(V)} videos for {name}',
 intro="Each video answers one question businesses search about cleaning, and is credited to Busy B. Watch each one, then tap Approve or Needs changes and tell us what you'd change. You know this trade, so please flag anything your crews would do differently.",
 meta=['Busy B · Las Vegas & Henderson',name,'Vertical 9:16 for Reels, TikTok & Shorts'],accent='#fab314',contact='Brandon at Bowtie Effect',review_width=720,review_suffix='.muse',videos=V,
 compliance=dict(doneTitle='Already built in',done=[
  'The footage is made with AI and marked "Dramatization" throughout. The people, places and stories are made up, and no real customers or Busy B staff are shown.',
  'Sources such as the CDC, EPA, OSHA, APPA and RFCI are named only for what they publish.',
  'No competitors, prices, warranties or promised results.',
  'We never say Busy B is certified by APPA or anyone else.',
  'Every end card says "Built and sponsored by Busy B", with your website and phone number.'],
  todoTitle='Please confirm before these post',todo=json.load(open(C/'signoff.json')).get(M,[])),
 copyNote='Suggested captions for each post.',footer='Prepared by Bowtie Effect for Busy B. The footage is AI-generated, and the narration is an AI voice from ElevenLabs.')
(C/'review.json').write_text(json.dumps(R,indent=1,ensure_ascii=False));print(len(V),'videos')
