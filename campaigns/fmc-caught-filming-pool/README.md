# The Floor Maintenance Company: "Caught filming" pool deck skit (Dec 2026)

One 12s vertical skit (9:16) for Reels, TikTok and Shorts, made with Seedance 2.5. It's the Stain Wranglers video (`campaigns/sw-caught-filming-pool/`) remade for The Floor Maintenance Company, with Vince in an Orange County backyard. The format is in `templates/caught-filming/`.

**Status:** final rendered 2026-12-08: `out/caught-filming-pool-final.mp4`. Bowtie approved the start frame, script and prompt the same day. Their choices: Seedance makes the voice (no recording of Vince), and the license line goes on screen. Not posted yet.

## Script

- **Line 1** (selfie intro, cut off when the door opens): "Hey, what's up, guys? Vince here with The Floor Maintenance Company. Today we're restoring this pool deck—"
- **Action:** the homeowner slides the door open. He stops dead, taps his phone to stop recording, flicks it over his shoulder into the pool, and drops to one knee to inspect the deck.
- **Line 2** (cover-up, too casual): "Mornin'. Just checkin' the sealer."
- **Hook text** (post-kit, same as Stain Wranglers): "When the customer / walks in on you / shooting content", in Inter 800, dark on off-white.

Changes from the Stain Wranglers version:
- "pool deck" replaces "travertine". This deck is concrete, which is most of FMC's real pool work, and Seedance mispronounced "travertine".
- The clip is 12s, up from 10s, because take 3 ran late.
- The toss goes over his shoulder, because the hip toss made Seedance turn him around.
- The location plate isn't attached, because Seedance mixed the plate with the start frame.

## Assets

| Asset | File | Status |
|-------|------|--------|
| Character: Vince | `clients/the-floor-maintenance-company/cast/vince/character-sheet.jpg` (element `1240127c-…`) | Bowtie's sheet |
| Start frame | `assets/start-frame.jpg` (GPT Image 2.6, job `fb0eb3fe-214f-4bb2-b0b9-1bbe2eea72cc`) | Approved |
| Likeness check | `assets/likeness-check.jpg` (start frame face next to the sheet's face panel) | For review |
| Location plate | `clients/the-floor-maintenance-company/locations/backyard-pool-oc/plate.jpg` | Built from a real FMC job photo. Not attached to the video. |
| Prompt | `prompt.md` | Approved |
| Voice | Seedance's own, from the text description | Bowtie's choice |

How the start frame got here (2026-12-08):
1. Nano Banana Pro versions made Vince too young ("that picture doesnt look like him") and too glossy.
2. Bowtie asked for GPT Image, natural and realistic, not shiny. The GPT Image 2.6 version with the face panel attached matched his face.
3. An edit moved his eyes to his phone.
4. Another edit toned the old half of the deck down to light, realistic wear: Bowtie found the moss and calcium "a bit dramatic".

## Caption (draft)

> If I don't answer my phone for the next few hours, you know why.
>
> The Floor Maintenance Company restores pool decks, concrete and stone across Orange County.
>
> Being a business owner today requires us to put on many hats, but we are glad you found us!
>
> CSLB #661604

## Compliance review

- **California license:** CSLB #661604 must be in the ad. It's in the caption, and on screen as "The Floor Maintenance Company / CSLB #661604 · (949) 510-4182" from 9.5s to the end (`end_line` in `post.json`, new in post-kit).
- The restored and worn halves are AI-generated. Don't caption them as a real before/after.
- No competitor names, no claims about results, lifespan or price.
- No "Dramatization" label.
- AI-content tag: on, per CLAUDE.md, unless Bowtie says otherwise (it was off for Stain Wranglers).

## Sign-off list

- [x] Bowtie: start frame, script and prompt (2026-12-08).
- [x] Bowtie: voice: Seedance makes it.
- [x] Bowtie: CSLB line on screen.
- [ ] Bowtie: AI tag on or off when posting.
- [ ] Vince: OK to use his face (and voice) in AI video, and to say his name in line 1.

## Draft (480p, 12s, job `d4b239e1-62f7-4ef2-96da-30dacb6ec2e0`)

File: `out/caught-filming-pool-draft480.mp4`. Everything happens in order, so the draft went straight to the 1080p final.

- **0–4.0s:** line 1, word for word (speech-to-text: 0.12–4.04s). The door slides open from about 2.5s; her hand with the gold bangle is in frame from about 2.5 to 3.8s, and the camera leans into the doorway.
- **4.5s:** he flicks the phone over his shoulder without turning.
- **5.8s:** the splash lands in the pool behind him, while he keeps a poker face.
- **6.5s:** he kneels.
- **8.7–10.2s:** line 2: "Mornin'. Just checkin' the sealer."
- **To 12s:** he rubs the deck.
- **Consistency:** the floor machine never moves, the grey temples hold, and the look stays matte.

## Final (1080p, 12s, job `1969a406-ab8d-4c89-af5d-5a23041c33b2`)

- **Raw clip:** `out/caught-filming-pool.mp4`. It's the finalized draft (HEVC, 1080x1920, 24 fps, 12.04s). The timings match the draft: line 1 runs 0.12–4.04s and line 2 runs 8.70–10.16s, both word for word.
- **Post-production (post-kit):** `out/caught-filming-pool-final.mp4` (H.264, CRF 18).
  - **Hook:** frame 0 to 4.4s, in the lower band over his legs. It ends before the phone flick, and it stays clear of his face, the phone and her hand on the door.
  - **License line:** "The Floor Maintenance Company / CSLB #661604 · (949) 510-4182", from 9.5s to the end, over the hedge and roofs. It started at 10.0s at first, but `hyperframes check` flagged under 2s on screen, too short to read, so it moved to 9.5s. It fades in during "Just checkin' the sealer" and never covers him.
  - **Audio:** untouched, with no word fixes: the source and the final both measure mean −25.7/−25.8 dB, max −5.7 dB.
