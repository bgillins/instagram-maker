# Format: "When the customer walks in on you shooting content"

A 10–15s single-take skit. The homeowner's phone is the camera. She opens a door and catches the tech filming a selfie intro. He panics, loses the phone, and covers by pretending to work. The joke is always on the tech, never the customer. The job site still shows real restoration (clean vs. stained surface), so the skit doubles as proof of work.

Inspired by a trending format (tech flings his phone when the customer opens the front door). Our version changes the location, the mishap and the cover-up for each client, and never copies that video's branding or on-screen text.

Filled example: `campaigns/sw-caught-filming-pool/` (Stain Wranglers, travertine pool deck, phone into the pool).

## Beats (12s)

| Time | Beat | What to vary |
|------|------|--------------|
| 0.0–0.6 | Door opens (her hand on the handle in frame) | Door type: patio slider, front door, garage, gate |
| 0.4–4.8 | Selfie intro: "Hey, what's up, guys? {NAME} here with {COMPANY}. Today we're {JOB}—" cut off on the dash | The job, said in the client's own words |
| 4.8–5.6 | Freeze: eyes lock on the camera, smile stuck | – |
| 5.6–7.2 | Mishap: the phone is lost | Into the pool, into a bucket of slurry, onto the roof, into a hedge |
| 7.2–8.6 | Cover-up action | Kneel and check the stone, start the machine, wipe the grout line |
| 8.6–10.4 | Cover-up line: short, too casual | "Mornin'. Just checkin' the sealer." |
| 10.4–12.0 | Silent hold on the cover-up | – |

Keep line 1 to about 14 words and line 2 to about 6. That fits 12 seconds at a natural pace.

## Slots to fill

1. **Character** from `clients/<slug>/cast/<name>/`: identity block plus `character-sheet.jpg`, which is the character's element in Bowtie's Higgsfield library. Before building a new character, search the library (`elements_search`) and ask Bowtie. If an element already exists, use it as the source of truth and don't make a new sheet.
2. **Voice** from the same folder: `voice-ref.mp3`, attached as `audio_references`. Use the person's real voice, with their OK.
3. **Location** from `clients/<slug>/locations/<place>/`: plate image plus its description block.
4. **Start frame**: generate one still with the plate, the character element (`<<<element-id>>>` in the prompt) and the logo (Nano Banana Pro, 9:16). Before moving on, check: face, hair and outfit match the sheet, shirt print is the logo only, eyeline fits the first beat, equipment is complete (handles, cords).
5. **Script**: the two lines above, plus the mishap and the cover-up.

Then copy the filled example's `prompt.md`. Swap the ASSETS, GEOMETRY MAP, SCRIPT, the mishap CRITICAL block, ACTION TIMING and AUDIO lines. Leave the rest as is.

## Workflow

1. Stills only (about 2 credits each): location plate if new, then the start frame. Get approval.
2. Seedance 2.5 draft: `mode: omni_reference`, `draft: true`, 480p, 12s, 9:16, `generate_audio: true` (about 36 credits). Watch it for: the right words, one voice, the mishap actually happening, no on-screen text.
3. Finalize the approved draft at 1080p with `draft_job_id` (about 192 credits).
4. Post with `post-kit/` (see CLAUDE.md): write `post.json` for the clip, preview, then render. It adds the hook caption ("When the customer walks in on you shooting content") and any word fixes from the cast's word bank. Seedance said "travertine" wrong once, so listen for it. The worked example is `campaigns/sw-caught-filming-pool/post.json`.
   - Hook: three lines, Manrope 800 at 74px, in paper pills. It sits in the lower safe band (bottom edge at y 1240) because the camera creeps in and his head rises into the top band by about 2.5s. It fades out before the mishap (4.8s in take 3), so the gag stays clear.
   - No "Dramatization" label, ever (Bowtie, 2026-12-08).
5. License: where the state requires the license number in ads, add an `end_line` to `post.json` (company · license · phone over the last 2.5 seconds or more, so `hyperframes check` counts it as readable). Example: `campaigns/fmc-caught-filming-pool/post.json` (California, CSLB). Put the number in the caption too.

Second filled example: `campaigns/fmc-caught-filming-pool/` (The Floor Maintenance Company, Orange County concrete pool deck). It uses a GPT Image 2.6 start frame, a 480p draft, then the 1080p final.
