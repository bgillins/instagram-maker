#!/usr/bin/env python3
"""questions.json + scripts/ -> calendar.json, CONTENT-LIST.md (every question, date, script, sources) and page/library.json"""
import json,datetime as D,collections
from pathlib import Path
R=Path(__file__).resolve().parent.parent;Q=json.load(open(R/'questions.json'));S={q['id']:json.load(open(R/'scripts'/f"{q['id']}.json")) for q in Q}
by=collections.defaultdict(list)
for q in sorted(Q,key=lambda q:-q['vol']): by[q['cluster']].append(q)
n0={c:len(v) for c,v in by.items()};used=collections.Counter();order=[];first='what-is-dwell-time'
for k in range(len(Q)):
    c=[c for c in by if by[c] and c not in [o['cluster'] for o in order[-3:]]] or [c for c in by if by[c]]
    c=max(c,key=lambda c:((k+1)*n0[c]/len(Q)-used[c],by[c][0]['vol']));L=by[c]
    # alternate the biggest searches with smaller, easier ones so every month has both
    i=0 if used[c]%2==0 or len(L)<3 else len(L)//2
    if k==0:
        c='Disinfecting';L=by[c];i=[q['id'] for q in L].index(first)
    order.append(L.pop(i));used[c]+=1
d=D.date(2027,1,4);cal=[]
for k,q in enumerate(order): day=d+D.timedelta(weeks=k//3,days=(0,2,4)[k%3]);cal.append(dict(n=k+1,date=str(day),id=q['id'],q=q['q'],vol=q['vol'],kd=q['kd'],cluster=q['cluster']))
json.dump(cal,open(R/'calendar.json','w'),indent=1)
tot=sum(q['vol'] for q in Q);o=['# Busy B Answers: the 150 questions, scripts and sources','',f'150 videos, {tot:,} combined US searches a month (Ahrefs, December 2026). Three a week, Monday, Wednesday and Friday, {cal[0]["date"]} to {cal[-1]["date"]}. KD is Ahrefs keyword difficulty, 0 to 100; "n/a" means Ahrefs has no score.','','## Calendar','']
m=None
for c in cal:
    mm=D.date.fromisoformat(c['date']).strftime('%B %Y')
    if mm!=m: m=mm;o+=['',f'### {m}','','| # | Date | Question | Searches/mo | KD | Topic |','|---|---|---|---|---|---|']
    o.append(f"| {c['n']} | {D.date.fromisoformat(c['date']).strftime('%a %b %-d')} | [{c['q']}](#{c['id']}) | {c['vol']:,} | {'n/a' if c['kd'] is None else c['kd']} | {c['cluster']} |")
o+=['','## Scripts',''];lib=[]
for c in cal:
    s=S[c['id']];o+=[f"<a id=\"{c['id']}\"></a>",f"### {c['n']}. {s['title']}",'',f"**Question:** {c['q']} ({c['vol']:,}/mo). **Also answers:** {'; '.join(s['also'])}.",'']+[x['say'].strip()+'\n' for x in s['scenes']]+['**Caption:** '+s['caption']+' '+' '.join(s['tags']),'','**Sources:** '+'; '.join(f"[{x['name']}]({x['url']})" for x in s['sources']),'']
    lib.append(dict(c,title=s['title'],caption=s['caption'],tags=s['tags'],also=s['also'],sources=s['sources'],say=[x['say'].strip() for x in s['scenes']]))
(R/'CONTENT-LIST.md').write_text('\n'.join(o));(R/'page').mkdir(exist_ok=True);(R/'page/library.json').write_text('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in lib)+'\n]')
print(tot,cal[-1]['date'],collections.Counter(c['date'][:7] for c in cal));print(*[(c['q'],c['vol']) for c in cal[:14]],sep='\n')
