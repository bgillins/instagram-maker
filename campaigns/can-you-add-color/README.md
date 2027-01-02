# Back to life

Based on #181: https://www.instagram.com/reel/Dg0z3gAs47_/ (one locked shot, 10.2 s: a painter slaps a black-and-white house and it turns to colour on the beat)

**Idea.** The original: a customer's line stands over a black-and-white house, the painter walks up, thinks about it, slaps the house, and on the beat drop the whole picture is in colour. Ours: a black-and-white kitchen with a big stone island. He walks up, sizes it up with his hands on his hips and slaps the stone with a flat hand. Colour floods out from his palm, over the stone first and then over the whole kitchen, and the turquoise and gold in the slab come alive. Then he backs away to admire it. We see him from behind, like the painter.

The whole kitchen changes, not just the stone, so it is a film trick and not a before and after. Nothing in it says that we colour stone.

Finished reel: `out/can-you-add-color.mp4`, 12.5 s (10.17 s + end card), 1080x1920, 24 fps (the Muse take is 24 fps).

## Timeline

One shot, no cuts, camera locked off, like the original.

| Time (s) | Picture | Where it comes from | On-screen text | Sound |
|---|---|---|---|---|
| 0.0-1.3 | Black and white. He walks in from beside the camera, his back to us, up to the island | Muse round 2, normal speed, made black and white | “Can you bring my countertop back to life?” | Original reel sound: slow dramatic music |
| 1.3-4.2 | Hands on his hips, then he looks along the stone | same take | same | The music stops at 3.0, a soft riser |
| 4.2-5.25 | He lifts his arm and slaps the stone. The palm lands at 5.0 and stays there | same take | same | A short shout, then a click on the slap, silence |
| 5.25-5.67 | Colour floods out from his hand, over the stone and then the kitchen | `assets/clips/colour-wave.mp4`, made with `tools/colour-wave.sh` | Yes, yes we can | The beat drops at 5.3 |
| 5.67-9.6 | He lifts his hand and backs away, still facing the stone | same take, in colour | same | The beat |
| 9.6-10.17 | Hands on hips, he admires it | same take | none | The beat |
| 10.17-12.46 | End card (logo, what we do, phone, license), on the next beat | tools/reel.py | End card | The same beat goes on for most of a bar |

Captions: Outfit (`assets/fonts`, open licence, the font of the original; it is built into `spec.json`). First thin white with a soft shadow, then yellow with a black edge, both in the same place and switched on the frame where the colour starts, as in the original. They sit a little lower than in the original, on the front of the island, so that his hand stays free.

## The colour wave

`bash tools/colour-wave.sh` (plain ffmpeg, run from this folder) makes the black-and-white version and the colour version of the take and joins them with a soft round mask that grows from his palm in 10 frames. The hand rests on the stone from 5.00 to 5.67 s: that piece is 4 frames longer than in the take, so that the clip is as long as the original.

## Real clips and lifted parts

No real job footage and no picture from the original. Only its sound is lifted. The stone and the kitchen are generated, so this reel must never be shown as a real job or a real result.

## Generation

Muse Video 2 (`muse_video_2_0`), 9:16, 10 s, 720p. 30 credits in two rounds. References in both rounds: the element `robert-cap` (`1a89e934-7c31-4bbb-a549-84c15930b0af`) in the text and his character sheet (`596eced0-0268-47f9-86e2-8c956321f3e4`) as @Image1.

| Round, take | Job | Credits | Used |
|---|---|---|---|
| 1, take 1 | `f9142af9-9b3f-42cc-98e4-ab00b655ef08` | 10 | No: good action, but the stone is almost black against the window |
| 1, take 2 | `55324e53-2fbc-465e-ae44-2a86d763eea4` | 10 | No: dark stone again, and at the end he stands in front of it |
| 2, take 1 | `32bfd3e9-8b00-43ea-9167-ecded6e9652c` | 10 | **Yes.** Bright turquoise and gold stone, lit from the front, in full view from the first frame to the last. The palm lands on frame 120, exactly 5.0 s |

What changed in round 2: a light stone instead of a dark one, daylight from behind the camera as well, and he stays in the left third.

## Sound

The original reel's own sound: slow dramatic music, a riser, silence, a short shout and then a dance beat that drops at 5.3 s (title not confirmed). No live sound, as in the original. Under the end card the beat goes on: the sound jumps back exactly one bar (2.58 s).

**To clear before posting:** the music comes from the original reel. Use it through the original audio on Instagram if it is offered there for a business account, or swap it for a licensed track with a drop at 5.3 s.

## Rebuild

1. Download the take of round 2 from Higgsfield (job id above) as `assets/clips/r2-take1.mp4`.
2. Put the sound of the original reel in `assets/audio/original-reel-sound.wav` (48 kHz stereo).
3. In this folder: `bash tools/colour-wave.sh`
4. In the repo: `python3 tools/reel.py campaigns/can-you-add-color`

To change a caption, edit `texts` in `spec.json`. The long block of letters in the second caption is the font.

## Prompt, round 2 (the take that is used)

```
A single continuous shot of 10 seconds with no cuts, one unbroken take, an ordinary phone video from a tripod in a bright family kitchen: a stone repair man, seen only from behind, walks up to a big island of luminous turquoise and gold natural stone, sizes it up with his hands on his hips, gives it one flat, confident slap with his open palm, and backs away with an easy swagger to admire it.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

THE STONE IS THE STAR, and it is a bright stone, not a dark one. The island is one solid block of natural quartzite: its top and its whole front facing us, down to the floor, are cut from the same slab. Turquoise, sea-green and teal, as light and clear as shallow sea water in the sun, crossed by wide diagonal rivers of warm gold, honey and cream with a few thin rust-coloured lines. Every cloud and every vein can be read from across the room. Its polish is like still water. The same stone covers the wall behind it, from the back counter up to one oak shelf. It is real quarried stone: irregular, layered, no repeated pattern, never like glass, resin, paint or wallpaper. It never moves, glows or changes. The top of the island is completely bare: nothing stands on it, and there are no chairs or stools.

WE NEVER SEE HIS FACE. From the first frame to the last he has his back to us: the back of his cap, his shoulders, his back, the backs of his boots. He never turns round, not even while he walks backwards. His body keeps the same size, build and proportions in every frame.

THE LOOK: an ordinary present-day video from a good phone on a tripod, in a real home in the middle of the day. Nothing is staged, graded or lit for a camera. Honest, bright exposure, deep focus from the floor in front of us to the back wall, rich true household colours. The comedy is played completely straight.

LIGHT: only what is really in the room, and plenty of it. Midday daylight comes from two sides: through one tall window on the left, beyond him, and through wide glass doors behind the camera. The light from behind the camera falls broad, soft and even on the whole front of the island, so the stone facing us is brightly lit from edge to edge and never in shade. The window on the left slides one long soft reflection over the polished top and catches the edge of his cap, his left shoulder and his forearms. The light stays exactly the same the whole time: nothing dims, flashes or changes colour.

COLOUR: the stone is by far the strongest colour in the picture, bright turquoise and gold. Everything around it is quiet: white walls, pale oak, one leafy green plant in a terracotta pot, a tall rectangle of blue sky in the window.

LENS AND CAMERA: a phone upright on a tripod at a standing man's chest height, about seven metres from the island, looking straight at it, natural proportions, no stretching at the edges. The camera is locked and dead still from the first frame to the last: it never moves, pans, tilts, zooms, drifts or shakes. The island runs across the whole width of the picture, from the left edge to the right edge, in the middle of its height. Above it we see the back wall, below it the bare wooden floor fills the bottom quarter. When he stands at the island he is less than half the height of the picture from cap to boots, and he stands in the left third of the picture, so that the stone to the right of him, two thirds of the whole island, is in full view the whole time, also at the end.

THE SLAP: his right arm, the arm on the right side of the picture, swings up high and wide to the side and comes down in one clean arc. The open palm lands flat on the top of the stone near its front edge, an arm's length to the right of his body, close to the middle of the picture, so that the hand, the wrist and the whole forearm are in full view against the stone and never hidden behind his back. One slap only, firm and friendly, like patting a good horse. The hand stays on the stone for a moment. The stone is solid: nothing shakes, nothing moves, nothing breaks.

ACTING, with the body only: he has been asked whether he can do something, and he already knows the answer. He takes his time over it like a craftsman. It shows in the weight shifting onto one hip, the slow tilt of his head, the one roll of the shoulder before the slap, and the loose, quietly proud walk afterwards. Small and dry. No dancing, no pointing, no arms in the air.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>, seen from behind as in the right-hand panel of @Image1. Take his build, his short hair under the cap and his clothes, never the grey studio, the poses or the three-panel layout. He is in his fifties, solidly built. He wears a plain black baseball cap with the peak to the front and nothing written on the back, a plain sand-tan crew-neck T-shirt with nothing printed on it, dark charcoal canvas work pants with a little stone dust, and black leather work boots. He is the only person.

THE PLACE: a bright, lived-in family kitchen with white walls, a pale oak floor, pale oak lower cabinets along the back wall, one oak shelf with a few plain white bowls, a simple white range hood, one tall window on the left with blue sky behind it, and a big leafy plant in a terracotta pot on the floor beside the window. No signs, no screens, no clock, no lettering anywhere.

THE TAKE, in one piece:
0-1 s. He is already in the picture at the first frame: he comes from beside the camera at the left edge, his back to us, large in the frame, and walks away from us to the island with quick, easy steps.
1-2 s. He reaches the island, stops right in front of it on the left side and puts both hands on his hips.
2-4 s. His arms drop. He looks along the stone to the left, then along it to the right, and tilts his head, thinking it over.
4-5 s. He rolls his right shoulder, lifts his right arm high out to the side, and at five seconds his open palm lands flat on the stone with one loud, clean slap.
5-6 s. The hand stays where it landed. Then he lifts it off and nods once.
6-9 s. He takes three slow steps backwards, away from the island, on the left side of the picture, loose in the shoulders and pleased with himself, still facing the stone.
9-10 s. He stops two metres from the stone, still seen from cap to boots with floor below his boots, puts both hands on his hips and stands there admiring it, his back still to us.

RULES. Only live sound, as the phone records it, without music: his boots on the wooden floor, one flat slap of a palm on solid stone, the low hum of a fridge. Nobody speaks, no narration. One man, nobody else, no reflection of anybody else. Hands have five fingers. Nothing breaks, nothing falls, nothing is picked up. Nothing in the picture carries readable words. One unbroken take with no cuts, and the camera never moves.
```

## Prompt, round 1 (takes 1 and 2, not used)

```
A single continuous shot of 10 seconds with no cuts, one unbroken take, an ordinary phone video from a tripod in a bright family kitchen: a stone repair man, seen only from behind, walks up to a big island of blue-green natural stone, sizes it up with his hands on his hips, gives it one flat, confident slap with his open palm, and backs away with an easy swagger to admire it.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

WE NEVER SEE HIS FACE. From the first frame to the last he has his back to us: the back of his cap, his shoulders, his back, the backs of his boots. He never turns round, not even while he walks backwards. His body keeps the same size, build and proportions in every frame.

THE LOOK: an ordinary present-day video from a good phone on a tripod, in a real home in the middle of the day. Nothing is staged, graded or lit for a camera. Honest exposure, deep focus from the floor in front of us to the back wall, rich true household colours, a little noise in the shadows. The comedy is played completely straight.

LIGHT: only what is really in the room. Strong midday daylight comes through one tall window on the left, beyond him. It slides over the polished top of the island in one long soft reflection, catches the edge of his cap, his left shoulder and his forearms, and leaves his back in soft, clear shade. Small warm ceiling lights shine as little round reflections in the stone. The light stays exactly the same the whole time: nothing dims, flashes or changes colour.

COLOUR: the stone is the strongest colour in the picture, deep blue-green with gold. Around it white walls, pale oak, a leafy green plant in a terracotta pot, a tall rectangle of blue sky in the window. Clear and rich.

LENS AND CAMERA: a phone upright on a tripod at a standing man's chest height, about five metres from the island, looking straight at it, natural proportions, no stretching at the edges. The camera is locked and dead still from the first frame to the last: it never moves, pans, tilts, zooms, drifts or shakes. The island runs across the whole width of the picture, from the left edge to the right edge, in the middle of its height. Above it we see the back wall, below it the bare wooden floor fills the bottom quarter. When he stands at the island he is about half the height of the picture from cap to boots, a little left of the centre, so the stone to the right of him is in full view.

THE STONE IS THE STAR. The island is one solid block of natural quartzite: its top and its whole front facing us, down to the floor, are cut from the same slab. Deep blue-green like a mountain lake, with wide sweeping veins of gold, rust and cream running diagonally through it, clouds of lighter green, tiny crystals, a polish like still water. The same stone covers the wall behind it, from the back counter up to one oak shelf. It is real quarried stone: irregular, layered, no repeated pattern, never like glass, resin or paint. It never moves, glows or changes. The top of the island is completely bare: nothing stands on it.

THE SLAP: his right arm, the arm on the right side of the picture, swings up high and wide to the side and comes down in one clean arc. The open palm lands flat on the top of the stone near its front edge, an arm's length to the right of his body, so that the hand, the wrist and the whole forearm are in full view against the stone and never hidden behind his back. One slap only, firm and friendly, like patting a good horse. The hand stays on the stone for a moment. The stone is solid: nothing shakes, nothing moves, nothing breaks.

ACTING, with the body only: he has been asked whether he can do something, and he already knows the answer. He takes his time over it like a craftsman. It shows in the weight shifting onto one hip, the slow tilt of his head, the one roll of the shoulder before the slap, and the loose, quietly proud walk afterwards. Small and dry. No dancing, no pointing, no arms in the air.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>, seen from behind as in the right-hand panel of @Image1. Take his build, his short hair under the cap and his clothes, never the grey studio, the poses or the three-panel layout. He is in his fifties, solidly built. He wears a plain black baseball cap with the peak to the front and nothing written on the back, a plain sand-tan crew-neck T-shirt with nothing printed on it, dark charcoal canvas work pants with a little stone dust, and black leather work boots. He is the only person.

THE PLACE: a bright, lived-in family kitchen with white walls, a pale oak floor, pale oak lower cabinets along the back wall, one oak shelf with a few plain white bowls, a simple white range hood, one tall window on the left with blue sky behind it, and a big leafy plant in a terracotta pot on the floor beside the window. No signs, no screens, no clock, no lettering anywhere.

THE TAKE, in one piece:
0-1 s. He is already in the picture at the first frame: he comes from beside the camera at the left edge, his back to us, large in the frame, and walks away from us to the island with quick, easy steps.
1-2 s. He reaches the island, stops right in front of it and puts both hands on his hips.
2-4 s. His arms drop. He looks along the stone to the left, then along it to the right, and tilts his head, thinking it over.
4-5 s. He rolls his right shoulder, lifts his right arm high out to the side, and at five seconds his open palm lands flat on the stone with one loud, clean slap.
5-6 s. The hand stays where it landed. Then he lifts it off and nods once.
6-9 s. He walks slowly backwards, away from the island and toward us, loose in the shoulders and pleased with himself, still facing the stone.
9-10 s. He stops between the stone and us, puts both hands on his hips and stands there admiring it, his back still to us.

RULES. Only live sound, as the phone records it, without music: his boots on the wooden floor, one flat slap of a palm on solid stone, the low hum of a fridge. Nobody speaks, no narration. One man, nobody else, no reflection of anybody else. Hands have five fingers. Nothing breaks, nothing falls, nothing is picked up. Nothing in the picture carries readable words. One unbroken take with no cuts, and the camera never moves.
```
