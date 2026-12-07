# The Floor Maintenance Company

- Legal name: DiMiceli Construction Services, Inc. Mission Viejo, CA (Orange County, San Clemente, Mission Viejo).
- Owner: Vince DiMiceli. IICRC Stone, Masonry & Ceramic Tile (reg. 70236722, valid to 2027-02-28); ARDEX Academy concrete repair training.
- Phone (949) 510-4182 (tracking line (949) 775-3212). License **CSLB #661604** (on every end card). Founded 1981, "45 years" in the trade.
- Site: thefloormaintenancecompany.com (source repo `~/Programming/myfloorcompany` on Brandon's Mac; job photos in `public/images/portfolio/`, data in `src/data/business.json`).
- Services include concrete staining, resurfacing, overlays, grinding, **stamped concrete**, driveway repair, stone and tile cleaning/polishing. Their concrete line is "restore the slab you already have".
- Social: Instagram @thefloormaintenance, TikTok @thefloormaintenanceco.

## Character: Vince (AI likeness)

- Higgsfield element **"Vince - Floor Maintenance Co"**, id `1240127c-8abd-4a4f-8cfc-1c24722d4937`. Put `<<<1240127c-8abd-4a4f-8cfc-1c24722d4937>>>` in the prompt of an element-capable model (Nano Banana Pro/2, Seedance 2.0, Kling 3.0 with a start image).
- Reference sheet (front, back, face): `assets/characters/vince-character-sheet.png`.
- Look: dark salt-and-pepper hair swept back, grey stubble, black polo with The Floor Maintenance Company logo on his left chest, white undershirt, thin silver chain, light-grey pants. On job scenes swap the sneakers for tan leather work boots and add dust and release powder so it reads as real work.
- The crew cutout on the site (`crew-concrete-resurfacing.png`, trucker cap, grey tee) is **not** Vince.

## Seed frames

- `assets/seeds/vince-kneel-stamp-c.png`: **preferred.** On both knees on a blue foam pad at the slab edge beside the 2x4 form, palms pressing a slate stamp mat into the wet concrete. Orange County yard: red barrel-tile roof, bougainvillea, queen palms, lawn, marine-layer light. Higgsfield job `8fff15d8-a61c-42e0-8cb1-bb13e3761dbc`. Known flaw: the stamped squares behind him read a little like loose tiles.
- `assets/seeds/vince-kneel-stamp-d.png`: alternate, same idea. Flaw: the flex stamp folds over the form board and there's wet concrete on both sides of it. Job `760f01e8-10c5-48ec-b18a-ee4b8f8b23dd`.
- Rejected: standing on mats swinging a tamper (jobs `2fbad9ae…`, `5aa85a46…`). It looked AI-made and posed, and the block wall read as Las Vegas.

## Scene rules

- Southern California coast, not desert: red clay tile roofs, white or tan stucco, bougainvillea, queen palms, green lawn, soft marine-layer light. No cinder-block walls or desert landscaping.
- Show hands-on work up close: kneeling at the edge, hands on the stamp. Avoid heroic standing poses.
- Use Nano Banana with the Vince element for stills.

## Compliance rules for this client

- Any video built on the Vince element is AI footage of a real person: label it "Dramatization" and turn on the platform AI-content label. Get Vince's OK on his likeness before anything is posted.
- CSLB #661604 on every end card.
- No warranty, lifespan or price claims unless they give written terms.

## Review page

- None yet.

## Video clips

- `prompts/vince-kneel-stamp-broll.txt`: Seedance 2.5 B-roll prompt (8s, 1080p, 9:16, no audio, omni_reference). start_image = seed C job `8fff15d8…`, image_references = character sheet (Higgsfield media `fa1a0d3e-5b72-44cf-9e22-5aa5f2efcf3f`). First run: job `b4f88cc5-967b-4763-acff-d33cbcd391ca`, saved as `clips/vince-kneel-stamp-broll-v1.mp4` (paid with Seedance cashback). Good: natural, OC setting, pressing beat 0–4s usable. Problems: the mat lifts like a small rigid tile, the concrete under it shows no slate impression, and his face drifts a little younger by 5s.
