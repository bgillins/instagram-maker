# On Point Plumbing reels: the first six, plus two

9:16, 1080x1920. The same six formats as the Expert Stone Repair and Precision reels, remade for a plumber. Every shot of him is AI.

| Reel | Length | Picture | Sound |
|---|---|---|---|
| `ask-for-discount` | 11.5 s | He rolls down his truck window and looks at a red-rock mansion | Trend song, his "What?" |
| `rough-day-goat` | 10.8 s | He walks out of a plumbing warehouse and points up, then the trend's goat | The trend's own sound |
| `caught-filming` | 13.8 s | A homeowner catches him filming by her sink, his phone slips to the floor, and he ducks under the sink with empty hands | The take's own sound, AI voices |
| `not-the-right-time` | 8.6 s | He wheels in a full-size 50 gallon tank on a dolly and opens the valve on a finished install, then the trend's skydiver | The trend's track |
| `sounds-illegal` | 12.2 s | Seen from inside a sink cabinet, he checks a connected, dry drain by hand | Trend song |
| `stress-list` | 18.4 s | Nine shots, one per caption | Trend song |
| `what-plumbers-go-through` | 21.4 s | The owner's idea: he crawls through a crawl space and a summer attic to run new water lines | Live sound |
| `wrong-earbuds` | 28.1 s | The agency's idea: he and a homeowner mix up their earbuds in the garage | Live sound, narration (ElevenLabs). Music is left out for the agency to add |

Build: `python3 campaigns/on-point-six-reels/build.py [id ...]`

This repo is public, so `assets/clips/` and the MP4s are gitignored: they hold the client's likeness and third-party picture and sound.

## Sources for `assets/clips/`

AI shots: Muse Video 2 on Higgsfield, 9:16, 720p, scaled up in the build. The exact prompts are in `prompts/*.txt`, written by `prompts/make.py`.

| File | Higgsfield job | Prompt |
|---|---|---|
| `plumber-truck.mp4` (6 s) | `ad024554-46ed-4e29-8d25-6f90a59d9e5b` | `truck` |
| `estate-pans.mp4` (6 s) | `ad079d0a-3d78-45c2-b99c-9c5fcb3eba34` | `estate` |
| `plumber-point-up.mp4` (5 s) | `8d8185b2-0f2f-4f66-8e9c-2bd964b2fc3d` | `point` |
| `v2-caught.mp4` (12 s) | `e116cf05-6093-4de5-a807-d172b5fa7122` | `caught` |
| `v2-dolly.mp4` (4 s) | `d4ffc9ee-226f-4215-b7e2-275dd22b7d2a` | `dolly` |
| `v2-valve.mp4` (4 s) | `e24702ca-e562-44e9-994b-6b4448229d68` | `valve` |
| `v2-undersink.mp4` (10 s) | `62336e71-6bdf-4ee1-bed5-2c9b4106eb92` | `undersink` |
| `v2-stress-open.mp4` (6 s) | `62ee4eb5-dedc-4978-8b62-223944343984` | `stress-open` |
| `v2-toomuch.mp4` (4 s) | `d5e23f09-fc4b-4f09-8b46-af09d99379b3` | `toomuch` |
| `v2-bigjobs.mp4` (4 s) | `5544d656-9932-4006-8703-79ec3eab261b` | `bigjobs` |
| `v2-underquote.mp4` (4 s) | `d2dcf8c3-8b56-4e8a-98eb-02866c0ad67b` | `underquote` |
| `v2-night.mp4` (4 s) | `4085f5d3-e8d9-465b-9a9f-78eea7f115d5` | `night` |
| `v2-dayoff.mp4` (4 s) | `99b1854b-a822-428f-a61d-91ceaeb2f27b` | `dayoff` |
| `v2-greatroom.mp4` (4 s) | `e2a8dda9-178f-450c-af2e-961dd237c794` | `greatroom` |
| `hard-crawl.mp4` (6 s) | `83f4ed61-315d-4a3b-9a72-ed9076fa25e8` | `crawl` |
| `hard-crawlwork.mp4` (5 s) | `77592ba8-7605-4ac2-8b3d-0d5999eb22cf` | `crawlwork` |
| `hard-attic.mp4` (6 s) | `1a983320-2cd4-4dea-8568-e778283c74f0` | `attic` |
| `hard-atticwork.mp4` (5 s) | `4f1eecba-f020-43d6-b169-80c359f292cf` | `atticwork` |
| `hard-out.mp4` (4 s) | `cd173865-522a-4457-86f7-a0f09a4c6c07` | `out` |
| `buds-bump2.mp4` (13 s) | `493e6cf1-88d9-4e97-841e-8bc88ffa1e46` | `hp-bump` |
| `buds-her.mp4` (7 s) | `229bc520-d604-4dcc-9f25-fe99bfa8a176` | `hp-her` |
| `buds-him.mp4` (12 s) | `55e37085-6cee-45e9-a87f-f06f7783b4c0` | `hp-him` |
| `buds-look.mp4` (6 s) | `418ba22b-1abd-4c27-a31b-693c3ea4fdfe` | `hp-look` |
| `stress-a.mp4` (12 s) | `5c653689-a478-44e8-a7b3-e2d5572a3be9` | `stress-a` |
| `stress-b.mp4` (12 s) | `86ca0d33-26d3-43f9-814e-9570b9e17abc` | `stress-b` |

- Only two shots of `stress-a` (the bucket, the washer) and one of `stress-b` (the front door) are still used. The third shot of `estate-pans` is not used: its sinks have no drains.
- **Stills first.** Each plumbing shot starts as a still (`prompts/plates.py`, then edits). Check the plumbing at full size, fix it, and only then animate it with the still as @Image2 (job IDs in `PLATE` in `prompts/make.py` and in `prompts/plates-approved.json`). The `plate-bigjobs` and `plate-toomuch` stills were dropped.
- `wrong-earbuds` uses three references only: him, an invented homeowner (`f8485521-83d7-4eaf-96fb-2a38f36f5ebe`) and a garage (`0de73b7b-a22c-4f8d-937f-030f9f7f8e12`). Its song goes in from 9.5 s to 13.9 s. `wrong-earbuds-sample-music` is the same cut with a made-up ElevenLabs pop song, to hear the joke; it isn't for posting.
- `buds-narration.wav`: ElevenLabs voice `JBFqnCBsd6RMkjVDRZzb`, "How to get away with murder. Step one. Find someone who willingly came to your home. Step two. Make sure he works alone.", with 1.4 s of silence in front.
- Rejected: the over-ear headphone takes `06336bb1-7c82-4497-9369-3da25fea8fab`, `4f7d037a-64bc-41f4-b655-7d9f4ba38052`, `1f25209d-f10d-49fc-9edc-e6c8e6b34de3`, `38d3658d-3069-46da-bac4-62ee4c97a158`, `68da8a91-f73d-45c3-9ce6-f6e0e8bf7a89`.
- `stress-a-clean.mp4`: made by `clean_bucket.py`, which paints out a white bucket-handle grip that read as a cigarette.
- Rejected by the agency (bad plumbing, phone thrown, tank too small, leaks): caught `f3b27090-68bd-4035-83a8-2503cb103f90`, heater `91214f7e-84cd-4cd1-bf5d-6ac738784c2b`, under-sink `7cbdb60a-6118-48c2-8a7c-2bfc26b8c371`, stress-open `b343eeb5-5713-4b3e-b2e6-742f0e2edde4`.
- Other rejected takes: caught `7d7ac516-7848-4ce1-9600-98cacb7267cb` (his head stays outside the cabinet), truck `307ae67e-94c7-4954-a2fc-e0670d0c4345` (he looks the other way after the cut), heater `587878e7-957c-472c-9469-bc7dfd9881eb` (he moves a tank with its pipes already on).
- `ref-skydiver.mp4`, `reference-goat.mp4`, `track-*`: the same files as `campaigns/precision-six-reels`, see its README on branch `claude/sweet-thompson-pni2wt`.

## Before posting

- [ ] The plumber looks over the plumbing in every shot.
- [ ] The client's OK on his AI likeness, the AI voice and the jokes.
- [ ] The client confirms the phone number and license number on the end card.
- [ ] Rights to the trend songs, the goat clip and the skydiver clip, or add the same song inside Instagram when posting.
- [ ] Turn on the platform's AI-content label for every reel. They carry no on-screen "Dramatization" label, the same as the other two clients' reels.
