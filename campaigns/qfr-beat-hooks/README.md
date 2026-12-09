# Quality First Restorations: beat-cut reel

One trend reel with no voiceover: a funny hook cut to music, then real before/after job photos on the drop. It reuses hook 04 from `campaigns/esr-beat-hooks` (see that README for the hook table and beat grid).

## 01-funny-hook-drop (17.5s)

| Time | Beats | Picture | Caption |
|---|---|---|---|
| 0.0–10.5s | −1 to 18.3 | The remix's own footage (parrot, bike, sheep), in sync with the music | none |
| 10.5–14.7s | 18.3 to 26 | Four before/after pairs, one photo per beat | below |
| 14.7–17.5s | 26 to 28 + hold | End card: logo, name, "Call or text 24/7 for a free estimate.", phone, areas, NV Lic. 91110 | |

| Pair | Job (site repo `public/media/area-jobs/`) | Before | After |
|---|---|---|---|
| 1 | Centennial Hills garage ceiling by the water heater | Stained. | Repaired. |
| 2 | Desert Shores shower wall rebuild | Torn out. | Retiled. |
| 3 | Whitney garage wall and ceiling | Bare studs. | Finished. |
| 4 | Cadence walk-in closet | Cut open. | Rebuilt. |

The music plays once at its original length and ends at about 15.9s.

## Compliance

- Every pair is one job, taken from the same project entry in the site's `src/data/community-projects.ts`.
- Captions say what the photo shows. Three of the four "before" photos show the area after the crew opened it, so they read "Torn out", "Bare studs" and "Cut open", not as the original damage.
- NV Lic. 91110 is on the end card. "Free estimate" is the offer on the client's site. No price, insurance or mold-health claims.
- No AI footage, so no AI-content label is needed.

## Sign-off list

- [ ] **Music rights.** The track is a French Fuse remix. It needs permission or a license before posting, or swap in the platform's licensed version of the sound.
- [ ] **Hook footage rights.** The opening clips are third-party footage, not ours.
- [ ] Client or Bowtie Effect approval of the four pairs and captions.
- [ ] Company name: the site says "Quality First Restorations", the logo says "1st Quality Restoration". The end card shows both.

## Posting

Not scheduled. The Metricool brand is "Quality First".

## Rebuild

```
python3 tools/beat_track.py campaigns/qfr-beat-hooks
node tools/beat_render.js campaigns/qfr-beat-hooks --preview
node tools/beat_render.js campaigns/qfr-beat-hooks
```
