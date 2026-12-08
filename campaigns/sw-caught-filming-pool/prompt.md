# Seedance 2.5 prompt: caught filming, phone in the pool

Status: **take 3 (1080p, job `eb820f83-e2fe-45ef-8b4b-77642c5096c8`). Seedance said "trav-er-TYNE", which was fixed in post with Justin's real recording: `out/caught-filming-pool-take3-vofix.mp4` (see README).** Same as take 2 except for the throw (he stays facing the camera and tosses the phone underhand backward past his hip) and tighter timing (line 2 at 6.2–7.8s, then a held look). Earlier: Take 1 (job `c7c68ac6-5cb8-458e-9e77-46c821c0f651`, 1080p, 12s) had problems: her hand kept holding the door handle, his reaction was too big, he kept talking after the door opened, and the floor machine handle changed. Take 2 starts with the door closed, so the door opening stops him mid-line. It also makes the reaction small, locks the machine, and cuts the video to 10s.

## References (attach in this order)

| Tag | Role | File | Higgsfield ID |
|-----|------|------|---------------|
| start frame | `start_image` | `assets/start-frame.jpg` (door closed, no hand) | job `5bcd0b17-2fc3-49fd-9399-da7830060480` |
| @image1 | `image_references` | `clients/stain-wranglers/cast/justin/character-sheet.jpg` ("Justin" element) | job `13fdd3a3-0ec0-41ea-aab9-595622113352` |
| @image2 | `image_references` | `clients/stain-wranglers/locations/backyard-pool/plate.jpg` | job `f2a2554c-4a6d-4983-885f-21618c850726` |
| @audio1 | `audio_references` | `clients/stain-wranglers/cast/justin/voice-ref.mp3` | media `15bdaad9-e9d3-4bb6-b9c2-7a237b898c58` |

Settings: model `seedance_2_5`, mode `omni_reference`, duration 10, resolution 1080p, aspect 9:16, `generate_audio: true`.

## Prompt

**Caught filming, phone in the pool — 1 shot — 10s**

```
1 continuous shot. Total 10 seconds, no cuts, no transitions. Real-time throughout, no slow motion, no speed ramping anywhere.

Style: photorealistic real-world smartphone video, natural high dynamic range, true colour — a homeowner's phone filming from inside her patio door. NOT a 3D render, NOT a game engine, NOT a game-cutscene aesthetic, NOT a cartoon.
Operating style: unplanned one-take phone capture, in-camera feel, tactile real textures.
Texture: matte stone, cotton, denim, glass and stucco, lived-in materials, no digital gloss, no plastic sheen.
Skin: pore-level realism, fine vellus hair, natural asymmetry, no smoothing, no retouching.
Technical: real-time 30fps phone video, natural sensor motion blur on fast movement, each frame blending smoothly into the next. No flicker, no warping, no morphing, no frame interpolation, no frame blending, no ghosting.

NO ON-SCREEN TEXT — CRITICAL: no on-screen text of any kind anywhere in frame at any point. No captions, no subtitles, no burned-in dialogue, no auto-captions, no karaoke text, no lower thirds, no titles, no title cards, no credits, no watermarks, no logos, no timecode, no UI overlays, no social-media overlays, no camera-app interface, no interface elements. The frame is clean of all overlay graphics from first frame to last.

THE SCRIPT — CRITICAL: these are the only words spoken in this take, exactly as written, in this order, by the man on the deck. Nothing improvised, added, paraphrased, reordered, or skipped. The woman holding the camera never speaks.
1. @image1: "Hey, what's up, guys? Justin here with Stain Wranglers. Today we're restoring this travertine—"
   ("travertine" is said in full, all three syllables, then he stops dead; under three seconds with no words follow)
2. @image1: "Mornin'. Just checkin' the sealer."

THE DOOR OPENS AND HE STOPS — CRITICAL: the sliding glass door starts closed, with no hand in frame. Its one black D-shaped pull handle is fixed to the panel's left stile. At 2.6s the woman's right hand reaches in from the bottom-left, grabs that pull and gives it one shove to the right. The whole glass panel — stile, pull handle and glass together — rolls right along its track and out past the right edge of frame. Her hand lets go during the shove and drops back out of frame at the bottom-left by 3.1s, empty, and never returns. The handle never comes off the door; nothing stays in her hand; no handle or bar is left in the open doorway. The rumble of the door is what stops him: he finishes "travertine" and goes silent.

THE PHONE GOES INTO THE POOL — CRITICAL: the moment he stops talking, his thumb jabs the screen to stop recording. Then, still standing square to the camera with his eyes on the lens, he drops his right hand to his hip and tosses the phone underhand backward past his hip — one short, low toss of about a metre, no wind-up, arm never above his waist, never over his shoulder. His body and head do not turn at all. The phone drops into the pool just behind him with a real splash and sinks out of sight. It never lands on the deck, never vanishes in mid-air. He never turns around, never turns his back to the camera, never looks back at the pool.

THE REACTION IS SMALL — CRITICAL: deadpan comedy played completely straight. When the door opens he gives one tiny flinch — eyes flick to the camera, half a second of stillness, mouth closes — then instant poker face. No gasp, no open-mouthed shock face, no wide-eyed freeze, no arms flung up, no mugging, no slapstick, no laughter. He is the only person in frame; the woman filming is never seen except her hand from 2.6s to 3.1s.

ASSETS:
@image1 = this man's character sheet: full body front, full body back, and a face close-up — about 180cm, lean build, fair lightly freckled skin rendering true and natural, never cool-shifted. Long narrow face, long straight nose. Short brown hair, neatly cut and swept to the side, slightly receding at the temples; bare head, no hat. Clear acrylic glasses with a squared double-bridge frame, permanent and present in every frame. Full brown beard with warm reddish tones, fuller on the chin and jaw. Black crew-neck cotton tee with a small tan-gold S-over-W serif monogram on the left chest only, no words beneath it; light-wash straight-leg jeans; brown leather lace-up work boots. Voice: the voice in @audio1 — relaxed baritone, warm and plainspoken, unhurried Arizona-casual pace. THIS SCENE: filming a selfie intro on the pool deck, interrupted when the homeowner opens her door, flicking the phone into the pool, then kneeling to check the sealed stone as cover. 100% match to the face close-up in @image1 — same age, same narrow proportions, never younger, rounder or smoother.
@image2 = the location — Arizona backyard seen from inside a black-framed sliding glass door: French-pattern travertine pool deck, near half freshly sealed warm ivory, far half dull grey with hard-water crust; pebble-finish pool; a commercial rotary floor machine with a long chrome handle and black T-bar handlebar, orange cord on the deck, white bucket, pump sprayer; block wall, palo verde, stucco homes, mountains. Controls geography, materials, layout and light direction only.
@audio1 = voice reference only — the timbre, pitch, pace and accent of @image1's voice. None of its words, room sound or background noise.
The woman filming: only her right hand and wrist — a thin gold bangle — reaching in from the bottom-left to shove the door, from 2.6s to 3.1s only.

GEOMETRY MAP: camera inside the family room at chest height, right behind the closed glass slider. Black door frame up the LEFT edge and across the top. The closed glass panel fills the doorway; its slim black left stile, with the D-shaped pull handle at waist height, stands just right of the door frame. The panel opens by rolling to the RIGHT and out of frame. @image1 stands centre-left, three and a half metres out on the deck, facing the house and the camera, full body head to boots. The pool sits directly behind him, near edge one metre back, the water filling the frame behind him and to screen-right. The rotary floor machine stands just in front of him at screen-right, its chrome handle angled up toward his left hip; bucket and sprayer further back at screen-right by the pool. Depth: glass and door frame foreground, him mid-ground, pool just behind, wall and houses background, mountains on the horizon. Deep focus, every plane sharp.

FIRST FRAME: open on the supplied start frame exactly, already in motion — the glass door closed, no hand in frame, @image1 seen clearly through the glass mid-intro, phone raised in his right hand. No empty establishing hold.

LENS LOCK = 75° (26mm) smartphone main camera, deep focus. No zoom, no focal drift, no rack focus.

CAMERA: gentle handheld — the phone in the woman's left hand at chest height, small breathing drift; as the door rolls open she leans about 30cm forward into the doorway, then holds on him, tilting down slightly to keep him framed as he kneels. Never locked, never stabilized, never gimbal-glide, never floaty drone — real hand-held phone weight, breath, human over-correction, every frame mid-move but smooth and continuous in its own travel.

LIGHT: hard clear desert morning sun from high camera-right, crisp short shadows falling screen-left, blue skylight filling the shadow side of his face, the interior door frame in deep shade. A faint reflection of the room on the glass until it slides away. Faithful skin; sunlit travertine highlights roll off without clipping.
COLOUR: ~70% warm ivory and tan from the travertine, stucco and block wall; ~20% clear blue from the sky and pool water; ~10% black from his tee, the door frame and the floor machine.

ATMOSPHERE: clean dry air, full clarity to the mountains. The only thing in the air is the splash spray from the phone, falling back within a second.

ACTION TIMING:
0.0–2.6s: door closed, no hand in frame. Through the glass, @image1, phone raised, says "Hey, what's up, guys? Justin here with Stain Wranglers. Today we're restoring this travertine—" with bright on-camera energy, his left hand sweeping over the sealed deck at his feet, eyes between the deck and his phone screen.
2.6–3.4s: her hand reaches in from the bottom-left, grabs the pull and shoves; the glass panel and its handle roll right and out of frame. Her hand drops back out of frame, empty, by 3.1s. @image1 finishes "travertine" at 3.5s and stops dead.
3.5–3.9s: @image1 says nothing in this beat: one tiny flinch, eyes flick to the camera, a beat of stillness, mouth closes.
3.9–4.4s: @image1 says nothing in this beat: his thumb jabs the screen, his hand drops to his hip, and one short underhand toss sends the phone backward past his hip. He stays square to the camera, eyes on the lens.
4.4–4.8s: @image1 says nothing in this beat: the phone splashes into the pool just behind him. He doesn't turn or look back; poker face.
4.8–6.0s: @image1 says nothing in this beat: he drops to one knee right where he stands, left of the floor machine, palm flat on a stone, sliding it across the surface, nodding at it with total seriousness. Rings spread across the pool behind him.
6.2–7.8s: still kneeling, @image1 glances up at the camera with a tight, too-casual smile and says "Mornin'. Just checkin' the sealer."
7.8–10.0s: @image1 says nothing in this beat: he holds the camera's eye for a beat, then looks back down and rubs the stone with two fingers, nodding slowly. The pool settles, a last few bubbles rising.
Micro-motion: tee and jeans creasing as he kneels, a glint across his glasses as he looks up, palo verde leaves stirring in a light breeze.

PHYSICS: real gravity and bodyweight. The glass panel rolls on its track with real mass and thumps its stop out of frame. The 200-gram phone spins on a true ballistic arc, enters the water edge-first, throws a crown of droplets that spatter and darken the coping, sends rings outward, and sinks. His knee takes his weight on the stone, denim compressing; his palm drags with friction. The floor machine is heavy and never moves. Contact shadows under boots, knee and equipment. Nothing floats, nothing slides.

ACTING: natural blinking, active brows — lifted during the intro; on the door, one small flinch and a hard swallow, then a flat, too-calm face as he kneels, one quick lift on "Mornin'." Eyes between the deck and his phone screen for line 1, a flick to the lens when the door opens and held on the lens through the toss, then down at the stone, then up at the lens for line 2.

AUDIO: fully diegetic, on the phone's microphone.
0.0–2.6s: his voice through the closed glass — slightly dulled by the glass but every word clearly understandable.
Line 1 — @image1, 0.2–3.5s: "Hey, what's up, guys? Justin here with Stain Wranglers. Today we're restoring this travertine—" — upbeat practised on-camera energy, lifting on "guys?", stress on "Stain Wranglers," "travertine" pronounced fully and clearly, then nothing.
2.6–3.4s: the latch click, then the aluminium slider rumbling along its track and thumping its stop; after it, open outdoor air and his voice clear.
Silence 3.5–6.2s — no words. Carried by the pool pump hum and a mourning dove, a tiny tap of his thumb on glass, the phone's sharp plunk into the water at about 4.6s with a patter of spray on stone, then his knee settling and his palm scraping dry travertine.
Line 2 — @image1, 6.2–7.8s: "Mornin'. Just checkin' the sealer." — a notch too casual, slightly higher than his normal register, quick and breezy, stress on "sealer," a small nervous exhale after.
7.8–10.0s — no words: water lapping the pool tile, the pump hum, the dove.
These are the only words spoken, by @image1 only, in this order — no invented dialogue, no substituted words, no extra sentences, no voice from the woman filming. No music, no score, no singing, no humming, no laugh track, no ambient pad, no swell, no drone, no rising tone, no comedic sound effects, no added foley beyond what is physically in frame, no voices off-frame beyond the scripted lines.

LOCKS: in order — door closed, selfie intro, door rolls open, he stops, small flinch, thumb on screen, underhand toss, splash, kneel, cover-up line, held look, slow nod. One continuous take from one position. He faces the camera the whole time and never turns his back. After 3.4s the doorway is open and empty: no glass, no handle, no hand in frame. The phone ends in the pool and stays there. He stays identical to @image1 — face, short brown hair with no hat, beard and clear glasses in every frame, black tee with only the small monogram, light-wash jeans, brown work boots. The floor machine stays exactly as in the start frame for all 10 seconds: same spot, same chrome handle at the same angle toward his hip, same look and colours, no cords or coils appearing on it, nothing added to it, never touched, never moved. The backyard stays identical to @image2 and the start frame. Sun direction and colour constant. Skin reads true cinematic matte — zero shine on forehead, nose bridge and cheekbones, real fine even pore texture, peach fuzz at the jaw and hairline, light absorbed like true subsurface scattering, rendering true and natural, never plastic — no acne, no blemishes, no rough pores, fine flattering texture that keeps every face looking good. No CGI, no rendered look, no digital cleanliness, no AI smoothness, no frozen posing, no stabilized glide, no frame interpolation, no dropped frames.
```
