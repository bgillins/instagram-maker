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
