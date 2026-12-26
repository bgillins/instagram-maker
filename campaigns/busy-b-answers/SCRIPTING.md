# How to write a Busy B Answers script

One JSON file per question: `scripts/<id>.json`. Look at `scripts/what-is-dwell-time.json` first. Check with `python3 validate.py <id> <id> ...`.

## The viewer
Someone who runs a building: office manager, property manager, clinic, school, gym, restaurant or shop owner. They typed the question into Google. Answer what they are really trying to figure out: is this normal, what should I ask for, how do I know it is being done right. Consumer-sounding questions ("how to clean a toilet") are answered for a workplace.

## Shape
1. Scene 1 `say` STARTS with the exact question, spoken naturally (same words; fix only capital letters, acronyms and a question mark). Then one line that creates tension.
2. Give the short answer inside the first 20 seconds.
3. Tell a story: one specific person in one specific building with a problem (a dentist's office manager on a Monday, a gym owner at 5 a.m.). First name is fine; no real companies. Let the explanation happen through what they find out. Vary the person, building, problem and structure between scripts: never reuse an opening line or stock phrase.
4. Explain how and why, with the source said out loud once or twice ("The CDC says...").
5. Resolve the story, and give the viewer something to do today.
6. Last scene kind `end`: one short, natural line that Busy B made this, and busybnv.com. Vary it.

## Voice
Spoken American English, like a sharp friend who has cleaned buildings for years. Short sentences, contractions, 6th-8th grade words. No hype, no filler, no lists of adjectives. No "In today's video", "Let's dive in", "game changer", "Here's the thing", "It's not X, it's Y", no rhetorical question chains, no em dashes. Write numbers as they are spoken when a symbol could be misread ("one to two fifty six", "five tablespoons"). No URLs in speech except "busybnv dot com" in the end scene.
Total `say` text: 1,750 to 2,150 characters (this runs a bit over 2 minutes; under 1,750 is too short).

## Scenes
14 to 19 scenes. Each `say` 60 to 190 characters. What is on screen must match what is being said at that moment. About half `room` scenes (people doing the thing), half explainer scenes. Never two explainer scenes of the same kind in a row, and do not use more than 3 `room` scenes in a row. Change set or act every scene.

Fields: `kind`, `say`, and as needed `set`, `act`, `who`, `floor`, `dirt` ([start,end] 0 clean to 1 filthy), `night` (true), `spill` ([start,end] 0 to 1, an oil puddle on the floor of a room scene), `title` (max 26 chars), `src` (chip text, only when that source backs the line), `items`, `chapter` (any text; plays a transition; use on 2 or 3 scenes).
Items: `text` (max 24 chars, on-screen words), `sub` (max 34), `icon`, `val` (number), `cue` (2+ exact consecutive words from this scene's `say`; the item pops in when they are spoken; in order). Every item needs a cue, except in `source`.

### kind `room`
- set: office lobby corridor restroom kitchen medical warehouse gym classroom conference breakroom retail closet exterior lot night_ext
- act: mop flatmop sweep vacuum scrub buff wipe spray glass trash inspect talk think worry wave point meet shake tour walk cart toilet fog extract pressure dust type stock cook empty rag brush wipeglass edges (`glass` is a squeegee, `wipeglass` a paper towel or cloth on the pane, `edges` a dry cloth along the frame)
  - rag: crouched, wiping the baseboard (corridor) or a floor spot. brush: scrubbing a floor with a long brush. scrub is the big scrubber machine: use it in lobby, corridor, warehouse, retail, gym. Give every `stat` item an icon, or the logo shows.
  - toilet: restroom only. cook: kitchen only. pressure: exterior or lot. talk/point/meet/shake/tour: two or more people or speaking to us. empty: no people, camera moves through the room.
- who: crew0 crew1 crew2 crew3 (cleaning staff) folk0..folk5 (building people) nurse chef. The story's person must be the same `who` every time.
- floor (optional): vct lvt carpet tile terrazzo concrete polished epoxy marble rubber quarry
- items (0 to 2): big on-screen words.

### Explainer kinds (items needed)
- `layers` 3-5: a cutaway, bottom first. icon from: concrete adhesive vct lvt core print finish dirt water carpet backing foam tile wood skin (black vinyl)
- `timer` 1: a clock counting to `val`; set scene `unit` to "min", "sec" or "hr"
- `compare` 2: two things side by side with icons
- `steps` 3-5: ordered steps with icons
- `cycle` 3-4: a repeating loop with icons
- `ladder` 5: ONLY the five APPA levels ("Level 1","Orderly Spotlessness"...)
- `calendar` 1-3: val = every how many days (1, 2, 7, 14, 30)
- `bars` 2-4: val sets height; never for invented data; use for ranked ideas (use `unit` "" and small whole numbers only if the number is real, else leave numbers out with `"unit":"none"`)
- `checklist` 3-6
- `stat` 1: a real number from FACTS.md, or one or two words
- `source` 1: title = organisation; item text = document name (max 30), sub = short detail. Use once or twice.
- `formula` 3 or 5: thing, operator (÷ × + =), thing...
- `plan` 2-5: rooms on a floor plan, with icons
- `doc` 2-5: lines on a contract or proposal; title = document name
- `warning` 2-3: two products that must not mix, then the result
- `germs` 1-2; `extractcut` 1-2 (carpet extraction cutaway); `groutcut` 1-2 (grout cutaway); `duct` 1-2 (dust in a duct; add `"act":"filter"` for a HEPA filter); `mat` 1-2 (entrance mat stopping dirt). `act: "vac"` shows a wet vacuum instead of the brush, `act: "soak"` shows dirty water drying and leaving dirt behind
- `trap` 0-3: cutaway of a drain trap under the floor. `act`: leave out for a full trap blocking sewer gas, `dry` for water drying up and gas getting in, `fill` for a jug refilling it
- `stain` 0-2: oil on a concrete slab. `act`: leave out for a drip making a puddle, `hose` for water spreading it, `litter` for clay litter soaking it up, `drain` for dirty water running to a storm drain
- `balance` 2: weighing two things; `dilute` 1-2: measuring concentrate into water
- `end`: no items
- icons: floordrain oil oldspot smear sameknot (two vinyl boards, identical knot) mixer scrubbrush (hand brush; `pad` is a stack of floor machine pads) dumbbell cablebar weightpin bottle spray bucket mop flatmop scrubber buffer burnish pad vacuum cart cloth microfiber trash dumpster toilet urinal sink faucet soap paper towel restroom desk chair keyboard computer monitor office door window glass building school kitchen stove hood gym medical van plant clipboard checklist inspect contract quote proposal money coin cost phone calendar schedule clock time crew team janitor porter manager owner client tenant germ virus bacteria shield star quality check cross no warn danger glove hand drop water sun heat temp dust dirt residue sticky leaf green bleach vinegar chemical stripper wax finish sds binder box duct vent hepa air light concrete carpet tile grout lvt vct vinyl plank insurance bond blood software sign

## Rules that cannot be broken
- Facts, numbers and sources only from FACTS.md. No invented studies, statistics, prices, laws or time frames.
- "can", not "will". No competitor or brand names. No promises about results, health or price. No warranty, lifespan or price claims.
- Busy B is not certified by anyone in our scripts. Do not mention employees, ratings, insurance or licences of Busy B.
- Mention Busy B at most once before the end scene, and only if it is useful there.
- Safety: never suggest mixing products. For blood, mold, regulated medical waste, electrical and hood work: say it needs trained people.

## File
{"id","q","title" (max 70, for the post),"caption" (2-3 sentences + busybnv.com, for the post),"tags":[4-6 hashtags],"also":[2-4 related searches answered],"sources":[{"name","url"}] (every source used, from FACTS.md; at least 1),"scenes":[...]}

## Picture check before rendering a month

Read each line next to its scene and ask:
- Is the thing the story is about ever on screen (the stain, the mixer, the two boards)? If not, build it.
- Does the tool match the words (rag, brush, squeegee, wet vacuum)?
- Does a picture contradict the line (a brush cleaning grout while the line explains how it gets dirty)?
- Do labels clear the title and the source tag?
