# Stain Wranglers: "Caught filming" pool deck skit (Dec 2026)

One 12s vertical skit (9:16) for Reels, TikTok and Shorts, made with Seedance 2.5. It uses the format in `templates/caught-filming/`.

**Story:** the homeowner slides open her patio door and catches Justin mid-selfie: "Hey, what's up, guys? Justin here with Stain Wranglers. Today we're restoring this travertine—". He freezes, fumbles the phone into the pool, drops to one knee on the freshly sealed travertine, and says "Mornin'. Just checkin' the sealer."

## Assets

| Asset | File | Status |
|-------|------|--------|
| Character: Justin | `clients/stain-wranglers/cast/justin/character-sheet.jpg` | "Justin" element, confirmed by Bowtie |
| Voice: Justin's real voice (15s) | `clients/stain-wranglers/cast/justin/voice-ref.mp3` | Cut from his own job video |
| Location: backyard pool deck | `clients/stain-wranglers/locations/backyard-pool/plate.jpg` | New, needs approval |
| Start frame | `assets/start-frame.jpg` | New, needs approval |
| Prompt | `prompt.md` | Draft, needs approval |

Generated 2026-12-08 at 1080p, 12s, 24fps (Higgsfield job `c7c68ac6-5cb8-458e-9e77-46c821c0f651`, paid with Seedance cashback credits). Raw Seedance output, before captions and labels: `out/caught-filming-pool-raw.mp4`.

Review of the raw take:
- Both lines are spoken in order. A speech-to-text check heard "Stain Rangers" and a clipped "travertine—". Listen to confirm both words are clear.
- He tosses the phone over his shoulder into the pool (about 6–7.5s) instead of letting it slip. The splash is in frame.
- He kneels on all fours, not on one knee.
- Continuity slip: as he kneels (about 8s on), the floor machine's handle stands up and a yellow cord appears on it.
- No on-screen text and no music.

## Post (after Seedance)

Done in `post.json` with `post-kit/` (see below). The end card is still to do.

- Hook text: "When the customer walks in on you shooting content". It's on screen from frame 0 and fades out by 4.8s, before the phone toss.
- No "Dramatization" label (Bowtie, 2026-12-08: never place it).
- End card: SW monogram, "Stain Wranglers · Arizona stone & travertine restoration", (480) 259-8178, plus the ROC number if they have one.
- Turn on the platform's AI-content label when posting.

## Compliance review

- No competitor names, no claims. "Restoring this travertine" describes the job; nothing promises results, lifespan or price.
- The deck's clean vs. stained halves are AI-generated. Don't caption them as a real before/after.
- The customer is a prop and never the joke: no face, no lines.

## Sign-off list

- [ ] Bowtie: location plate, start frame and prompt.
- [ ] Justin: OK to use his face and voice in AI video.
- [ ] Justin: ROC license number for the end card, or confirmation that none is needed.
- [ ] Justin: OK for his name to be said in the video (it's in line 1).

## Take 2 (480p draft, 10s, job `ced84bdb-fe03-401c-a720-4bf9445c1f7b`)

File: `out/caught-filming-pool-take2-draft480.mp4`. It starts with the door closed. Her hand shoves the door open, and the handle goes with the door.

- Fixed: the door and handle behave correctly, her hand leaves the frame, "Justin here with Stain Wranglers" is clear, he taps the phone to stop recording, the phone lands in the pool, and he kneels on one knee.
- Still wrong:
  - an open-mouth "O" face for about 0.75s after the door opens;
  - he turns his back and throws the phone overhand, then looks back at the splash;
  - the yellow cord reappears on the floor machine's handle;
  - "travertine" is garbled at the cut-off (speech-to-text heard "trow bone");
  - line 2 lands late (8.0–9.4s).
- Cause of the yellow cord: the backyard plate (`@image2`) has a yellow cord coiled on the machine's handle, and the start frame doesn't. Seedance blends the two. Fix: leave the plate out, because the start frame already shows the whole scene.

## Take 3 (1080p, 10s, job `eb820f83-e2fe-45ef-8b4b-77642c5096c8`)

File: `out/caught-filming-pool-take3.mp4`. Same as take 2 except for the prompt's throw (underhand toss past his hip, no turning) and tighter timing.

- Better: his reaction is a closed-mouth stare with no "O" face. The door is right again.
- **"Travertine" is mispronounced.** Seedance says "trav-er-TYNE", which speech-to-text doesn't catch. Fixed in post (see below).
- Still wrong:
  - **Throw:** at about 5.5s he turns to screen-right and throws sidearm toward the pool, then looks at the pool. Seedance keeps turning him because the pool is 1.5–2 m behind him, too far for a small toss.
  - **Timing:** the door takes 3.5–5.0s, not 2.6–3.4s, so the rest slips. Line 2 is at 8.1–9.4s with about 0.6s after it.
  - **Floor machine:** the yellow cord appears on the handle again from about 6.8s. The backyard plate is still attached.
  - **Shirt:** a large gold logo appears on the back of his shirt when he kneels. The character sheet's back is plain.

## Take 3, voice fix (HyperFrames, no regeneration)

File: `out/caught-filming-pool-take3-vofix.mp4` (1080×1920, 24 fps, 10.04s). Bowtie flagged "travertine" as mispronounced, so the word was replaced in post.

- **Source of the new word:** Justin's own recording, "This is travertine floor", in `justin-travertine-crack-inspection-gold-canyon.mp4` (site repo) at 16.54–17.20s. It's now in Justin's word bank: `clients/stain-wranglers/cast/justin/words/travertine.wav` (source 16.54–17.24s).
- **Mix** (the `word_fixes` entry in `post.json`):
  - Take 3 keeps its own sound, but a volume lane mutes it from 3.49–3.535s to 4.03–4.10s. Its "tr" stays and the bad vowels go.
  - Justin's word plays from 3.50s with a high-pass at 90 Hz, a low shelf of −4 dB at 200 Hz and +5 dB at 2 kHz, which matches his indoor recording to take 3's tone.
  - Gain is +19 dB on "trav-er" and +15 dB on "teen", which matches the words either side.
- **Checks:**
  - Outside 3.48–4.22s the audio matches take 3 within 0.05 dB.
  - The picture is a re-encode of take 3 (H.264 CRF 18, PSNR 47.8 dB, so visually identical).
  - Speech-to-text reads "Today, we're restoring this travertine." The spectrogram shows a steady "ee" where take 3 had a gliding "-tyne".
- This file was hand-built and has no text. The same fix is now part of the final below.
- The rest of take 3 is unchanged: the throw, timing, cord and shirt-back notes above still apply.

## Take 3, final post (hook + voice fix)

File: `out/caught-filming-pool-take3-final.mp4` (1080×1920, 24 fps, 10.04s), built from `post.json` with `python3 post-kit/build.py campaigns/sw-caught-filming-pool`.

- **Hook:** "When the customer / walks in on you / shooting content", in Manrope 800 at 74px, ink on paper pills. It sits in the lower safe band (bottom edge at y 1240), over his jeans, so his face and phone stay clear. It fades out from 4.44s to 4.77s, before the toss.
- **No label.** The first version had "DRAMATIZATION" top-left; Bowtie had it removed and said never to place it.
- **Audio:** bit-identical to the approved voice fix (`-vofix`).
- **`hyperframes check`:** passes. The only warning is TikTok's conservative right edge (x 780) on lines 1 and 3. They end at about x 860, short of the buttons.
- Justin's OK was confirmed by Bowtie on 2026-12-08. The platform AI tag is off (Bowtie's call). There's no end card yet (the ROC question is open).

## Posted

Scheduled through Metricool on 2026-12-08 for 13:45 Pacific (14:45 Arizona): post id `459969222`, uuid `-3701043855596827951`, [planner](https://app.metricool.com/planner/calendar?blogId=7096018&openWithPostUuid=-3701043855596827951).

- **Networks:** Instagram Reel (shown on the feed), TikTok (public), Facebook Reel, and YouTube Short titled "When the customer walks in on you shooting content" (not made for kids).
- **Video:** `out/caught-filming-pool-take3-final.mp4`, hosted for Metricool as Higgsfield media `c9aae15d-3079-4fe6-9851-ec23f0ff7a75`.
- **AI tags:** off on every network.
- **Caption** (Bowtie's, with "don't" and "business" spelled out and two commas added):

  > If I don't answer my phone for the next few hours, you know why.
  >
  > Stain Wranglers restores outdoor travertine in Arizona.
  >
  > Being a business owner today requires us to put on many hats, but we are glad you found us!
