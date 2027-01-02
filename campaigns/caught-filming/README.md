# Caught Filming (Expert Stone Repair)

One-take comedy reel, 9:16, 12 s plus end card. The homeowner walks round the corner and catches Robert making a selfie video. He slides the phone away along the drop cloth and goes "back to work".

**Status: phase 1, waiting for kitchen approval. No video has been generated.**

## Stills to approve

Gitignored: this repo is public and these are real clients' kitchens.

| Still (`assets/stills/`) | Chosen job | First pass |
|---|---|---|
| `kitchen-a-dark-granite.png` | `100d4226-5e4b-4894-a12b-a301921df6da` | `fee4b504-8453-423f-a63c-546118e5e9f0` |
| `kitchen-b-white-marble.png` | `c56368af-1d00-4217-bf9d-5a265080c12f` | `54812fb0-5b79-4a6e-8453-076eb86ad515` |

Nano Banana 3, 2k, 9:16, high thinking, 0.75 credits each. The first pass used the job photo and the character element. The second pass cleaned the printing off the plastic film and the tool labels.

Changed from the real photos:

- A: the worker at the sink is gone.
- B: fridge papers, wall sign and floor clutter are gone. So is the black tap beside the covered cooktop, which stood right behind the phone.

## Reference timing (8.0 s, 30 fps, one take)

| Time | Beat |
|---|---|
| 0.0-1.3 | Hand reaches the door handle and turns it |
| 1.5-2.2 | Door swings open, he is revealed filming himself |
| 2.8-3.1 | He notices us |
| 3.5 | Phone goes up and over his shoulder |
| 4.2 | Caption disappears |
| 4.3-8.0 | He bends down and works, no look back |

Ours runs longer because it has three spoken lines: reveal 0-2, his line 2-5, "Hey" and freeze 5-7, slide 7-8, polisher 8-9, last line and glance 9-12.

## Caption style (add in the edit, never in the prompt)

- Text: "When the customer walks / in on you shooting / content", three centred lines.
- Plain white, bold geometric sans, sentence case, no outline, box or shadow. It looks like Nexa Bold (judged by eye). Outfit or Montserrat Bold are free near matches.
- At 1080x1920: about 70 px type, 111 px line pitch, line centres at y = 1038, 1149 and 1260, widest line about 925 px.
- On from the first frame, gone just after the phone leaves his hand: 4.2 s in the reference, about 8 s in ours.
- White text will be hard to read over the pale drop cloth. Add a soft shadow, or move the caption up onto the ceiling area.

## Running the video

- Model `muse_video_2_0`, mode `generate`, duration 12, aspect ratio 9:16, count 2.
- Attach the approved still as the only image (`image_references`, value = its job id). It is @Image1. The character comes from the element tag inside the prompt.
- Output is 720p with sound. Upscale the take we keep.
- Riskiest moment: 7-8 s, the phone slide. If it flies or vanishes, fix that paragraph first.
- Muse invents the voice. Check it against Robert's, and redub if needed.

### Prompt, kitchen A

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

### Prompt, kitchen B

```
A single continuous shot of 12 seconds with no cuts, one unbroken take, a real phone video filmed by a homeowner from her own eyes: she steps round a wall corner into her kitchen and catches the stone repair man filming himself, and he slides his phone away across the floor and pretends he was working all along.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

THE LOOK: an ordinary present-day home video shot on a good phone, the kind a homeowner films without thinking. Nothing is staged, graded or lit for a camera. Honest exposure, true household colours, skin with pores and a little shine, slight noise in the shadows, the picture brightening for half a second as the phone adjusts from the near wall to the room. The comedy is played completely straight, like something that really happened.

LIGHT: only what is really in the room. Bright garden daylight comes through the black-framed window over the back counter and the small breakfast nook beyond the arch. Warm recessed ceiling lights fill the rest and shine as small round reflections in the white stone. The man is seen from the side away from the window: the daylight comes across from beyond him and catches the bridge of his nose, the rim of his glasses, his cheekbone and his outstretched forearm, while the side of his face nearest us stays a little darker and warm from the ceiling lights. His eyes can always be read under the peak of the cap. The light stays steady. The only thing that moves in it is his reflection sliding across the polished stone when he moves.

COLOUR: warm white cabinets, white stone with grey-beige veins, brushed steel, oatmeal canvas on the floor, green garden light in the window, a thin line of blue tape. Warm and ordinary.

LENS AND CAMERA: the wide main lens of a phone held upright at a standing woman's eye level. We are her eyes. Everything from one metre to the far wall is in focus, only the wall corner right beside the lens is soft and huge. She starts tight behind the wall, leans round the corner, takes two slow quiet steps into the kitchen, and stops about two and a half metres from him with a clear view of him from cap to boots and of the floor behind him. Small footstep bounce, a slight tilt, one little jolt of surprise when he sees her. When the phone slides away the camera dips after it half a beat late, then comes back up to his face and stays there. It never zooms and never circles him.

SPEECH: three short lines, each spoken once, in natural American English.
The man, to his own phone, bright and a bit too rehearsed: "Hey, this is Expert Stone Repair."
The homeowner, a woman, unseen, close to the microphone, flat and curious: "Hey."
The man, a second and a half later, too casual, a little out of breath, eyes on the stone: "I'm not doing anything here."
His lips move only on his two lines. Her voice comes from behind the camera and his mouth stays shut while she speaks.

EYES: first he looks only at the screen of his own phone, on the left of the frame. At "Hey" his eyes jump to the homeowner. We are the homeowner, so for that one frozen second he looks straight at us. Then his eyes drop to the stone and stay there. After his last line one quick sideways glance at us to see if it worked, and down again.

ACTING: what causes it: a grown man has been caught making a selfie video at work. How he hides it: speed, and a very serious working face. The moment control slips: the frozen second with his mouth still half open from his own sentence, and the tiny glance at the end. It shows in his eyebrows lifting above the glasses, the held breath, the shoulders dropping. Small and real. No mugging, no cartoon face.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>, and he is the man standing in @Image1: take his face, hair, build and clothes, never the grey studio, the poses or the three-panel layout of his sheet. He is in his fifties, clean-shaven, with short hair at the sides, square black glasses, and a plain black baseball cap that stays on his head the whole time. A plain sand-tan crew-neck work T-shirt, dark charcoal canvas work pants with a little stone dust, black leather work boots. He is the only person we see. Of the homeowner we see only one bare hand, in the first seconds: a slim woman's hand with short plain nails and no jewellery, not the larger hand in @Image1.

THE PLACE is exactly the kitchen of @Image1. A big island of polished white marble with soft diagonal grey-beige veins and stone sides stands in the middle, wrapped in clear plastic film with a strip of blue painter's tape under the edge of the stone. A tall rectangular stainless steel hood with a curved glass edge hangs from the ceiling above it. White shaker cabinets with black bar handles, a stainless fridge wrapped in clear film with completely bare doors, a wall oven, a small arch into a breakfast nook with yellow walls, a black-framed window over the back counter. To the right of the island an open stretch of floor runs back to the far wall. Wrinkled oatmeal canvas drop cloths cover the floor around him, grey-brown planks show only at their edges. An unbranded teal electric stone polisher with a round pad lies on the island within his reach.

THE TAKE, in one piece:
0-2 s. We are close behind the wall. A plain painted wall corner fills more than half the picture at the left, soft and huge, and the homeowner's hand rests its fingers on its edge. We lean round it and the kitchen opens up. We can already hear him clear his throat.
2-5 s. Now we see him, standing on the drop cloth beside the island, turned three quarters to the left, one arm stretched out in front of him with a black phone held upright at face height, its screen toward his own face. He smiles at the screen and says: "Hey, this is Expert Stone Repair." He has not noticed us. We take two quiet steps closer. The wall and the hand slip out of the frame.
5-7 s. From behind the camera the homeowner says: "Hey." His head turns and his eyes land on us. He freezes, arm still out, phone still up, mouth half open, eyebrows up. One full second of nothing.
7-8 s. All at once he bends his knees and swoops the arm down low, past his hip and behind him, the back of his hand almost brushing the cloth, and lets the phone go at ankle height. It slides flat on its back over the canvas, away from us over the open cloth on the right side of the island toward the far wall, pushing up one small wrinkle, and comes to rest lying on the cloth two metres behind him. It is a quick, low, soft slide, like sliding a book along a carpet. The phone never leaves the floor, never goes above his knee and touches nothing but cloth. He does not look at it.
8-9 s. In the same movement he straightens up to the island and takes the polisher that was lying on the counter with both hands, and sets its round pad flat on the stone.
9-12 s. He moves the polisher in small careful circles, switched off and silent, leaning in, very serious, and says to the countertop: "I'm not doing anything here." A short pause. One quick sideways glance at us, and back to the stone, still circling. The take ends on him working.

RULES. Only live sound, as the homeowner's phone records it, without music: her soft footsteps on canvas, the quiet hum of the house, his voice with a little kitchen echo, the cloth rustling, one soft dry hiss as the phone slides over canvas, the small tap of the pad being set down. No crash, no clatter, no cracking. No narration, no subtitles. There is one phone in the man's hand, the same black phone from start to finish, and after the slide his hands hold only the polisher. The polisher lies on the counter in the same spot until he picks it up. Nothing is thrown, nothing falls, nothing breaks, and nothing touches the stone, the cabinets or the appliances except the polisher pad. The plastic film and the blue tape are plain, and nothing in the room carries readable words. Hands have five fingers. His cap and glasses stay on. One man, one unseen woman, no one else. One unbroken take with no cuts.
```

## Before posting

- [ ] Kitchen approved.
- [ ] Robert's OK on his AI likeness and voice, and the homeowner's OK to show their kitchen.
- [ ] End card with logo, (702) 605-6528 and NV-0088050.
