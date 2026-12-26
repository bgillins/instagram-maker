#!/usr/bin/env python3
"""Final question list -> questions.json. Volumes: Ahrefs, US, monthly, pulled Dec 2026."""
import json,re,sys,os
H=os.path.dirname(os.path.abspath(__file__))
P={'chk':'/janitorial-checklist/','price':'/commercial-cleaning-pricing/','calc':'/commercial-cleaning-calculator/','switch':'/switch-cleaning-companies/','quote':'/resources/cleaning-quote-comparison/','appa':'/blog/appa-cleaning-standards/','vl':'/blog/vct-vs-lvt-flooring/','vct':'/blog/what-is-vct-flooring/','sw':'/blog/how-often-strip-and-wax-commercial-floors/','carpet':'/blog/how-often-should-commercial-carpet-be-cleaned/','porter':'/blog/day-porter-vs-night-janitorial-las-vegas/','flags':'/blog/commercial-cleaning-proposal-red-flags/','walk':'/blog/commercial-cleaning-walkthrough-las-vegas/','qc':'/blog/janitorial-quality-control-inspections/','rest':'/blog/commercial-restroom-cleaning-checklist/','office':'/blog/office-cleaning-checklist/','floor':'/blog/commercial-floor-maintenance-schedule/','choose':'/blog/how-to-choose-commercial-cleaning-company/','cvj':'/blog/commercial-cleaning-vs-janitorial-cleaning/','dust':'/blog/desert-dust-control-las-vegas-offices/','term':'/services/janitorial/turnover-vs-terminal-cleaning/','home':'/'}
C=[
("Hiring a cleaning company","""what is meant by janitorial services|cvj
what is commercial cleaning|cvj
what is a day porter|porter
how much do cleaning services cost|price
what does a custodian do|chk
what tasks does commercial cleaning include|chk
why hire a commercial cleaner|choose
what is porter service|porter
what is facilities maintenance|home
how much does janitorial services cost|price
how to choose a commercial cleaning company|choose
what do janitors do|chk
when should a master cleaning schedule be reviewed|floor
how to choose a janitorial company|choose
how much does commercial cleaning cost|price
how much do commercial cleaners charge per hour|price
what is a deep cleaning service|office
what information should a master cleaning schedule contain|floor
what is a janitorial bond|flags
what does a day porter do|porter
what does janitorial services include|chk
how do cleaning companies charge|calc
how to create a cleaning schedule|floor
how much does office cleaning cost|calc
how to switch commercial cleaning companies|switch
what is a commercial cleaning contract like|flags
how to compare commercial cleaning quotes|quote
do janitorial services have insurance|flags
how long does it take to clean an office|calc
how to measure cleaning contractor performance|qc
how a clean office can boost productivity|appa
what is the difference between janitorial and cleaning services|cvj"""),
("Offices","""how to clean a keyboard|office
how to clean office chair|office
how to clean an office professionally|office
how to clean an office|office
how to keep an office clean|office
how often should i deep clean my office|office
how to clean blinds|office
how to clean baseboards|office
how to clean air vents|dust
how to clean ceiling tiles|office
how to clean up chemical spills in the workplace|office
what does deep cleaning include|office"""),
("Vinyl floors","""what is lvt flooring|vl
how to clean lvt flooring|vl
what is vct tile|vct
how to clean vct flooring|vct
what is the difference between lvt and vct flooring|vl
how to clean lvp flooring|vl
how to clean linoleum floors|floor
can you wax vinyl flooring|vl
is lvt flooring waterproof|vl
how to clean lvp floors after construction|vl
how to remove scuff marks from floor vinyl|vct"""),
("Floor finish and machines","""how to strip and wax floors|sw
how long does floor wax take to dry|sw
is it good to wax your floors|sw
how to use a floor scrubber|floor
how to use a floor buffer|floor
what does a floor buffer do|floor
how to burnish a floor|floor
how to use floor stripper|sw
how many coats of wax on floor|sw
what is floor finish|sw
why do schools wax floors|sw
what is the best commercial floor scrubber|floor"""),
("Tile, concrete and mopping","""how to clean grout on tile floor|floor
how to mop a floor|floor
how to clean porcelain tile|floor
how to clean epoxy floor|floor
how to clean rubber gym floor|floor
how to clean polished concrete floors|floor
why are my floors sticky after mopping|floor
how to clean terrazzo floors|floor
how often should you mop the floor|floor"""),
("Carpet","""how much does professional carpet cleaning cost|carpet
what is hot water extraction carpet cleaning|carpet
is professional carpet cleaning worth it|carpet
how to clean commercial carpet|carpet
how long does professional carpet cleaning take|carpet
how to clean carpet tiles|carpet
what is encapsulation carpet cleaning|carpet"""),
("Disinfecting","""is vinegar a disinfectant|rest
is hydrogen peroxide a disinfectant|rest
what is dwell time|rest
what is the difference between cleaning and sanitizing|term
what disinfectant kills norovirus|term
is bleach a disinfectant|rest
what is disinfection|term
does steam cleaning disinfect|term
what is an electrostatic sprayer|term
how to disinfect public areas|term
what is the difference between cleaning disinfecting and sterilizing|term
how to disinfect carpet|carpet
how to disinfect vinyl floors|vl"""),
("Restrooms","""why does my bathroom smell like sewage|rest
how to clean a toilet|rest
how to remove hard water stains from toilet|rest
how often should you clean your bathroom|rest
how to clean bathroom exhaust fan|rest
how to get rid of urine smell in bathroom|rest
why does my bathroom smell like urine even after cleaning|rest
what is a urinal cake|rest
how does a waterless urinal work|rest
what are bathroom stalls made of|rest
how to clean a bathroom checklist|rest
how to clean a urinal|rest
how to deep clean bathroom|rest"""),
("Industries","""how to clean gym equipment|home
why is cleaning important in healthcare|term
how to clean restaurant hoods|home
what is terminal cleaning|term
how to deep clean a restaurant kitchen|home
how to clean warehouse floors|floor
how much does restaurant hood cleaning cost|home
how can i verify a hood cleaning company’s work|home
janitorial staff can handle regulated medical waste|term
how to clean a classroom|home
how to clean a medical office|term
how to clean a retail store|home
the cleaning schedule for kitchen equipment is determined by|home"""),
("Glass, dust and construction","""how to clean windows without streaks|dust
what is post construction cleaning|walk
how much does post construction cleaning cost|price
what does post construction cleaning include|walk
how often should windows be cleaned|dust
how to get hard water stains off windows|dust
how to clean construction dust|dust"""),
("Exterior and pressure washing","""how to remove oil stain from concrete|home
how much does pressure washing cost|price
how to remove graffiti|home
what is power washing|home
what is the difference between pressure washing and soft washing|home
how much does commercial pressure washing cost|price
does pressure washing damage concrete|home
how to remove gum from concrete|home
how to get rid of dumpster smell|home"""),
("Safety, air and tools","""how to wash microfiber cloth|rest
can you mix bleach and vinegar|rest
what is a safety data sheet|home
what is a microfiber cloth|rest
how to improve indoor air quality|dust
what is a hepa vacuum|dust
what happens when you mix bleach and ammonia|rest
what is sick building syndrome|dust
how many sections are in a safety data sheet|home
what is a ph neutral floor cleaner|floor
how to clean up blood|term
where can cleaning chemicals or other toxic materials be stored|home"""),
]
if __name__=='__main__':
    K=json.load(open(sys.argv[1]));low={k.lower().replace("'","’").rstrip('?'):v for k,v in K.items()}
    out=[]
    for c,b in C:
        for l in b.splitlines():
            q,p=l.split('|');v=K.get(q) or low.get(q.replace("'","’"))
            if not v: print('MISSING',q)
            out.append(dict(id=re.sub(r'[^a-z0-9]+','-',q.replace('’','')).strip('-'),q=q,vol=v and v[0],kd=v and v[1],cluster=c,page='https://www.busybnv.com'+P[p]))
    print(len(out),sum(x['vol'] or 0 for x in out));json.dump(out,open(H+'/questions.json','w'),indent=0,ensure_ascii=False)
