# Six reels (Precision Floor & Surface Restoration)

9:16, 1080x1920. Same six formats as the Expert Stone Repair reels, remade for Andrew.

| Reel | Length | Picture | Sound |
|---|---|---|---|
| `ask-for-discount` | 11.5 s | AI Andrew in his truck, AI Virginia estate | Trend song, his "What?" |
| `rough-day-goat` | 9.9 s | AI Andrew, AI goat | The clips' own sound, no music |
| `caught-filming` | 13.8 s | AI Andrew in an AI kitchen | The take's own sound, AI voices |
| `not-the-right-time` | 8.6 s | Real job clips, then the trend's skydiver | The trend's track |
| `sounds-illegal` | 12.2 s | Real marble island polish | Trend song |
| `stress-list` | 18.4 s | Real job clips | Trend song |

Build: `python3 campaigns/precision-six-reels/build.py [id ...]`

This repo is public, so `assets/clips/` and the MP4s are gitignored: they hold Andrew's likeness and third-party picture and sound.

## Sources for `assets/clips/`

| File | Source |
|---|---|
| `andrew-truck.mp4` | Higgsfield job `e3565695-45ac-40d4-b6fb-fe652127c55b` (6 s) |
| `andrew-truck-clean.mp4` | The same take with a white glint painted off his nose, frame by frame (OpenCV inpaint) |
| `andrew-point-up.mp4` | `fd5782e1-82b1-4895-b315-3c32444951af` (5 s) |
| `goat.mp4` | `5cf79c16-d3fd-4b7d-82d8-e8f176596cf9` (5 s) |
| `caught-2.mp4` | `ef94fd60-9144-40bc-b215-b12f5711b2ac` (12 s). Spare: `0d4c42cd-e146-468f-83b9-1b55fcd63a39`, where he keeps smiling when caught |
| `estate-pans.mp4` | `1613c4b0-a751-4389-a965-1d8490ee0c99` (6 s) |
| Kitchen still | `99dbaa47-3cf8-47b9-8ec6-301d808349c7` |
| Job clips | `public/assets/real-work/` in the site repo |
| `track-discount.mp3`, `track-illegal.mp3` | Higgsfield audio `08d01648-b5c0-4617-9b30-3668cea7f8e3`, `1e579cfc-30cf-458b-88da-8684ab8ff9bf` |
| `track-stress.m4a` | First audio stream of Inspiration Board `ref004.mp4` |
| `ref-skydiver.mp4` | Inspiration Board `ref001.mp4` |

All AI shots: Muse Video 2, 9:16, 720p, scaled up in the build.

## Before posting

- [ ] Andrew's OK on his AI likeness in video, the jokes and the AI voice (`ask-for-discount`, `rough-day-goat`, `caught-filming`).
- [ ] Rights to the trend songs and the skydiver clip, or add the same song inside Instagram when posting.
- [ ] A second worker is visible at the left edge of the marble clip in `stress-list`: get their OK or crop.
- [ ] License number for the end card, if Virginia requires it in ads.
- [ ] Turn on the platform's AI-content label for the three AI reels.
