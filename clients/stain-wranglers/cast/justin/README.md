# Character: Justin

The owner, Justin Brevik, as the on-camera tech. Reuse this block word for word in every Seedance prompt's ASSETS slot, then add a `THIS SCENE:` clause for the video.

**Source of truth: the "Justin" element in Bowtie's Higgsfield library** (`character-sheet.jpg` here). Bowtie confirmed on 2026-12-08 that this sheet is Justin. Attach it in every video and image prompt. Don't build a new sheet or swap in other photos of him.

## Identity (paste into ASSETS)

> about 180cm, lean build, fair lightly freckled skin rendering true and natural, never cool-shifted. Long narrow face, long straight nose. Short brown hair, neatly cut and swept to the side, slightly receding at the temples; bare head, no hat. Clear acrylic glasses with a squared double-bridge frame, permanent and present in every frame. Full brown beard with warm reddish tones, fuller on the chin and jaw. Black crew-neck cotton tee with a small tan-gold S-over-W serif monogram on the left chest only, no words beneath it; light-wash straight-leg jeans; brown leather lace-up work boots. Voice: the voice in the attached voice reference — relaxed baritone, warm and plainspoken, unhurried Arizona-casual pace, a friendly contractor's cadence.

## Files and IDs

| What | File | Higgsfield |
|------|------|------------|
| **Character sheet** (front body, back body, face). **Always attach this.** | `character-sheet.jpg` | Element `f1c4a5d2-1af6-410b-a8df-6287f81a4f35` ("Justin"), image job `13fdd3a3-0ec0-41ea-aab9-595622113352`. In an image prompt write `<<<f1c4a5d2-1af6-410b-a8df-6287f81a4f35>>>`. For Seedance 2.5 attach the image job as an `image_references` entry. |
| Voice reference, 15s, his real voice | `voice-ref.mp3` | Media `15bdaad9-e9d3-4bb6-b9c2-7a237b898c58` |
| SW monogram (shirt print) | `sw-monogram.png` | Media `23cbafc8-2f76-48aa-84b9-a7d324af1597` |
| Frames from a site video (grey cap). Not used for identity. | `real-face-refs.jpg` | Media `1e87ecc7-d539-4f09-a8a2-7315935d4a39` |

Two other elements are in the library. Don't use them:
- `9dcd2491-7965-4605-8766-28179c191c10` "Justin - Stain Wranglers" uses the same image as "Justin". Use "Justin".
- `2a672bb2-2f8e-47fa-9770-87d6709fd063` "Justin (real face) - Stain Wranglers" was built by Claude from site-video frames, with a black cap, dark jeans and a towel. It was replaced by "Justin".

Voice source: `public/assets/video/library/justin-travertine-crack-inspection-gold-canyon.mp4` in the site repo (`bgillins/stain-wranglers`), 0.0–15.0s, loudness-normalised. Text: "All right. So today what we're doing is we're going to repair this cracked tile and that cracked tile. We're going to take out the grout joints, remove the thinset and mortar, shape it up, get it ready for the new tiles, and replace those."

Uploaded media can expire. If a generation rejects an ID, upload the file again and update this table. The element and image job don't expire.

## Word bank (`words/`)

Justin's real recordings of words AI voices get wrong. Use them through `post-kit` (`word_fixes` in a campaign's `post.json`). Each file is 48 kHz mono WAV, trimmed to the word.

| Word | File | Source (site repo) | Mix that worked |
|------|------|--------------------|-----------------|
| travertine (TRAV-er-teen) | `words/travertine.wav`, 0.70s | `justin-travertine-crack-inspection-gold-canyon.mp4`, 16.54–17.24s, indoors | `eq: indoor-to-outdoor`, `volume: 2.82`, `gain_db: [[0,10],[0.38,10],[0.44,6]]` (he stresses "teen") |

To add a word, find it with speech-to-text word timings on his real videos and trim it with a little room either side. Then add a row here.

## Known drift

- **"Travertine":** he says TRAV-er-teen. In take 3 of the caught-filming skit, Seedance said "trav-er-TYNE", and speech-to-text doesn't catch the difference, so listen for it. His real recording of the word is at 16.54–17.20s of `justin-travertine-crack-inspection-gold-canyon.mp4` (site repo). It's in the word bank below. Use it through a `word_fixes` entry in `post.json` (example: `campaigns/sw-caught-filming-pool/post.json`).
- **Logo:** the sheet's chest logo has "STAIN WRANGLERS" plus two small lines that come out as fake lettering. In generated shots, ask for the monogram only: attach `sw-monogram.png` and say "monogram only, no words".
- **Front panel:** the sheet's front panel is headless. The face comes from the close-up panel. Say "exactly his face from the close-up".
- **Eyeline:** in selfie poses, models point his eyes at the camera or the deck instead of his phone. Check the start frame before animating.

## Consent

His likeness and voice are used in AI video. Bowtie confirmed his OK on 2026-12-08, before the first post.
