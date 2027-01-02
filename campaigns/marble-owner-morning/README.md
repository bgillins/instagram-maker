# How every marble owner starts their day

Based on #121: https://www.instagram.com/reel/De9Ma5NRAz9/ ("How every carpenter starts their day", one locked shot of a man solemnly pulling up his socks and striding off as the song kicks in, 11.5 s)

**Idea.** A tiny, silly ritual that everyone who shares it recognises, played like a boxer walking into the ring. Ours: before coffee, a homeowner in her robe walks up to her marble island, crouches until her eyes are level with the stone and checks it with one eye shut, first from the left, then from the right. She finds something, rubs it with her sleeve, is satisfied, springs up and marches off.

Finished reel: `out/marble-owner-morning.mp4`, 13.8 s (11.53 s + end card), 1080x1920, 30 fps, -14 LUFS.

## Timeline

One uncut, locked shot like the original. The phone never moves, so the take could be sped up and slowed down a little between actions without a visible join. That puts every action on the same beat as in the original.

| Time (s) | Picture | Source seconds (speed) | On-screen text | Sound |
|---|---|---|---|---|
| 0.00-1.45 | She walks up to the far end of the island and lays her hands on the stone | 0.00-5.50 (1.025x) | The caption, all the way through | Brass fanfare |
| 1.45-2.65 | She sinks down until her eyes are level with the marble | same | same | Fanfare |
| 2.65-4.95 | One eye shut, she looks along the stone and tilts her head | same | same | Fanfare, then the squealing hook |
| 4.95-6.45 | She slides over to the other corner and does it again | 5.50-6.71 (1.1x) | same | The beat drops at 5.36 |
| 6.45-7.35 | Eyes wide: there is something. The sleeve comes up | 6.71-7.25 (1.625x), 7.25-7.88 (1.1x) | same | Rap and beat |
| 7.37-9.40 | The sleeve lands on the snare at 7.37, she rubs, looks, and is satisfied | 7.88-10.04 (1.065x) | same | Rap and beat |
| 9.40-9.57 | She springs upright on the kick at 9.40 | 10.04-10.38 (2x) | same | Rap and beat |
| 9.57-11.10 | All business, she marches past the phone on the right | 10.38-11.79 (0.9x) | same | Rap and beat |
| 11.10-11.53 | The empty kitchen and the clean stone | last frame held 0.4 s | same | Rap and beat |
| 11.53-13.83 | End card (logo, what we do, phone, license) | tools/reel.py | End card | The song goes on and fades |

Caption: How every marble owner / starts their day. Two centred lines, white with a tight black edge, in Fraunces, the closest open-licence match to the heavy, soft serif of the original. The font is kept in `assets/fonts/` (one weight, basic Latin, with its licence). It sits at 48-54% from the top, a little lower than the original's 44-50%, so that it lies on the marble and never covers her face or the rubbing sleeve.

## Real clips and lifted parts

No real job footage and no picture from the original. Only the song is lifted. The woman, the kitchen and the marble are generated, so nothing in this reel may be shown as a real job. The marble is clean and whole from start to finish; no damage and no repair is shown.

## Generation

Muse Video 2 (`muse_video_2_0`), 9:16, 12 s, 720p, two takes, one round, no references. 24 credits. The original reel was not uploaded anywhere.

| Take | Job | Credits | Used |
|---|---|---|---|
| 1 | `0ee710f0-2dc5-46e8-bf49-b12362c2ee95` | 12 | No: at the left corner her chin shows through the stone |
| 2 | `e0aac08e-08bc-4891-95b6-f92c2a96ef31` | 12 | **Yes**: every action is there, clear and in the right order, the picture does not move, face and hands stay clean. Her sleeve swings back into the picture at 11.83 s, so the last frames are not used |

### Prompt, round 1 (two takes of 12 s, nothing attached)

```
A single continuous shot of 12 seconds with no cuts, one unbroken take from a phone that a homeowner has propped up on her own kitchen island and left running: before coffee, before anything else, a woman in a bathrobe walks up to her white marble island, crouches until her eyes are level with the stone, checks it from the left corner, checks it from the right corner, rubs one spot with her sleeve, and marches off satisfied.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

THE CAMERA NEVER MOVES, the most important rule. The phone stands upright on the near end of the island, about thirty centimetres above the stone, and looks along the whole length of the marble to the far end. It is locked off like a camera on a tripod: no drift, no shake, no pan, no tilt, no zoom, no cut. The cabinets, the window and the edges of the stone stay in exactly the same place in the picture from the first frame to the last. Only she moves. The phone itself is never seen.

FRAMING: the phone looks slightly down along the stone. The far edge of the island crosses the picture at two fifths of its height from the top. Everything below that line is marble, one long, empty, softly shining surface that comes towards us and fills the whole lower part of the picture. Everything above that line is the woman and the kitchen behind her. When she stands, her head is close to the top edge of the picture. When she crouches, her eyes are just above the far edge of the stone. Her face is always in the upper two fifths of the picture.

THE LOOK: an ordinary present-day home video from a good phone. Nothing is staged, graded or lit for a camera. Honest exposure, true household colours, crisp focus from the middle of the stone to the back wall, skin with pores and fine lines, slight noise in the shadows. The comedy is played completely straight, like something she really does every day.

LIGHT: only what is really in the room. Early, clear morning daylight comes through one wide window behind her on the left. We look at her from the shadow side: the light comes across from beyond her, edges her hair, her cheekbone and the shoulder of her robe, and runs towards us over the marble as one long pale reflection, so the surface of the stone reads like still water. The side of her face nearest us is a little darker, but always easy to read. The lamps are off. The light stays steady. The marble is a soft grey-white and never burns out.

COLOUR: grey-white stone with long grey veins, white cabinets, a pale oak floor, and one dusty blue robe.

LENS: the normal lens of the phone with natural proportions, never the ultra-wide, no stretching at the edges.

EYES: always on the marble, running along its surface an arm's length in front of her. She has forgotten that the phone is there. She never looks at it, not even when she walks past it.

ACTING: what causes it: she owns marble, and every morning she has to know that it survived the night. How she hides it: with the calm, serious face of an expert on an inspection, like a carpenter closing one eye to see if a board is straight. The moment control slips: at the one spot her lips press together and the rubbing gets a little faster. Then one short nod. Small, dry and real. No mugging, no cartoon face, no bulging eyes. Nobody speaks and her mouth stays closed.

THE WOMAN: an ordinary woman of about fifty, light skin with fine lines, short wavy ash-blonde hair flattened on one side from sleep, no make-up. She wears a thick, plain, dusty blue terry bathrobe, closed up to the collar and tied with its belt, with long wide sleeves down to her wrists, over plain long cotton pyjamas buttoned to the neck, and grey felt slippers. No jewellery, no watch, no glasses, nothing in her hands. She is the only person we see.

THE PLACE: a real, lived-in family kitchen early in the morning. The island is long and completely empty: no cup, no bowl, no cloth, nothing stands on it. Its top is one slab of real white marble with long soft grey veins running towards us, a gentle shine and a simple straight edge. Behind it white painted cabinets, a steel stove, a coffee maker on the back counter, a wide window with a plain blind, pale oak floorboards. Along the right side of the island an open aisle runs from the far end of the kitchen straight past the phone.

THE TAKE, in one piece, five clear actions, one after the other:
0-3 s. WALKS UP. In the very first frame she is already in the picture, walking briskly towards the far end of the island with her eyes on the stone. She stops at its far left corner, lays her fingertips on the edge, bends her knees and sinks down until her eyes are just above the surface.
3-5 s. LEFT CORNER. She closes one eye and looks along the stone, completely still, like a carpenter checking if a board is straight. Her head tilts slowly to one side.
5-7 s. RIGHT CORNER. Staying down low, she shuffles quickly sideways to the far right corner: only her hair, her eyes and her shoulders glide along behind the edge of the stone. She stops there, closes one eye again and looks along the stone from that side.
7-9 s. THE SPOT. Both eyes open: there is something. She leans forward over the stone, pulls the cuff of her robe over the heel of her hand and rubs one small place on the marble in front of her, in quick little circles. She bends her face close to it, looks, and gives one short nod.
9-12 s. MARCHES OFF. She springs upright, suddenly all business, and strides with long quick steps down the right side of the island, straight towards us and past the phone. Her blue robe fills the right edge of the picture for a moment and she is gone. The empty kitchen and the clean stone stay for the last half second.

RULES. Only live sound as the phone hears it, without music: slippers on wood, cloth rubbing on stone, the hum of a refrigerator, a bird outside. No speech, no narration. One woman, no one else. Hands have five fingers. Her robe stays tied and closed. The marble stays clean and whole: no stain, no crack, no water, nothing spills, nothing falls, nothing breaks. Nothing in the room carries readable words. One unbroken take with no cuts, and the phone never moves.
```

## Sound

Original reel sound: "Jump Around" by House of Pain, from its opening fanfare, with no live sound. The sound of the generated clip is off. The song starts at the same place as in the original.

The original stops dead at 11.53 s. To keep the music going under the end card, the song jumps back exactly two bars (4.618 s) at 11.34 s, in a gap between two words, and fades out over the last 0.6 s.

To clear before posting: this is a commercial recording. A business account cannot use it freely and it cannot run in an ad without a licence for the recording and the song. Either post with the same song picked inside the app, if it is offered to the account, with our sound off and the picture lined up to the fanfare, or swap in a licensed track with a fanfare and a beat drop after about 5.4 s.

## Rebuild

`python3 tools/reel.py campaigns/marble-owner-morning`

Needs `assets/clips/r1-take2.mp4` (job above) and `assets/audio/ref.wav` (the sound of the original reel, 48 kHz stereo). Neither is in git. The caption loads `assets/fonts/fraunces.css` by its full path in `spec.json` (`/home/user/instagram-maker/...`); change that path if the repo is somewhere else, or the caption falls back to another serif.
