# Stone care shorts: Dec 18, 2026 to Jan 29, 2027

18 short vertical videos (9:16, about 12 to 15 seconds) for Expert Stone Repair, one for every Monday, Wednesday and Friday. No post on Christmas Day.

## Format

- One line of on-screen text as the hook, styled like text typed in the Reels editor.
- Real job photos or short AI clips underneath, with follow-up text lines popping in.
- Music only, except four explainers with a short voiceover (Jan 4, 11, 25, 27).
- A 2.8 second end card: logo, "Text (702) 605-6528", service area, NV license.
- No RexPro pitch. These teach; the RexPro launch videos live in `campaigns/rexpro-etch-guard`.

The topics come from the customer FAQ and teaching cases in the Stone Care Research Bible (Nov 5, 2026).

## Schedule

The video id starts with its post date (`MMDD`). `spec.json` has the full script for each one.

| Post | Id | Footage |
|---|---|---|
| Fri Dec 18 | 1218-not-a-stain | Real photos |
| Mon Dec 21 | 1221-sealer-didnt-fail | AI clip + real photo |
| Wed Dec 23 | 1223-holiday-hosting | AI clips |
| Mon Dec 28 | 1228-watch-the-etch-disappear | Real before/after photos |
| Wed Dec 30 | 1230-champagne | AI clip |
| Fri Jan 1 | 0101-morning-after | AI clip + real photo |
| Mon Jan 4 | 0104-quartz-vs-quartzite | AI clip + real photo, voiceover |
| Wed Jan 6 | 0106-water-beads | AI clips |
| Fri Jan 8 | 0108-shine-number | Real photos |
| Mon Jan 11 | 0111-sealer-isnt-shine | Real photos, voiceover |
| Wed Jan 13 | 0113-vegas-hard-water | AI clip + real photo |
| Fri Jan 15 | 0115-guess-the-stone | Real photos |
| Mon Jan 18 | 0118-ph-neutral | AI clip |
| Wed Jan 20 | 0120-not-a-scratch | AI clip |
| Fri Jan 22 | 0122-travertine-holes | AI clip |
| Mon Jan 25 | 0125-granite-sealing | AI clip, voiceover |
| Wed Jan 27 | 0127-leaking-shower | AI clip, voiceover |
| Fri Jan 29 | 0129-six-questions | Real photo |

## Build

```
sh tools/frames.sh                 # clip frames -> build/frames/
python3 tools/voiceover.py         # voice lines for scenes that have "vo"
node tools/render.js --preview     # stills in build/preview/<id>/
node tools/render.js               # out/<id>.mp4 and .srt
```

`tools/template.html` is a lighter compositor than the RexPro one. Scene types are `photo`, `clip` and `end`. Each scene has a `dur` in seconds and a `texts` list; a text with `"add": true` stacks under the one before it, and a text without it replaces the stack. Styles are `hook` (white box), `answer` (gold box) and the default black box.

## Assets

- `assets/photos/`: the client's job and customer photos (same set as the RexPro campaign).
- `assets/clips/`: Higgsfield Seedance clips, 1080p, 9:16, 6 seconds, no audio. `hero`, `lemon`, `party`, `wine` and `wipe` are reused from the RexPro campaign; the other nine were generated for this batch.
- `assets/music/`: three ElevenLabs instrumental beds.

## Compliance

- No competitor or product names. Claims say "can" and "may".
- AI clips carry a "Dramatization" badge and an end-card disclosure. Real photos carry "Real customer countertop" or "Expert Stone Repair job photo".
- The Dec 28 before/after is labeled "Same countertop · After polishing".
- NV license on every end card. No warranty, lifespan or price claims.
- Turn on the platform's AI-content label for every video that uses an AI clip.

## Sign-off still needed from the client

- Photos are his jobs and the stone names are right (Dec 28 same countertop; Jan 15 marble, quartz, limestone).
- He offers travertine refilling and honing (Jan 22).
- Real phone clips of polishing, honing or travertine work would replace the AI footage.
