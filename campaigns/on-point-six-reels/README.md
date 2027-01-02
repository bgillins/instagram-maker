# Six reels (On Point Plumbing)

9:16, 1080x1920. The same six formats as the Expert Stone Repair and Precision reels, remade for a plumber. Every shot of him is AI.

| Reel | Length | Picture | Sound |
|---|---|---|---|
| `ask-for-discount` | 11.5 s | He rolls down his truck window and looks at a red-rock mansion | Trend song, his "What?" |
| `rough-day-goat` | 10.8 s | He walks out of a plumbing warehouse and points up, then the trend's goat | The trend's own sound |
| `caught-filming` | 13.8 s | A homeowner catches him filming by her sink, and he pretends to fix the trap | The take's own sound, AI voices |
| `not-the-right-time` | 8.6 s | He installs a water heater, then the trend's skydiver | The trend's track |
| `sounds-illegal` | 12.2 s | Seen from inside a sink cabinet, he takes the trap apart | Trend song |
| `stress-list` | 18.4 s | Nine plumbing shots, one per caption | Trend song |

Build: `python3 campaigns/on-point-six-reels/build.py [id ...]`

This repo is public, so `assets/clips/` and the MP4s are gitignored: they hold the client's likeness and third-party picture and sound.

## Sources for `assets/clips/`

AI shots: Muse Video 2 on Higgsfield, 9:16, 720p, scaled up in the build. The exact prompts are in `prompts/*.txt`, written by `prompts/make.py`.

| File | Higgsfield job | Prompt |
|---|---|---|
| `plumber-truck.mp4` (6 s) | `ad024554-46ed-4e29-8d25-6f90a59d9e5b` | `truck` |
| `estate-pans.mp4` (6 s) | `ad079d0a-3d78-45c2-b99c-9c5fcb3eba34` | `estate` |
| `plumber-point-up.mp4` (5 s) | `8d8185b2-0f2f-4f66-8e9c-2bd964b2fc3d` | `point` |
| `caught-filming.mp4` (12 s) | `f3b27090-68bd-4035-83a8-2503cb103f90` | `caught` |
| `water-heater-work.mp4` (6 s) | `91214f7e-84cd-4cd1-bf5d-6ac738784c2b` | `heater` |
| `under-sink.mp4` (10 s) | `7cbdb60a-6118-48c2-8a7c-2bfc26b8c371` | `undersink` |
| `stress-open.mp4` (6 s) | `b343eeb5-5713-4b3e-b2e6-742f0e2edde4` | `stress-open` |
| `stress-a.mp4` (12 s) | `5c653689-a478-44e8-a7b3-e2d5572a3be9` | `stress-a` |
| `stress-b.mp4` (12 s) | `86ca0d33-26d3-43f9-814e-9570b9e17abc` | `stress-b` |

- `stress-a-clean.mp4`: made by `clean_bucket.py`, which paints out a white bucket-handle grip that read as a cigarette.
- Rejected takes: truck `307ae67e-94c7-4954-a2fc-e0670d0c4345` (he looks the other way after the cut), heater `587878e7-957c-472c-9469-bc7dfd9881eb` (he moves a tank with its pipes already on).
- `ref-skydiver.mp4`, `reference-goat.mp4`, `track-*`: the same files as `campaigns/precision-six-reels`, see its README on branch `claude/sweet-thompson-pni2wt`.

## Before posting

- [ ] The client's OK on his AI likeness, the AI voice and the jokes.
- [ ] The client confirms the phone number and license number on the end card.
- [ ] Rights to the trend songs, the goat clip and the skydiver clip, or add the same song inside Instagram when posting.
- [ ] Turn on the platform's AI-content label for all six. They carry no on-screen "Dramatization" label, the same as the other two clients' reels.
