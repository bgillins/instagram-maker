# One-hour call (Expert Stone Repair)

Based on [#101](https://www.instagram.com/reel/DaVFNeDMDZL/) on the inspiration board. 15.3 s, 9:16.

Robert calls a client about one water ring on the marble. The client starts telling him about everything else. He never says a word. He paces past his truck, nudges and pokes at things in the slab yard, leans on the workbench and finally walks out of the picture, still listening. The voice on the phone is the original reel's own voice track, unchanged.

## Timeline

| Time | Picture | Where it comes from | Text | Sound |
|---|---|---|---|---|
| 0-2.77 s | Paces past his parked truck, head down | Generated: Muse, shot 1 take 4, 0-3.46 s at 1.25x | When you call a client about one / water ring on the marble and you / accidentally become their / therapist | The original voice track, unchanged, from its first frame to its last |
| 2.77-8.57 s | Slab yard: nudges the rack with his boot, squats, runs a finger along the marble, looks up into the distance | Generated: Muse, shot 2 take 2, 0.37-6.17 s | same caption | |
| 8.57-13.03 s | Workshop: leans on the bench with one foot up, gets up at "Candy Crush", walks out | Generated: Muse, shot 3 take 1, 0.25-5.83 s at 1.25x | same caption | |
| 13.03-15.33 s | End card | `tools/reel.py` | Natural stone repair & restoration, phone, license | Silence |

Same length as the original (391 frames at 30 fps) and the same two hard cuts, on frames 83 and 257.

## Edit notes

- Caption: Aleo SemiBold, 60 px, white with a thin black edge, lines 69.6 px apart, measured from the original. It sits 50 px higher than in the original so that it never touches his cap. The font is inside the html in `spec.json`; the full font and its license are in `assets/fonts/`. To change the words, change `text` and the end of `html`.
- Speed: Muse gives 24 frames a second. Shots 1 and 3 run at 1.25x, so every source frame is exactly one frame of the 30 fps reel: no stutter in the pan, and his steps match the pace of the original.
- Shot 1 is enlarged 1.1x.
- All clip sound is muted.
- Shots 2 and 3 came back with his cap too close to the top edge, where the caption goes. `headroom.py` makes the picture a little smaller and fills the gap above and on the right by stretching the empty background there. Only background is stretched: where his elbow swings into that strip (at 4.6 s and at 11.2-11.9 s) it is cut out and laid back in its true shape.

## Takes

Model `muse_video_2_0`, 9:16, two takes each, 44 credits in total. Attached every time: the element tag `robert-cap` inside the prompt, and the robert-cap character sheet `596eced0-0268-47f9-86e2-8c956321f3e4` as the only image (role `image_references`, @Image1 in the prompt).

| Shot | Take | Job | Used |
|---|---|---|---|
| 1, 4 s (8 credits) | 1 | `0d5df27e-2bc1-4cb5-9bba-f7f6b618eace` | No. Wrong truck: rounded body, oval headlights |
| | 2 | `1a2db422-d5d0-4e90-b8ee-8cf77211e743` | No. Same wrong truck |
| 1 again, 4 s (8 credits) | 3 | `79788c84-5a9d-45e9-aaf7-6909b3c45485` | No. Still the wrong truck |
| | 4 | `3812bb2a-c917-4d11-9805-a179ad738107` | **Yes, 0-3.46 s.** Square grey electric pickup with a flat front, wide view, clear sky for the caption |
| 2, 8 s (16 credits) | 1 | `9501481a-0030-40d0-9f5c-176ccc2df82a` | No. His cap is almost cut off by the top edge |
| | 2 | `1062d842-8493-4325-8853-a3aa9b45f833` | **Yes, 0.37-6.17 s.** After 6.3 s his eyes go to the lens, so it ends before that |
| 3, 6 s (12 credits) | 1 | `7c319d3c-186a-4b10-8295-41d99cb5bd4c` | **Yes, 0.25-5.83 s.** Clear face, warm light |
| | 2 | `94adc506-9dd2-4948-9c8c-2fd78e9ea082` | No. Face in shadow, cap turns brown as he leaves |

## Muse prompt, shot 1, first round (takes 1 and 2, not used)

```
A single continuous shot of 4 seconds with no cuts, one unbroken take, a real phone video filmed by a co-worker: in the sunny yard outside a small stone workshop, a stone repair man who only meant to make a quick call to a customer is still on the phone, walking slowly up and down beside his parked truck with his head down, listening.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

HE ONLY LISTENS. Somebody at the other end of the line is talking and he lets them talk. His mouth is closed from the first frame to the last and his lips never move.

HIS FACE is one solid, real, unchanging face from the first frame to the last: the same jaw, the same nose, the same closed mouth, the same square glasses sitting level on the same nose. It never stretches, swells, melts or changes shape. His whole body, from the top of his cap to the soles of his boots, stays inside the picture in every frame, always about four metres from us. He moves only sideways, never toward the lens, at a slow ordinary walking speed.

THE LOOK: an ordinary present-day video shot on a good phone in bright daylight. Nothing is staged, graded or lit for a camera. Honest exposure, true everyday colours, everything in focus from his boots to the wall behind him, real skin, real dust, a little phone sharpness. Not a film look: no grain, no teal, no blurred-out background. The comedy is played completely straight, like something that really happened.

LIGHT: only the desert sun, high and hard, early afternoon, coming from beyond him. It draws a thin bright edge on his cap, his shoulder, his forearm and the front of his thigh, and lays a short dark shadow on the concrete at his boots. The side of him nearest us is in soft open shade, and the pale concrete throws so much light back up that his face, his glasses and his closed mouth are easy to read under the peak of the cap. The light stays steady.

COLOUR: hard blue sky, sand-coloured stucco, pale concrete, satin grey paint, sand-tan cotton, charcoal canvas. Clean, ordinary, a bit dusty.

LENS AND CAMERA: a phone held upright at hip height by a co-worker who stands still with steady hands, using its normal 50mm-equivalent lens with natural proportions, never the wide lens, no stretching at the edges. It follows him with one slow, level pan to the right, half a beat late, so the truck and the wall slide gently to the left behind him. No zoom, no shake.

FRAMING: full body in a tall picture. The top third of the frame is only plain blue sky and the upper edge of the wall. The top of his cap comes just under that. His boots stand a little above the bottom edge.

EYES: on the ground two steps ahead of his boots, the whole time. He never looks at us.

ACTING: a kind, patient man who is trapped in a phone call and would never say so. What causes it: the customer has started telling him something very personal. How he hides it: he walks slowly and studies his boots. The moment control slips: one small nod, as if the person on the line could see it. Gentle and attentive. Never bored, never annoyed, no eye-rolling, no grin, no mugging.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>. His face is exactly the face in the large left-hand portrait of @Image1: copy it precisely. Take his face, hair, build and clothes from it, never the grey studio, the poses or the three-panel layout. He is in his fifties, with short hair at the sides. His outfit: a plain black cotton baseball cap with a curved peak, worn level; square black glasses with clear lenses; a plain sand-tan crew-neck T-shirt with short sleeves, untucked; charcoal work pants with a trace of pale stone dust on the thighs; black work boots. No lettering and no logo on anything he wears. He is the only person in the picture.

THE PHONE: one plain black phone without a case. He holds it in his RIGHT hand, flat against his RIGHT ear, from the first frame to the last. It never leaves his ear and never changes hands. His left hand is in his left pocket.

THE PLACE: the yard of a small stone workshop on the edge of a desert city. Pale, dusty concrete ground. Behind him, seen from the side, his parked truck: a modern full-size American electric pickup with a crew cab, satin medium-grey paint, smooth slab sides, a thin film of dust, empty, switched off and completely still. Behind the truck a plain sand-coloured stucco wall with a wide closed roll-up door. At the far right two pale stone slabs stand upright on a steel rack. No badges, no signs, no stickers, no number plate, no lettering anywhere.

THE TAKE, in one piece:
0-4 s. He is already walking when the video starts, from left to right, with small slow steps, so his right side, his right forearm and the phone at his right ear are toward us. At two seconds one small nod to the ground. He takes another three slow steps and is still walking when the take ends.

RULES. Only live sound, as a phone in the yard records it, without music: his boots on the concrete, a dove, faint traffic far away. Nobody speaks and no voice is heard. One man, no one else. One phone. Hands have five fingers. His cap and glasses stay on. The truck, the wall and the slabs are solid and do not move. Nothing anywhere carries readable words, numbers or logos. It is the present day. Nobody looks into the lens. One unbroken take with no cuts.
```

## Muse prompt, shot 1, second round (takes 3 and 4)

Changed: the truck is written out exactly, and he is smaller in a wider view.

```
A single continuous shot of 4 seconds with no cuts, one unbroken take, a real phone video filmed by a co-worker from the far side of a yard: outside a small stone workshop in the sun, a stone repair man who only meant to make a quick call to a customer is still on the phone, small in a wide view, walking slowly past his parked grey pickup with his head down, listening.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

A WIDE VIEW, the most important rule. He is small in the picture. From the top of his cap to the soles of his boots he takes up only half of the height of the picture. The whole upper third of the picture is empty, plain blue sky in every frame, and his cap never reaches into it. Below his boots there is a broad strip of bare concrete. His whole body stays inside the picture from the first frame to the last, always about eight metres from us. He moves only sideways, never toward the lens, at a slow ordinary walking speed.

HE ONLY LISTENS. Somebody at the other end of the line is talking and he lets them talk. His mouth is closed from the first frame to the last and his lips never move.

HIS FACE is one solid, real, unchanging face from the first frame to the last: the same jaw, the same nose, the same closed mouth, the same square glasses sitting level on the same nose. It never stretches, swells, melts or changes shape.

THE TRUCK behind him is a grey Ford F-150 Lightning, the full-size electric pickup: square, boxy body, flat upright front with one thin light bar across its whole width, no lettering, no stickers. It is parked side-on to us, parallel to the wall, its front end pointing to the right: tall flat crew-cab doors, straight hard lines, squared wheel arches, and a long flat bonnet that ends in an upright front like the edge of a box. Medium grey paint under a thin film of dust, empty, switched off and completely still. It is the same truck with the same square shape from the first frame to the last.

THE LOOK: an ordinary present-day video shot on a good phone in bright daylight. Nothing is staged, graded or lit for a camera. Honest exposure, true everyday colours, everything in focus from his boots to the wall behind him, real skin, real dust, a little phone sharpness. Not a film look: no grain, no teal, no blurred-out background. The comedy is played completely straight, like something that really happened.

LIGHT: only the desert sun, high and hard, early afternoon, coming from beyond him. It draws a thin bright edge on his cap, his shoulder, his forearm and the front of his thigh, and lays a short dark shadow on the concrete at his boots. The side of him nearest us is in soft open shade, and the pale concrete throws so much light back up that his face, his glasses and his closed mouth are easy to read under the peak of the cap. The light stays steady.

COLOUR: hard blue sky, sand-coloured stucco, pale concrete, plain grey paint, sand-tan cotton, charcoal canvas. Clean, ordinary, a bit dusty.

LENS AND CAMERA: a phone held upright at chest height by a co-worker who stands still across the yard with steady hands, using its normal lens with natural proportions, never the ultra-wide lens, no stretching at the edges. It follows him with one slow, level pan to the right, half a beat late, so the truck and the wall slide gently to the left behind him. No zoom, no step closer, no shake.

EYES: on the ground two steps ahead of his boots, the whole time. He never looks at us.

ACTING: a kind, patient man who is trapped in a phone call and would never say so. What causes it: the customer has started telling him something very personal. How he hides it: he walks slowly and studies his boots. The moment control slips: one small nod, as if the person on the line could see it. Gentle and attentive. Never bored, never annoyed, no eye-rolling, no grin, no mugging.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>. His face is exactly the face in the large left-hand portrait of @Image1: copy it precisely. Take his face, hair, build and clothes from it, never the grey studio, the poses or the three-panel layout. He is in his fifties, with short hair at the sides. His outfit: a plain black cotton baseball cap with a curved peak, worn level; square black glasses with clear lenses; a plain sand-tan crew-neck T-shirt with short sleeves, untucked; charcoal work pants with a trace of pale stone dust on the thighs; black work boots. No lettering and no logo on anything he wears. He is the only person in the picture.

THE PHONE: one plain black phone without a case. He holds it in his RIGHT hand, flat against his RIGHT ear, from the first frame to the last. It never leaves his ear and never changes hands. His left hand is in his left pocket.

THE PLACE: the yard of a small stone workshop on the edge of a desert city. Pale, dusty concrete ground. Behind him the truck, and behind the truck a low plain sand-coloured stucco wall with a wide closed roll-up door, and above the wall nothing but sky. At the far right two pale stone slabs stand upright on a steel rack. No badges, no signs, no stickers, no number plate, no lettering anywhere.

THE TAKE, in one piece:
0-4 s. He is already walking when the video starts, from left to right, with small slow steps, so his right side, his right forearm and the phone at his right ear are toward us. At two seconds one small nod to the ground. He takes another three slow steps and is still walking when the take ends.

RULES. Only live sound, as a phone in the yard records it, without music: his boots on the concrete, a dove, faint traffic far away. Nobody speaks and no voice is heard. One man, no one else. One phone. Hands have five fingers. His cap and glasses stay on. The truck, the wall and the slabs are solid and do not move. Nothing anywhere carries readable words, numbers or logos. It is the present day. Nobody looks into the lens. One unbroken take with no cuts.
```

## Muse prompt, shot 2 (takes 1 and 2)

```
A single continuous shot of 8 seconds with no cuts, one unbroken take, a real phone video filmed by a co-worker: in the sunny slab yard behind a small stone workshop, a stone repair man has been stuck on the same phone call for ages while a customer pours her heart out; he nudges the ground with his boot, squats down, draws one finger along the edge of a stone slab and looks up into the distance, still listening.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

HE ONLY LISTENS. Somebody at the other end of the line is talking and he lets them talk. His mouth is closed from the first frame to the last and his lips never move.

HIS FACE is one solid, real, unchanging face from the first frame to the last: the same jaw, the same nose, the same closed mouth, the same square glasses sitting level on the same nose. It never stretches, swells, melts or changes shape. His whole body, from the top of his cap to the soles of his boots, stays inside the picture in every frame, always about four metres from us. He goes down on the spot where he stands, never toward the lens, at a slow ordinary speed.

THE LOOK: an ordinary present-day video shot on a good phone in bright daylight. Nothing is staged, graded or lit for a camera. Honest exposure, true everyday colours, everything in focus from his boots to the wall behind him, real skin, real dust, a little phone sharpness. Not a film look: no grain, no teal, no blurred-out background. The comedy is played completely straight, like something that really happened.

LIGHT: only the desert sun, mid-afternoon, hard and a little lower, coming from the left beyond the slabs. It catches the peak of his cap, the bridge of his nose, the rim of his glasses, his forearm and his knee, and lays his dark shadow on the concrete to the right. The side of him nearest us is in soft open shade, and the pale concrete throws so much light back up that his face, his glasses and his closed mouth are easy to read under the peak of the cap. The light stays steady.

COLOUR: hard blue sky, white marble, beige travertine, black granite, pale concrete, sand-tan cotton, charcoal canvas. Clean, ordinary, a bit dusty.

LENS AND CAMERA: a phone held upright at hip height by a co-worker who stands still with steady hands, using its normal 50mm-equivalent lens with natural proportions, never the wide lens, no stretching at the edges. The frame stands still for the whole take, with only a breath of hand movement. It does not tilt down when he squats. No zoom, no pan.

FRAMING: full body in a tall picture. The top third of the frame is only plain blue sky. While he stands, the top of his cap comes just under that, and his boots stand a little above the bottom edge. He is in the middle of the picture, the slabs are on the left.

EYES: first on the ground at his boots, then on his own fingertip, and from the fifth second on one point in the far distance, well to the left of the lens and higher than it. They stay there until the end. He never looks at us.

ACTING: a kind, patient man who is trapped in a phone call and would never say so. What causes it: the customer is telling him something very personal and there is no polite moment to talk about the stone. How he hides it: he finds small things to do with his boot and his finger. The moment control slips: he forgets the finger and looks far away, taking in what he has just heard, and gives one small nod. Gentle and attentive. Never bored, never annoyed, no eye-rolling, no grin, no mugging.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>. His face is exactly the face in the large left-hand portrait of @Image1: copy it precisely. Take his face, hair, build and clothes from it, never the grey studio, the poses or the three-panel layout. He is in his fifties, with short hair at the sides. His outfit: a plain black cotton baseball cap with a curved peak, worn level; square black glasses with clear lenses; a plain sand-tan crew-neck T-shirt with short sleeves, untucked; charcoal work pants with a trace of pale stone dust on the thighs; black work boots. No lettering and no logo on anything he wears. He is the only person in the picture.

THE PHONE: one plain black phone without a case. He holds it in his RIGHT hand, flat against his RIGHT ear, from the first frame to the last, also while he squats. It never leaves his ear and never changes hands. Only his left hand is free.

THE PLACE: an outdoor slab yard with pale, dusty concrete ground. On the left side of the picture a row of big polished stone slabs stands almost upright on low steel racks and runs away from us: white marble with soft grey veins nearest to us, then beige travertine, then black granite. The slabs are about as tall as his shoulders. They are heavy, held by the racks, and never move. At the end of the yard a plain sand-coloured stucco wall, above it blue sky. No signs, no stickers, no labels on the stone, no lettering anywhere.

THE TAKE, in one piece:
0-2 s. He stands beside the white marble slab, turned three quarters to the left, so we see most of his face, the phone at his right ear on the left side of his head, his left hand in his pocket, his head bowed. He nudges a small crumb of stone on the ground with the toe of his boot. Once, and once more.
2-3 s. His left hand comes out of the pocket, he bends his knees and squats down in one slow movement, all the way, the phone staying at his ear.
3-5 s. Squatting beside the slab, he draws the tip of his left index finger slowly along the bottom edge of the white marble, the way you stroke the edge of a table while somebody talks.
5-8 s. The finger stops and his forearm comes to rest on his knee. He lifts his head and looks far away to the left of us. One slow blink, one small nod. He is still squatting and still listening when the take ends.

RULES. Only live sound, as a phone in the yard records it, without music: his boot on the concrete, the cloth of his pants, a dove, faint traffic far away. Nobody speaks and no voice is heard. One man, no one else, no reflection of anyone else in the stone. One phone. Hands have five fingers. His cap and glasses stay on. The slabs, the racks and the wall are solid and do not move. Nothing anywhere carries readable words, numbers or logos. It is the present day. Nobody looks into the lens. One unbroken take with no cuts.
```

## Muse prompt, shot 3 (takes 1 and 2)

```
A single continuous shot of 6 seconds with no cuts, one unbroken take, a real phone video filmed by a co-worker: in the shade just inside the open door of a small stone workshop, a stone repair man leans back against his workbench with one foot up, still on the same endless phone call with a customer who is pouring her heart out; then he pushes himself off the bench and walks slowly out of the picture, still listening.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

HE ONLY LISTENS. Somebody at the other end of the line is talking and he lets them talk. His mouth is closed from the first frame to the last and his lips never move.

HIS FACE is one solid, real, unchanging face from the first frame to the last: the same jaw, the same nose, the same closed mouth, the same square glasses sitting level on the same nose. It never stretches, swells, melts or changes shape. His whole body, from the top of his cap to the soles of his boots, stays inside the picture until he leaves it at the left edge, always about three and a half metres from us. When he walks, he walks sideways along the bench, never toward the lens, at a slow ordinary walking speed.

THE LOOK: an ordinary present-day video shot on a good phone in daylight. Nothing is staged, graded or lit for a camera. Honest exposure, true everyday colours, everything in focus from his boots to the wall behind him, real skin, real dust, a little phone sharpness, slight noise in the shadows. Not a film look: no grain, no teal, no blurred-out background. The comedy is played completely straight, like something that really happened.

LIGHT: only the daylight that comes in through the wide open door. He stands in open shade. Outside, beyond the left edge of the picture, late-afternoon sun lies warm on the concrete, and its soft light comes across from the left and catches the peak of his cap, the bridge of his nose, the rim of his glasses and the forearm that holds the phone. The other side of his face stays a little darker and still easy to read. One narrow strip of low warm sun lies on the floor in front of the bench. The light stays steady.

COLOUR: pale wall, worn honey-coloured wood, grey concrete, white marble, black granite, sand-tan cotton, charcoal canvas. Ordinary and dusty.

LENS AND CAMERA: a phone held upright at the height of a standing man's chest by a co-worker who stands still with steady hands, using its normal 50mm-equivalent lens with natural proportions, never the wide lens, no stretching at the edges. The frame stands still for the whole take, with only a breath of hand movement. It does not follow him when he walks out. No zoom, no pan, no tilt.

FRAMING: full body in a tall picture. The top third of the frame is only the plain pale wall above the bench. The top of his cap comes just under that and stays at that height in the picture all the time, also while he walks. His boots stand a little above the bottom edge. He is in the middle of the picture.

EYES: on the floor two metres in front of him, the whole time, also while he walks. He never looks at us.

ACTING: a kind, patient man at the end of a very long phone call, who would never say so. What causes it: the customer has just told him something very personal and very small at the same time. How he hides it: he stays still and keeps listening. The moment control slips: one slow nod, and then he has to walk a little. Gentle and attentive. Never bored, never annoyed, no eye-rolling, no grin, no mugging.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>. His face is exactly the face in the large left-hand portrait of @Image1: copy it precisely. Take his face, hair, build and clothes from it, never the grey studio, the poses or the three-panel layout. He is in his fifties, with short hair at the sides. His outfit: a plain black cotton baseball cap with a curved peak, worn level; square black glasses with clear lenses; a plain sand-tan crew-neck T-shirt with short sleeves, untucked; charcoal work pants with a trace of pale stone dust on the thighs; black work boots. No lettering and no logo on anything he wears. He is the only person in the picture.

THE PHONE: one plain black phone without a case. He holds it in his RIGHT hand, flat against his RIGHT ear, from the first frame to the last. It never leaves his ear and never changes hands. Only his left hand is free.

THE PLACE: just inside the wide open roll-up door of a small stone workshop. A concrete floor with dried white dust. A long, heavy wooden workbench with a low front rail stands against a plain pale wall. On the bench an unbranded grey hand polisher with a round pad, a small stack of white felt pads, a folded towel and one small square sample of white marble. At the right end of the bench two stone slabs stand upright on a steel rack, one white marble, one black granite. No signs, no stickers, no posters, no lettering anywhere.

THE TAKE, in one piece:
0-3 s. He leans back with his hips against the front edge of the bench, facing us, his left knee bent and the sole of his left boot resting on the low rail behind him, his left hand lying on his left knee, his right hand holding the phone to his right ear. His head is bowed. He listens. At two seconds one slow nod.
3-4 s. He puts the boot down on the floor and pushes his hips off the bench.
4-6 s. He walks slowly to the left along the bench, head down, his left hand sliding into his pocket, the phone still at his ear, and out of the picture at the left edge. For the last moment the bench stands there alone.

RULES. Only live sound, as a phone in the workshop records it, without music: his boots on the concrete, the wood creaking once, a dove outside, faint traffic far away. Nobody speaks and no voice is heard. One man, no one else. One phone. Hands have five fingers. His cap and glasses stay on. The bench, the tools, the slabs and the wall are solid and do not move. Nothing anywhere carries readable words, numbers or logos. It is the present day. Nobody looks into the lens. One unbroken take with no cuts.
```

## Real clips used

None.

## Sound

- The voice is lifted from the original reel: a woman confessing, in a low serious voice, what she once spent on a phone game. No music. It is not our voice and nobody was cloned.
- **Clear this before posting.** The easiest way is to open the original reel in Instagram, use its sound from there, and post this video with that sound.
- The voice mentions a depressive episode. It is a light joke, but decide if you are happy with it under the company name.

## Rebuild

`assets/clips/`, `assets/audio/` and `out/` stay out of this public repo. The build needs the original's voice and the three used takes in `assets/clips/`, named `shot1-pacing-take4.mp4`, `shot2-squat-take2.mp4` and `shot3-bench-take1.mp4`. `headroom.py` makes the two headroom clips from the last two (it needs numpy and opencv-python).

```
ffmpeg -i <original reel> -vn -ac 2 -ar 48000 campaigns/one-hour-call/assets/audio/ref-101-voice.wav
python3 campaigns/one-hour-call/headroom.py
python3 tools/reel.py campaigns/one-hour-call
```
