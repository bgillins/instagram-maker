# Character: Vince

The owner of The Floor Maintenance Company, as the on-camera tech. Paste this block word for word into every Seedance prompt's ASSETS slot, then add a `THIS SCENE:` clause for the video.

**Source of truth: the "Vince - Floor Maintenance Co" element in Bowtie's Higgsfield library.** Bowtie sent this sheet on 2026-12-08. Attach it to every video and image prompt. Don't build a new sheet or use other photos of him.

## Identity (paste into ASSETS)

> the man in the character sheet: exactly his face, hair, skin tone and build from the sheet's chest-up face panel, same age and proportions, never younger, slimmer or smoother. Late fifties, weathered sun-tanned skin with deep forehead lines and crow's feet, a long face with high defined cheekbones and a long straight nose, dark brown eyes, thick dark hair swept up and back with grey at the temples and sides, short salt-and-pepper stubble mostly grey on the chin and around the mouth. Loose untucked black short-sleeve polo with The Floor Maintenance Company logo small on his left chest (three tilted squares in orange, tan stone and grey above "The / Floor Maintenance / Company"), a white crew undershirt showing at the open collar, a thin silver chain, light grey chinos, grey-and-white chunky sneakers. Voice: {VOICE — see "Voice" below}.

## Files and IDs

| What | File | Higgsfield |
|------|------|------------|
| **Character sheet** (headless front, back, chest-up face). **Always attach.** | `character-sheet.jpg` (2000×1116, the copy Bowtie sent in chat on 2026-12-08) | Element `1240127c-8abd-4a4f-8cfc-1c24722d4937` "Vince - Floor Maintenance Co". Its image is media `925d6b6b-fb82-4fdf-bbe9-20b57fe69352`. In an image prompt, write `<<<1240127c-8abd-4a4f-8cfc-1c24722d4937>>>`. |
| **Face panel crop.** Attach it to every still as well, because the element alone drifted younger. | `face-panel.jpg` | Media `2d425878-74f1-406c-919b-a7408c4448b2` (upload; re-upload if expired) |
| Logo (shirt print) | `../../brand/logo.png` | Media `2859289f-a759-4f54-b68d-edd3e216e8dd` (upload; re-upload if expired) |
| Voice reference | none yet | Open question, see below |

## Voice

No real recording of Vince was found in the site repo (`bgillins/myfloorcompany`); the videos in `public/videos/` are AI-generated. Options:
1. Best: 15–30s of Vince talking on a job (phone video is fine). Trim it to `voice-ref.mp3` and attach it as `audio_references`, as was done for Justin.
2. Otherwise Seedance invents a voice from the prompt's text description, and it will change from video to video.

## Known drift

- **Likeness (Bowtie, 2026-12-08: "that picture doesnt look like him"):** with only the element attached, Nano Banana Pro made him younger and smoother, with dark hair and no grey. Use GPT Image 2.6 (`gpt_image_2_6`, quality high, 2k), attach `face-panel.jpg` plus the sheet, and spell out his age, grey temples and stubble. That combination matched (start frame job `5f9653b6-c8eb-464c-80cf-125694c3e94d`).
- **Shine:** Bowtie wants a plain phone-photo look ("things are too shiny"). Ask for matte, dry surfaces and no HDR glow.
- **Eyeline:** in selfie poses, models aim his eyes at the camera instead of his phone. Check the start frame before animating.
- **Logo text:** the small lettering on the polo comes out garbled unless the logo is attached and the words are spelled out in the prompt.
- **Expression:** an "excited shout" with an open O mouth is the default selfie face. Ask for a practised on-camera smile.

## Consent

His likeness is used in AI video. **Get Vince's OK before the first post** (not yet confirmed).
