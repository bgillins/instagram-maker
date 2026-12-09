# Expert Stone Repair: beat-cut reels

Photo reels cut to a music hook. No voiceover. Drafts, not yet on the client review page.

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

## 02-funny-hook-drop (17.5s)

Hook 04 at its original length, played once with no loops. The remix's own funny clips are the hook; the drop is four before/after pairs of the same stone, each captioned for what the photo shows.

| Time | Music | Picture |
|---|---|---|
| 0.0s | Build | The hook's own footage (`assets/hooks/hook-04.mp4`), frame for frame, no text |
| 10.0s | Last thump of the build | Before: "Broken." (quartzite counter edge) |
| 10.4s | Drop | After: "Rebuilt." Then Hard water / Cleaned (granite shower floor), Etched / Polished (Jura limestone counter), Cracked / Repaired (black marble counter). One photo per beat |
| 14.7s | Ending, then 1.6s of silence | End card |

Two edits to the source footage:

- The first half second holds on the parrot. In the source those frames carry the big "4" sequence number.
- The remix artist's own face (a third of a second, just before the drop) is replaced by the first "before" photo, so the reel doesn't look like his endorsement.

**Footage rights are not cleared either.** The clips belong to whoever filmed them, and they show real people (the woman falling, the cyclist). A music license would not cover them. Treat this version as a draft until that is settled.

Photos come from the site repo (`expertstonerepair`, `frontend/public/assets/job-photos/`), resized to 2000px. File names match the site's.

## Compliance

- Every photo is real. No AI footage, so no "Dramatization" label and no AI-content flag needed.
- Badges say what each stretch shows: "Before · real customer stone", "After · finished Expert Stone Repair jobs", "On the job · Expert Stone Repair crew".
- Before and after photos get the same treatment. Nothing is graded to look worse or better.
- Video 01: the before and after photos are mostly different jobs, and the end card says so. Video 02: each pair is the same stone. It carries only the Before / After tags and captions; the "real jobs" badge and the end-card fine print were removed at Bowtie Effect's request.
- No RexPro, etch, warranty, lifespan or price claims. "Restore. Don't replace." is a tagline, not a promise about any one job.
- End card carries NV Lic. NV-0088050.

## Sign-off list

- [ ] Music rights (above).
- [ ] Video 02 only: rights to the funny clips, and whether the client wants a stranger's fall in their ad.
- [ ] Robert confirms each "before" caption matches the damage: Split, Etched, Chipped, Hard water, Dull, Broken, Weathered, Cracked, Cracked through.
- [ ] Video 02: Robert confirms the four pairs and their captions: Broken / Rebuilt, Hard water / Cleaned, Etched / Polished, Cracked / Repaired.
- [ ] Robert is happy for the crew photos (faces visible) to run in a reel. They are already on the website.

## Posting

- `02-funny-hook-drop` is scheduled in Metricool (brand Expert Stone Repair) as an Instagram + Facebook Reel for **Wed 2026-12-09, 9:30 AM PT**. Cover frame at 13.9s ("After · Repaired.").
- It took the slot of the quartz / quartzite Reel, which moved to Thu 2026-12-10, 9:00 AM PT.
- Caption opens with the triplet Bowtie Effect asked for: "Expert Stone Repair restores marble, quartzite, and granite countertops and flooring in Henderson, Summerlin, and Las Vegas." The same line is the Facebook Reel title.
- It was scheduled before the music and hook-footage rights were cleared (see the sign-off list).

## Rebuild

```
python3 tools/beat_track.py campaigns/esr-beat-hooks
node tools/beat_render.js campaigns/esr-beat-hooks --preview   # stills in build/preview/
node tools/beat_render.js campaigns/esr-beat-hooks
```
