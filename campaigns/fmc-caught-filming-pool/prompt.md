# Seedance 2.5 prompt: caught filming, phone in the pool (The Floor Maintenance Company)

Status: **draft, waiting for Bowtie's approval. Nothing has been generated yet.** This is the Stain Wranglers take 3 prompt (`campaigns/sw-caught-filming-pool/prompt.md`) moved to Orange County, with three lessons from it applied:

- **No location plate attached.** In takes 2 and 3, Seedance mixed the plate with the start frame: a cord appeared on the floor machine and the machine's handle changed. The start frame already shows the whole scene.
- **"Pool deck", not "travertine".** Seedance said travertine wrong ("trav-er-TYNE"), and this deck is concrete, which is most of FMC's real pool work.
- **Over-the-shoulder flick.** The pool is about two metres behind him, which is too far for the small hip toss. Take 1's over-the-shoulder toss landed in the pool and read well, and he doesn't need to turn around for it. Take 3 also needed more time, so the clip is 12s instead of 10s.

## References (attach in this order)

| Tag | Role | File | Higgsfield ID |
|-----|------|------|---------------|
| start frame | `start_image` | `assets/start-frame.jpg` (GPT Image 2.6; door closed, no hand, eyes on his phone, matte, light wear on the old half) | job `fb0eb3fe-214f-4bb2-b0b9-1bbe2eea72cc` |
| @image1 | `image_references` | Vince's character sheet (element "Vince - Floor Maintenance Co") | media `925d6b6b-fb82-4fdf-bbe9-20b57fe69352` (element `1240127c-8abd-4a4f-8cfc-1c24722d4937`) |
| @audio1 | `audio_references` | `clients/the-floor-maintenance-company/cast/vince/voice-ref.mp3` | **Doesn't exist yet.** If Vince's recording arrives, add this row and the @audio1 lines marked below. |

Settings:
- Draft: model `seedance_2_5`, mode `omni_reference`, `draft: true`, 480p, 12s, 9:16, `generate_audio: true`.
- Then finalize at 1080p with `draft_job_id`.

## Prompt

**Caught filming, phone in the pool — 1 shot — 12s**

```
1 continuous shot. Total 12 seconds, no cuts, no transitions. Real-time throughout, no slow motion, no speed ramping anywhere.

Style: photorealistic real-world smartphone video, natural high dynamic range, true colour — a homeowner's phone filming from inside her patio door. NOT a 3D render, NOT a game engine, NOT a game-cutscene aesthetic, NOT a cartoon.
Operating style: unplanned one-take phone capture, in-camera feel, tactile real textures.
Texture: dry broom-finish concrete, cotton piqué, twill, glass and stucco, lived-in materials, everything matte — no digital gloss, no plastic sheen, no shiny or wet-looking surfaces, no HDR glow.
Skin: pore-level realism, fine vellus hair, natural asymmetry, no smoothing, no retouching.
Technical: real-time 30fps phone video, natural sensor motion blur on fast movement, each frame blending smoothly into the next. No flicker, no warping, no morphing, no frame interpolation, no frame blending, no ghosting.

NO ON-SCREEN TEXT — CRITICAL: no on-screen text of any kind anywhere in frame at any point. No captions, no subtitles, no burned-in dialogue, no auto-captions, no karaoke text, no lower thirds, no titles, no title cards, no credits, no watermarks, no timecode, no UI overlays, no social-media overlays, no camera-app interface, no interface elements. The only lettering in frame is the small logo printed on his polo. The frame is clean of all overlay graphics from first frame to last.

THE SCRIPT — CRITICAL: these are the only words spoken in this take, exactly as written, in this order, by the man on the deck. Nothing improvised, added, paraphrased, reordered, or skipped. The woman holding the camera never speaks.
1. @image1: "Hey, what's up, guys? Vince here with The Floor Maintenance Company. Today we're restoring this pool deck—"
   ("pool deck" is said in full, then he stops dead; under three seconds with no words follow)
2. @image1: "Mornin'. Just checkin' the sealer."

THE DOOR OPENS AND HE STOPS — CRITICAL: the sliding glass door starts closed, with no hand in frame. Its one black D-shaped pull handle is fixed to the panel's left stile. At 3.0s the woman's right hand reaches in from the bottom-left, grabs that pull and gives it one shove to the right. The whole glass panel — stile, pull handle and glass together — rolls right along its track and out past the right edge of frame. Her hand lets go during the shove and drops back out of frame at the bottom-left by 3.5s, empty, and never returns. The handle never comes off the door; nothing stays in her hand; no handle or bar is left in the open doorway. The rumble of the door is what stops him: he finishes "pool deck" and goes silent.

THE PHONE GOES INTO THE POOL — CRITICAL: the moment he stops talking, his thumb jabs the screen to stop recording. Then, still facing the camera with his eyes on the lens, he flips the phone backhand over his right shoulder — one quick flick of the wrist and forearm, no wind-up, his body and head never turning. The phone arcs about two metres behind him and drops into the pool with a real splash, then sinks out of sight. It never lands on the deck, never vanishes in mid-air. He never turns around, never turns his back to the camera, never looks back at the pool.

THE REACTION IS SMALL — CRITICAL: deadpan comedy played completely straight. When the door opens he gives one tiny flinch — eyes flick to the camera, half a second of stillness, mouth closes — then instant poker face. No gasp, no open-mouthed shock face, no wide-eyed freeze, no arms flung up, no mugging, no slapstick, no laughter. He is the only person in frame; the woman filming is never seen except her hand from 3.0s to 3.5s.

ASSETS:
@image1 = this man's character sheet: full body front, full body back, and a chest-up face close-up. Exactly his face, hair, skin tone and build from the face close-up, same age and proportions, never younger, slimmer or smoother: late fifties, weathered sun-tanned skin with deep forehead lines and crow's feet, a long face with high defined cheekbones and a long straight nose, dark brown eyes, thick dark hair swept up and back with grey at the temples and sides, short salt-and-pepper stubble mostly grey on the chin and around the mouth. Loose untucked black short-sleeve polo with The Floor Maintenance Company logo small on his left chest — three tilted squares in orange, tan stone and grey above "The / Floor Maintenance / Company" — a white crew undershirt showing at the open collar, a thin silver chain, light grey chinos, grey-and-white chunky sneakers. Voice: a warm, confident mid-range baritone, a friendly Southern California contractor's easy, unhurried cadence. [If Vince's recording arrives, replace the voice text with: Voice: the voice in @audio1.] THIS SCENE: filming a selfie intro on a customer's pool deck, interrupted when the homeowner opens her door, flicking the phone into the pool, then kneeling to check the sealed concrete as cover. 100% match to the face close-up in @image1.
[@audio1 = voice reference only — the timbre, pitch, pace and accent of @image1's voice. None of its words, room sound or background noise.]
The woman filming: only her right hand and wrist — a thin gold bangle — reaching in from the bottom-left to shove the door, from 3.0s to 3.5s only.
The location (from the start frame): a Southern California backyard in Mission Viejo, Orange County, seen from inside the family room through a black-aluminium sliding glass door. A broom-finish concrete pool deck with long diagonal saw-cut joints; the near half freshly resurfaced and sealed, an even light sand-grey, dry and matte; the far half around the pool old concrete that needs a clean and reseal, a slightly darker, duller, faded grey with uneven blotches, faint water spotting and light dirt near the dark grey coping — a gentle, realistic difference, nothing dramatic. A kidney-shaped pool with clear blue water, a raised spa with a dark stacked-stone wall. A commercial rotary floor machine with a round black base, grey motor housing and a long chrome handle with a black T-bar, a coiled orange extension cord, a white bucket, a pump sprayer. Queen palms, a tan block wall, a green hedge, magenta bougainvillea, cream stucco homes with red clay tile roofs, green hills, clear blue sky.

GEOMETRY MAP: camera inside the family room at chest height, right behind the closed glass slider. Black door frame up the LEFT edge and across the top. The closed glass panel fills the doorway; its slim black left stile, with the D-shaped pull handle at waist height, stands just right of the door frame. The panel opens by rolling to the RIGHT and out of frame. @image1 stands centre-left, about four metres out on the restored near half of the deck, facing the house and the camera, full body head to sneakers. The stained band of deck and then the pool are directly behind him, the pool's near edge about two metres back, the raised spa behind his right shoulder at screen-left. The rotary floor machine stands about two metres to his left at screen-right, on the old deck by the pool edge, its chrome handle angled up and back; the orange cord, bucket and sprayer just right of it. Depth: glass and door frame foreground, him mid-ground, pool and spa behind, hedge, palms and houses background, hills on the horizon. Deep focus, every plane sharp.

FIRST FRAME: open on the supplied start frame exactly, already in motion — the glass door closed, no hand in frame, @image1 seen clearly through the glass mid-intro, phone raised in his right hand, eyes on his phone screen. No empty establishing hold.

LENS LOCK = 75° (26mm) smartphone main camera, deep focus. No zoom, no focal drift, no rack focus.

CAMERA: gentle handheld — the phone in the woman's left hand at chest height, small breathing drift; as the door rolls open she leans about 30cm forward into the doorway, then holds on him, tilting down slightly to keep him framed as he kneels. Never locked, never stabilized, never gimbal-glide, never floaty drone — real hand-held phone weight, breath, human over-correction, every frame mid-move but smooth and continuous in its own travel.

LIGHT: clear Southern California December morning sun from high camera-right, soft-edged short shadows falling screen-left, cool blue skylight filling the shadow side of his face, the interior door frame in shade. A faint reflection of the room on the glass until it slides away. Faithful skin; sunlit concrete highlights roll off without clipping.
COLOUR: ~60% warm sand-grey and cream from the concrete, stucco and block wall; ~25% green and blue from the palms, hedge, pool and sky; ~10% black from his polo, the door frame and the floor machine; small magenta and terracotta accents from the bougainvillea and roof tiles.

ATMOSPHERE: clean coastal air with a faint soft haze on the distant hills. The only thing in the air is the splash spray from the phone, falling back within a second.

ACTION TIMING:
0.0–3.0s: door closed, no hand in frame. Through the glass, @image1, phone raised, says "Hey, what's up, guys? Vince here with The Floor Maintenance Company. Today we're restoring this pool deck—" with bright on-camera energy, his open left hand presenting the deck beside him, eyes on his phone screen.
3.0–3.8s: her hand reaches in from the bottom-left, grabs the pull and shoves; the glass panel and its handle roll right and out of frame. Her hand drops back out of frame, empty, by 3.5s. @image1 finishes "pool deck" at 3.9s and stops dead.
3.9–4.4s: @image1 says nothing in this beat: one tiny flinch, eyes flick to the camera, a beat of stillness, mouth closes.
4.4–5.0s: @image1 says nothing in this beat: his thumb jabs the screen, then one quick backhand flick sends the phone over his right shoulder. He stays facing the camera, eyes on the lens.
5.0–5.6s: @image1 says nothing in this beat: the phone splashes into the pool behind him. He doesn't turn or look back; poker face.
5.6–7.2s: @image1 says nothing in this beat: he drops to one knee right where he stands, palm flat on the restored concrete, sliding it across the surface, nodding at it with total seriousness. Rings spread across the pool behind him.
7.4–9.0s: still kneeling, @image1 glances up at the camera with a tight, too-casual smile and says "Mornin'. Just checkin' the sealer."
9.0–12.0s: @image1 says nothing in this beat: he holds the camera's eye for a beat, then looks back down and rubs the concrete with two fingers, nodding slowly. The pool settles, a last few bubbles rising.
Micro-motion: the polo and chinos creasing as he kneels, the silver chain swinging slightly, palm fronds stirring in a light breeze.

PHYSICS: real gravity and bodyweight. The glass panel rolls on its track with real mass and thumps its stop out of frame. The 200-gram phone spins on a true ballistic arc, enters the water edge-first, throws a crown of droplets that spatter and darken the coping, sends rings outward, and sinks. His knee takes his weight on the concrete, the twill compressing; his palm drags with friction. The floor machine is heavy and never moves. Contact shadows under sneakers, knee and equipment. Nothing floats, nothing slides.

ACTING: natural blinking, active brows — lifted during the intro; on the door, one small flinch and a hard swallow, then a flat, too-calm face as he kneels, one quick lift on "Mornin'." Eyes on his phone screen for line 1, a flick to the lens when the door opens and held on the lens through the flick, then down at the concrete, then up at the lens for line 2.

AUDIO: fully diegetic, on the phone's microphone.
0.0–3.0s: his voice through the closed glass — slightly dulled by the glass but every word clearly understandable.
Line 1 — @image1, 0.2–3.9s: "Hey, what's up, guys? Vince here with The Floor Maintenance Company. Today we're restoring this pool deck—" — upbeat practised on-camera energy, lifting on "guys?", stress on "Floor Maintenance Company," then nothing.
3.0–3.8s: the latch click, then the aluminium slider rumbling along its track and thumping its stop; after it, open outdoor air and his voice clear.
Silence 3.9–7.4s — no words. Carried by the pool pump hum and a mockingbird, a tiny tap of his thumb on glass, the phone's sharp plunk into the water at about 5.2s with a patter of spray on concrete, then his knee settling and his palm scraping the dry deck.
Line 2 — @image1, 7.4–9.0s: "Mornin'. Just checkin' the sealer." — a notch too casual, slightly higher than his normal register, quick and breezy, stress on "sealer," a small nervous exhale after.
9.0–12.0s — no words: water lapping the pool tile, the pump hum, the mockingbird.
These are the only words spoken, by @image1 only, in this order — no invented dialogue, no substituted words, no extra sentences, no voice from the woman filming. No music, no score, no singing, no humming, no laugh track, no ambient pad, no swell, no drone, no rising tone, no comedic sound effects, no added foley beyond what is physically in frame, no voices off-frame beyond the scripted lines.

LOCKS: in order — door closed, selfie intro, door rolls open, he stops, small flinch, thumb on screen, over-the-shoulder flick, splash, kneel, cover-up line, held look, slow nod. One continuous take from one position. He faces the camera the whole time and never turns his back. After 3.8s the doorway is open and empty: no glass, no handle, no hand in frame. The phone ends in the pool and stays there. He stays identical to @image1 — face, swept-back dark hair with grey temples, salt-and-pepper stubble, black polo with only the small logo on the left chest and nothing added to the back or sleeves, white undershirt, silver chain, light grey chinos, grey-and-white sneakers. The floor machine stays exactly as in the start frame for all 12 seconds: same spot, same chrome handle at the same angle, same look and colours, no cords or coils appearing on it, nothing added to it, never touched, never moved. The backyard stays identical to the start frame. Sun direction and colour constant. Skin reads true cinematic matte — zero shine on forehead, nose bridge and cheekbones, real fine even pore texture, light absorbed like true subsurface scattering, rendering true and natural, never plastic — no acne, no blemishes, no rough pores, fine flattering texture that keeps every face looking good. No CGI, no rendered look, no digital cleanliness, no AI smoothness, no frozen posing, no stabilized glide, no frame interpolation, no dropped frames.
```
