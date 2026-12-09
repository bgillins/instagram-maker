# Expert Stone Repair: beat-cut reels

Photo reels cut to a music hook. No voiceover. Draft, not yet on the client review page.

## Hooks

`assets/hooks/source.m4a` is the audio of a 69-second remix video with four numbered sequences. `assets/hooks/hooks.json` marks each one and its beat grid.

| Hook | In the source | Tempo | Status |
|---|---|---|---|
| hook-01 | 0.0s to 18.4s | 105 BPM | Grid measured |
| hook-02 | 18.4s to 34.3s | 92 BPM | Grid measured. Has a near-silent break at 28s to 31s |
| hook-03 | 34.3s to 50.8s | 136 BPM | Grid measured |
| hook-04 | 50.8s to 68.0s | 110 BPM | Mapped beat by beat and used in video 01 |

**Music rights are not cleared.** The track is a French Fuse remix (their logo closes the source video). Before any of these is posted from a business account or run as an ad, get permission or a license, or swap in a track we own. The picture is cut to the beat grid, so a replacement at 110 BPM drops in without re-editing.

## 01-before-after-drop (33.4s)

Hook 04, extended from 17s to 33s by looping whole beats:

| Time | Music | Picture |
|---|---|---|
| 0.0s | Build (original, 19 beats) | 9 "before" photos, one per thump, each with a one-word caption |
| 10.4s | Drop, played twice (16 beats) | 16 finished jobs, one per beat. Opens on the same black marble counter the build ended on |
| 19.1s | Second half of the build again, as a breakdown (8 beats) | 4 photos of the crew working |
| 23.5s | Drop, played twice (16 beats) | 12 finished jobs, then the end card from 30.0s |
| 32.2s | Original ending (2 beats) | End card |

Photos come from the site repo (`expertstonerepair`, `frontend/public/assets/job-photos/`), resized to 2000px. File names match the site's.

## Compliance

- Every photo is real. No AI footage, so no "Dramatization" label and no AI-content flag needed.
- Badges say what each stretch shows: "Before · real customer stone", "After · finished Expert Stone Repair jobs", "On the job · Expert Stone Repair crew".
- Before and after photos get the same treatment. Nothing is graded to look worse or better.
- The before and after photos are mostly different jobs. The end card says so.
- No RexPro, etch, warranty, lifespan or price claims. "Restore. Don't replace." is a tagline, not a promise about any one job.
- End card carries NV Lic. NV-0088050.

## Sign-off list

- [ ] Music rights (above).
- [ ] Robert confirms each "before" caption matches the damage: Split, Etched, Chipped, Hard water, Dull, Broken, Weathered, Cracked, Cracked through.
- [ ] Robert is happy for the crew photos (faces visible) to run in a reel. They are already on the website.

## Rebuild

```
python3 tools/beat_track.py campaigns/esr-beat-hooks
node tools/beat_render.js campaigns/esr-beat-hooks --preview   # stills in build/preview/
node tools/beat_render.js campaigns/esr-beat-hooks
```
