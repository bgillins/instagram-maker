# Caught Filming (Expert Stone Repair)

13.7 s reel, 9:16. Format copied from Inspiration Board #006. The homeowner comes round the wall corner and catches Robert filming himself.

**Status: face fixed with take 4. The voice is still the AI-invented one; Robert's own voice is next.** Kitchen A (black granite) was approved.

- 0-11.2 s: one unbroken take with its own sound. "Hey, this is Expert Stone Repair." / "Hey." / "I'm not doing anything here."
- Caption at chest height until 6.4 s, as he starts to lower the phone: When the customer walks / in on you shooting / content
- 11.2-13.7 s: end card. The room sound fades out under it.
- No music. The reference has none, only live sound.
- Build: `python3 campaigns/caught-filming/build.py`

`assets/clips/` and `assets/stills/` stay out of this public repo. The build needs `assets/clips/take-4.mp4`:

| File | Source |
|---|---|
| `clips/take-4.mp4` | Higgsfield job `bfc43983-8abc-4c4b-b2bb-3cfe72b4ce8e` |
| `stills/kitchen-a-dark-granite.png` | Higgsfield job `100d4226-5e4b-4894-a12b-a301921df6da` |
| `stills/kitchen-b-white-marble.png` (not chosen) | Higgsfield job `c56368af-1d00-4217-bf9d-5a265080c12f` |

## AI takes

Muse Video 2 (`muse_video_2_0`), 9:16, 12 s, 720p, 12 credits each. Still A is the only image reference; the character is the `robert-cap` element tag in the prompt.

| Take | Job | Used |
|---|---|---|
| 1 | `a9f363e0-3610-477c-b823-19718eadd03f` | No: he lets go at chest height, so the phone tumbles through the air before it slides |
| 2 | `e92644dc-419b-436b-a6c4-b3d9bb3af32e` | No (first version): low sweep is good, but his face warps and smears near the lens |
| 3 | `2d4220d6-9cad-4883-a742-3ec609fa44bb` | No: his head is out of frame too long and the phone is hidden behind him |
| 4 | `bfc43983-8abc-4c4b-b2bb-3cfe72b4ce8e` | Yes, frames 3-271: closer, steady face, deadpan look, low slide |

Takes 3 and 4 also use the `robert-cap` sheet (`596eced0-0268-47f9-86e2-8c956321f3e4`) as a second image, and change the prompt below: a "his face is the most important thing" block right after the no-text line, a normal lens instead of the wide one, framed cap to thighs from two metres, steady hands, small reaction (no wide eyes), and his head never comes toward the lens.

Edit notes: scaled to 1080x1920 with lanczos, ends on his look back at us, and the phone's landing is turned down 9 dB so it sounds soft.

## Reference (8.0 s, 30 fps, one take)

Reveal 1.5-2.2 s, he notices at about 3 s, phone goes at 3.5 s, caption off at 4.2 s. His selfie line starts at 1.0 s, while the door is still opening.

Caption: white bold geometric sans (looks like Nexa Bold), three centred lines at y = 1038, 1149 and 1260. Ours uses Figtree ExtraBold with a soft shadow, at the same height as the reference.

## Before posting

- [ ] Robert's OK on his AI likeness and the invented voice.
- [ ] The homeowner's OK to show their kitchen.

## Muse prompt (takes 1 and 2)

```
A single continuous shot of 12 seconds with no cuts, one unbroken take, a real phone video filmed by a homeowner from her own eyes: she steps round a wall corner into her kitchen and catches the stone repair man filming himself, and he slides his phone away across the floor and pretends he was working all along.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

THE LOOK: an ordinary present-day home video shot on a good phone, the kind a homeowner films without thinking. Nothing is staged, graded or lit for a camera. Honest exposure, true household colours, skin with pores and a little shine, slight noise in the shadows, the picture brightening for half a second as the phone adjusts from the near wall to the room. The comedy is played completely straight, like something that really happened.

LIGHT: only what is really in the room. Late-morning daylight comes through the pale curtain over the sink on the left and lays two slanted strips of sun on the wooden cabinets. Warm recessed ceiling lights fill the rest and shine as small round reflections in the black stone. The man is seen from the side away from the window: the daylight comes across from beyond him and catches the bridge of his nose, the rim of his glasses, his cheekbone and his outstretched forearm, while the side of his face nearest us stays a little darker and warm from the ceiling lights. His eyes can always be read under the peak of the cap. The light stays steady. The only thing that moves in it is his reflection sliding across the polished stone when he moves.

COLOUR: honey-coloured wood, deep black stone, cream walls, oatmeal canvas on the floor, a thin line of blue tape. Warm and ordinary, whites left slightly yellow by the ceiling lights.

LENS AND CAMERA: the wide main lens of a phone held upright at a standing woman's eye level. We are her eyes. Everything from one metre to the far wall is in focus, only the wall corner right beside the lens is soft and huge. She starts tight behind the wall, leans round the corner, takes two slow quiet steps into the kitchen, and stops about two and a half metres from him with a clear view of him from cap to boots and of the floor behind him. Small footstep bounce, a slight tilt, one little jolt of surprise when he sees her. When the phone slides away the camera dips after it half a beat late, then comes back up to his face and stays there. It never zooms and never circles him.

SPEECH: three short lines, each spoken once, in natural American English.
The man, to his own phone, bright and a bit too rehearsed: "Hey, this is Expert Stone Repair."
The homeowner, a woman, unseen, close to the microphone, flat and curious: "Hey."
The man, a second and a half later, too casual, a little out of breath, eyes on the stone: "I'm not doing anything here."
His lips move only on his two lines. Her voice comes from behind the camera and his mouth stays shut while she speaks.

EYES: first he looks only at the screen of his own phone, on the left of the frame. At "Hey" his eyes jump to the homeowner. We are the homeowner, so for that one frozen second he looks straight at us. Then his eyes drop to the stone and stay there. After his last line one quick sideways glance at us to see if it worked, and down again.

ACTING: what causes it: a grown man has been caught making a selfie video at work. How he hides it: speed, and a very serious working face. The moment control slips: the frozen second with his mouth still half open from his own sentence, and the tiny glance at the end. It shows in his eyebrows lifting above the glasses, the held breath, the shoulders dropping. Small and real. No mugging, no cartoon face.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>, and he is the man standing in @Image1: take his face, hair, build and clothes, never the grey studio, the poses or the three-panel layout of his sheet. He is in his fifties, clean-shaven, with short hair at the sides, square black glasses, and a plain black baseball cap that stays on his head the whole time. A plain sand-tan crew-neck work T-shirt, dark charcoal canvas work pants with a little stone dust, black leather work boots. He is the only person we see. Of the homeowner we see only one bare hand, in the first seconds: a slim woman's hand with short plain nails and no jewellery, not the larger hand in @Image1.

THE PLACE is exactly the kitchen of @Image1. A long island of polished black granite with fine pale speckles runs away from us on the left, its sides wrapped in clear plastic film with a strip of blue painter's tape under the edge of the stone. Honey maple cabinets with raised panels, beige travertine tiles with a few small black ones, a stainless microwave above a range wrapped in plastic, a window with a pale curtain on rings. On the right a tall stainless fridge wrapped in clear film. Between the island and the fridge an open aisle runs back to a short hallway and a white door. Wrinkled oatmeal canvas drop cloths cover the whole floor of the aisle. An unbranded teal and grey electric stone polisher with a round pad lies on the island within his reach.

THE TAKE, in one piece:
0-2 s. We are close behind the wall. A plain painted wall corner fills more than half the picture at the right, soft and huge, and the homeowner's hand rests its fingers on its edge. We lean round it and the kitchen opens up. We can already hear him clear his throat.
2-5 s. Now we see him, standing on the drop cloth beside the island, turned three quarters to the left, one arm stretched out in front of him with a black phone held upright at face height, its screen toward his own face. He smiles at the screen and says: "Hey, this is Expert Stone Repair." He has not noticed us. We take two quiet steps closer. The wall and the hand slip out of the frame.
5-7 s. From behind the camera the homeowner says: "Hey." His head turns and his eyes land on us. He freezes, arm still out, phone still up, mouth half open, eyebrows up. One full second of nothing.
7-8 s. All at once he bends his knees and swoops the arm down low, past his hip and behind him, the back of his hand almost brushing the cloth, and lets the phone go at ankle height. It slides flat on its back over the canvas, away from us down the middle of the aisle toward the white door, pushing up one small wrinkle, and comes to rest lying on the cloth two metres behind him. It is a quick, low, soft slide, like sliding a book along a carpet. The phone never leaves the floor, never goes above his knee and touches nothing but cloth. He does not look at it.
8-9 s. In the same movement he straightens up to the island and takes the polisher that was lying on the counter with both hands, and sets its round pad flat on the stone.
9-12 s. He moves the polisher in small careful circles, switched off and silent, leaning in, very serious, and says to the countertop: "I'm not doing anything here." A short pause. One quick sideways glance at us, and back to the stone, still circling. The take ends on him working.

RULES. Only live sound, as the homeowner's phone records it, without music: her soft footsteps on canvas, the quiet hum of the house, his voice with a little kitchen echo, the cloth rustling, one soft dry hiss as the phone slides over canvas, the small tap of the pad being set down. No crash, no clatter, no cracking. No narration, no subtitles. There is one phone in the man's hand, the same black phone from start to finish, and after the slide his hands hold only the polisher. The polisher lies on the counter in the same spot until he picks it up. Nothing is thrown, nothing falls, nothing breaks, and nothing touches the stone, the cabinets or the appliances except the polisher pad. The plastic film and the blue tape are plain, and nothing in the room carries readable words. Hands have five fingers. His cap and glasses stay on. One man, one unseen woman, no one else. One unbroken take with no cuts.
```

## Muse prompt (takes 3 and 4, take 4 is the one used)

Model `muse_video_2_0`, 12 s, 9:16, 2 takes. References attached: image_references `100d4226-5e4b-4894-a12b-a301921df6da`, image_references `596eced0-0268-47f9-86e2-8c956321f3e4`.

```
A single continuous shot of 12 seconds with no cuts, one unbroken take, a real phone video filmed by a homeowner from her own eyes: she steps round a wall corner into her kitchen and catches the stone repair man filming himself, and he slides his phone away across the floor and pretends he was working all along.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

HIS FACE IS THE MOST IMPORTANT THING IN THE PICTURE. It is one solid, real, unchanging face from the first frame to the last: the same jaw, the same nose, the same mouth, the same square glasses sitting level on the same nose, at every angle and in every movement. It never stretches, swells, melts or changes shape. His whole head, cap included, stays inside the picture in every single frame after we round the corner, including while he bends down. His head never comes toward the lens: when he moves, he moves sideways and down, always about two metres away from us. He moves at an ordinary human speed, so his features stay readable while he moves.

THE LOOK: an ordinary present-day home video shot on a good phone. Nothing is staged, graded or lit for a camera. Honest exposure, true household colours, crisp focus on his face, skin with pores, fine lines and light stubble, slight noise in the shadows. The comedy is played completely straight, like something that really happened.

LIGHT: only what is really in the room. Late-morning daylight comes through the pale curtain over the sink on the left. Warm recessed ceiling lights fill the rest and shine as small round reflections in the black stone. The daylight comes across from beyond him and catches the bridge of his nose, the rim of his glasses, his cheekbone and his outstretched forearm, while the side of his face nearest us stays a little darker and warm. His eyes can always be read under the peak of the cap. The light stays steady.

COLOUR: honey-coloured wood, deep black stone, cream walls, oatmeal canvas on the floor, a thin line of blue tape. Warm and ordinary.

LENS AND CAMERA: a phone held upright at a standing woman's eye level, using its normal 50mm-equivalent lens with natural proportions, never the wide lens, no stretching at the edges. We are her eyes. She starts tight behind the wall, leans round the corner, takes two slow quiet steps and then stands still two metres from him. From there he fills the frame from the top of his cap down to his thighs, his face large and clear in the upper third, with the open aisle and the floor behind him visible past his hip on the right side. Her hands are steady: gentle breathing movement only. When the phone slides away the camera tilts down only a few degrees, slowly, his head still in the top of the picture, and tilts back up. No fast pans, no whip, no zoom.

SPEECH: three short lines, each spoken once, in natural American English.
The man, to his own phone, warm, easy and friendly: "Hey, this is Expert Stone Repair."
The homeowner, a woman, unseen, close to the microphone, flat and curious: "Hey."
The man, a second and a half later, too casual, eyes on the stone: "I'm not doing anything here."
His lips move only on his two lines, clearly and in time with each word. Her voice comes from behind the camera and his mouth stays shut while she speaks. The voices never overlap.

EYES: first he looks only at the screen of his own phone, on the left of the frame. At "Hey" his eyes go to the homeowner and hold for one second. Then his eyes drop to the stone. After his last line one quick sideways glance at us to see if it worked, and down again.

ACTING: a grown man has been caught making a selfie video at work. He hides it with a very serious working face. The moment control slips is tiny: his smile stops, his lips close, his eyebrows lift a few millimetres, he holds his breath. His eyes stay their normal size behind the glasses. Small, dry and real. No bulging eyes, no gaping mouth, no mugging, no cartoon face.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>, and he is the man standing in @Image1. His face is exactly the face in the large left-hand portrait of @Image2: copy it precisely. Take his face, hair, build and clothes, never the grey studio, the poses or the three-panel layout. He is in his fifties, with short hair at the sides, square black glasses, and a plain black baseball cap that stays on his head the whole time. A plain sand-tan crew-neck work T-shirt, dark charcoal canvas work pants, black leather work boots. He is the only person we see.

THE PLACE is exactly the kitchen of @Image1. A long island of polished black granite with fine pale speckles runs away from us on the left, its sides wrapped in clear plastic film with a strip of blue painter's tape under the edge of the stone. Honey maple cabinets with raised panels, beige travertine tiles, a stainless microwave above a range wrapped in plastic, a window with a pale curtain. On the right a tall stainless fridge wrapped in clear film. Between the island and the fridge an open aisle runs back to a short hallway and a white door. Wrinkled oatmeal canvas drop cloths cover the whole floor of the aisle. An unbranded teal and grey electric stone polisher with a round pad lies on the island right beside his free hand.

THE TAKE, in one piece:
0-1 s. We are close behind the wall, a plain painted wall corner soft and huge at the right. We lean round it and the kitchen opens up.
1-5 s. Now we see him clearly and quite close, standing beside the island, turned three quarters to the left, one arm stretched out with a black phone held upright at face height, its screen toward his own face. He smiles at the screen and says: "Hey, this is Expert Stone Repair." He has not noticed us. The wall slips out of the frame.
5-7 s. From behind the camera the homeowner says: "Hey." His head turns smoothly and his eyes land on us. He stops still, arm still out. One full second of nothing.
7-9 s. Without taking his serious eyes off us he bends his knees, lowers the arm down past his hip and behind him, and lets the phone go at ankle height. His face stays upright, toward us and in the picture while he does it. The phone slides flat on its back over the canvas, away from us down the aisle toward the white door, and comes to rest on the cloth. A quick, low, soft slide, like sliding a book along a carpet. The phone never leaves the floor and touches nothing but cloth.
9-10 s. He straightens up, turns to the island and rests both hands on the polisher, its round pad flat on the stone.
10-12 s. He moves the polisher in small careful circles, switched off and silent, very serious, and says to the countertop: "I'm not doing anything here." One quick sideways glance at us. The take ends there.

RULES. Only live sound, as the homeowner's phone records it, without music: her soft footsteps on canvas, the quiet hum of the house, his voice with a little kitchen echo, the cloth rustling, one soft dry hiss as the phone slides over canvas. No crash, no clatter. No narration. There is one phone in the man's hand, the same black phone from start to finish, and after the slide his hands hold only the polisher. Nothing is thrown, nothing falls, nothing breaks. The plastic film and the blue tape are plain, and nothing in the room carries readable words. Hands have five fingers. His cap and glasses stay on. One man, one unseen woman, no one else. One unbroken take with no cuts.
```

## Image prompts for the kitchen stills

Model `nano_banana_3`, 9:16 2k. References attached: image_references `afd60eea-cc53-4891-a766-03e75c73305b`.

```
A candid vertical phone-video frame taken by a homeowner at standing eye level, just as they step round a wall corner into their own kitchen and catch a tradesman filming himself.

THE KITCHEN is exactly the real kitchen in the attached photo, seen from nearly the same spot, reframed to vertical: the long speckled black granite island with its mirror polish, the honey-maple raised-panel cabinets, the beige travertine tile backsplash with small black accent tiles, the stainless microwave over the range, the range wrapped in clear plastic, the window with the pale grommet curtain on the left, the clear plastic masking film with blue painter's tape along its top edge over the lower cabinets and island sides, the stainless fridge wrapped in clear film on the right, the white door at the end of the short hallway, cream walls, recessed ceiling lights, wrinkled beige canvas drop cloths covering the floor. Keep the layout, materials and proportions of the photo. The worker in the black hoodie in the photo is gone: nobody stands at the sink. The masking film is plain and clear, with no printing on it.

FOREGROUND: the right edge of the frame, about a fifth of its width, is a plain cream drywall corner, close to the lens and slightly out of focus. The homeowner's own left hand, natural and five-fingered, bare, no jewellery, reaches in from the lower right edge and rests its fingers round that wall corner.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>: same face, square black glasses, plain black baseball cap, plain sand-tan crew-neck T-shirt, dark charcoal work pants, black leather work boots. He is the only person. He stands on the drop cloth in the open aisle between the island and the fridge, about three metres from us, visible from cap to boots, body in three-quarter view turned toward the island. He holds a black smartphone upright in his outstretched right hand at face height, over the island side, filming a selfie video: the SCREEN of the phone faces his own face, so we see the phone from its edge or back. He looks at the phone screen with a friendly on-camera expression, mouth slightly open mid-word. He has not noticed us and does not look at the camera. His other arm hangs relaxed. Behind him and beside him the drop cloth is open and clear all the way back toward the hallway.

On the island top near him rests a handheld electric stone polisher with a round pad, unbranded, its cord trailing off.

LOOK: an ordinary modern smartphone video still. Natural daylight from the curtained window mixed with the warm ceiling lights, slight hand-held tilt, deep focus, real skin texture, mild noise, no beauty lighting, no cinematic grade, no background blur beyond the near wall corner. No text, no logos, no captions, no interface overlay, no extra people, no reflections of other people.
```

Model `nano_banana_3`, 9:16 2k. References attached: image_references `05d1c0a4-d688-4225-a7e9-d27ca60fd877`.

```
A candid vertical phone-video frame taken by a homeowner at standing eye level, just as they step round a wall corner into their own kitchen and catch a tradesman filming himself.

THE KITCHEN is exactly the real kitchen in the attached photo, seen from nearly the same spot, reframed to vertical: the large white marble island with soft grey-beige diagonal veining and waterfall sides, the tall rectangular stainless steel island hood hanging from the ceiling above it, white shaker cabinets with black bar handles, the stainless fridge wrapped in clear plastic film, the wall oven, the small arched opening to the breakfast nook with pale yellow walls, the black-framed window over the back counter with garden light, clear masking film with blue painter's tape along its top edge round the island and cabinets, recessed ceiling lights, warm off-white walls, grey-brown wood plank floor under big wrinkled beige canvas drop cloths. Keep the layout, materials and proportions of the photo. Remove everything personal: the fridge door is completely bare, no papers, no cards, no photos, no magnets; the round sign above the arch is gone and the wall there is blank; no bags or boxes on the floor. The masking film is plain and clear, with no printing on it.

FOREGROUND: the left edge of the frame, about a fifth of its width, is a plain off-white drywall corner, close to the lens and slightly out of focus. The homeowner's own right hand, natural and five-fingered, bare, no jewellery, reaches in from the lower left edge and rests its fingers round that wall corner.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>: same face, square black glasses, plain black baseball cap, plain sand-tan crew-neck T-shirt, dark charcoal work pants, black leather work boots. He is the only person. He stands on the drop cloth in the open aisle on the right-hand side of the island, about three metres from us, visible from cap to boots, body in three-quarter view turned toward the island. He holds a black smartphone upright in his outstretched hand at face height, over the island side, filming a selfie video: the SCREEN of the phone faces his own face, so we see the phone from its edge or back. He looks at the phone screen with a friendly on-camera expression, mouth slightly open mid-word. He has not noticed us and does not look at the camera. His other arm hangs relaxed. Behind him the drop cloth is open and clear.

On the island top near him rests a handheld electric stone polisher with a round pad, unbranded, its cord trailing off.

LOOK: an ordinary modern smartphone video still. Natural daylight from the windows mixed with the warm ceiling lights, slight hand-held tilt, deep focus, real skin texture, mild noise, no beauty lighting, no cinematic grade, no background blur beyond the near wall corner. No text, no logos, no captions, no interface overlay, no extra people, no reflections of other people.
```

Model `nano_banana_3`, 9:16 2k. References attached: image_references `fee4b504-8453-423f-a63c-546118e5e9f0`.

```
Edit this photo and keep everything else pixel-for-pixel the same: same framing, man, face, glasses, cap, hands, phone, kitchen, light and drop cloths. Only these changes: 1) remove every block of grey or blue printed text and print marks from the clear plastic masking film on the island sides, on the lower cabinets and on the fridge, so the film is plain, clear, unprinted plastic with just a solid blue painter's tape strip along its top edge; the cardboard-coloured and wood surfaces behind it stay as they are. 2) remove the white label and all lettering from the electric polisher on the counter, leaving plain unbranded housing. 3) the blue tape is plain with no lettering. Add nothing.
```

Model `nano_banana_3`, 9:16 2k. References attached: image_references `54812fb0-5b79-4a6e-8453-076eb86ad515`.

```
Edit this photo and keep everything else pixel-for-pixel the same: same framing, man, face, glasses, cap, hands, phone, kitchen, light and drop cloths. Only these changes: 1) remove every block of blue or grey printed text and print marks from the clear plastic masking film on the island, the drawers, the back counter and the fridge, so the film is plain, clear, unprinted plastic with just a solid blue painter's tape strip along its top edge. 2) remove the brand lettering from the upper right of the fridge door. 3) remove the label and all lettering from the electric polisher on the marble, leaving plain unbranded housing. 4) remove the small black stand with the arm that rises from the island directly behind the phone, and show clean marble and the room behind it, so the phone stands out clearly in his hand. 5) clear the small clutter off the round table in the nook so the table top is empty. Add nothing.
```
