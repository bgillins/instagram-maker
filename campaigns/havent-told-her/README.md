# Haven't told her about the crack

Based on #081: https://www.instagram.com/reel/DgGT5JGy5p5/ (one phone take, 8.0 s: a worker gets a silent telling-off from his boss while a sweet old song plays, and the text tells us there is a second mistake)

**Idea.** A wife, seen from behind, gives her husband a silent, arm-waving telling-off about the wine ring his glass left on the marble, over the same sweet old song. He says nothing and slowly pulls his hood up. The text tells us why: she does not know about the crack by the sink yet. Both of his secrets are things Expert Stone Repair can fix, and that is the line on the end card.

Finished reel: `out/havent-told-her.mp4`, 9.77 s (7.97 s + 1.8 s end card), 1080x1920, 30 fps, -14 LUFS.

## Timeline

One continuous take, no cuts, like the original. The take is only played a little faster in two places, so the gestures land where they do in the original.

| Time (s) | Picture | Where it comes from | On-screen text | Sound |
|---|---|---|---|---|
| 0.0-1.8 | She points down at the wine ring, then holds her hand out, palm up. He stands dead still, one hand on the marble | Muse take 1, 0.33-5.20 s at 1.25x | When my wife just finished yelling / about the wine ring but I haven’t / told her about the crack by the sink (first frame to last, no animation) | Original song: strings, the singer comes in at 1.1 |
| 1.8-3.9 | Both her hands fly up, then the palm again | same | same | first sung line, then strings |
| 3.9-5.6 | She clamps both hands on her own head. He takes his hand off the marble (3.90), reaches behind his neck (4.3) and draws the hood up (on his head at 5.45-5.58, the original has 5.5-5.6) | take 1, 5.20-6.88 s at normal speed | same | strings only |
| 5.6-6.5 | Her arms drop, he lets go of the hood | take 1, 6.88-8.00 s at 1.25x | same | second sung line |
| 6.5-8.0 | Hood up, hands on hips (6.5), he stares past her. She points at the ring again | take 1, 8.00-9.49 s at normal speed | same | the sung line ends at 7.7 |
| 8.0-9.8 | End card: logo, "We can fix both.", phone, what we do, license | tools/reel.py | End card | strings only (see Sound) |

**Text look.** The original uses Instagram's own condensed caption font: white, black outline, three centred lines. The closest open font is Sofia Sans Extra Condensed, weight 500, made 12.7 % wider (SIL Open Font License 1.1). It is not in `tools/fonts`, so it is embedded in `spec.json`. Size 75 px, outline 7 px, 232-490 px from the top, in the empty ceiling above both heads.

## Two small repairs in the edit (no credits, both in the `grade` line of `spec.json`)

1. Her bun reached almost up to the text. The top 300 px of the take are only plain ceiling, so that strip is stretched to 430 px and everything below it moves down. Nothing but ceiling is stretched.
2. The wine ring was a bit pale for a phone screen. Its own colour is made 2.2 times stronger, only on the bright stone in a small soft-edged patch, never on her sleeve.

The same line also converts the colours from bt.601 (how Muse files are tagged) to bt.709 (how the builder tags its file). Without that the reds turn orange.

## Real clips and lifted parts

No real job footage and no picture from the original, only its sound. The kitchen, the people, the marble and the ring are generated, so this must never be shown as a real job. Nobody in it is Robert.

## Generation

Muse Video 2 (`muse_video_2_0`), 9:16, 10 s, 720p, two takes, no references attached. 20 credits in all, one round.

| Round | Job | Credits | Used |
|---|---|---|---|
| 1, take 1 | `b8358171-bb84-483b-9489-286e2c2ef460` | 10 | **Yes**, 0.33-9.49 s. Crisp, plain phone look, his face is always in view, and the hood goes up slowly with both hands |
| 1, take 2 | `0d228f44-bffa-48b9-89b2-85daa9dcb08b` | 10 | No: yellow-green ceiling, softer picture, a grey patch in her hair, a ring on her finger, and she covers more of him |

Prompt, sent as it stands:

```
A single continuous shot of 10 seconds with no cuts, one unbroken take, a real phone video filmed by somebody standing in the kitchen: a wife, seen only from behind, gives her husband a long, exasperated telling-off about the red wine ring his glass left on the white marble, and he stands there without a word until he slowly pulls his hood up over his head and hides in it.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

THE FRAME IS THE MOST IMPORTANT THING, and it stays the same from the first frame to the last. It is a wide, calm picture with a lot of empty room above the people. The top forty percent of the picture is nothing but plain pale ceiling and bare cream wall: no heads, no hands, no hanging lamps, no cupboards up there. Both heads are at the middle height of the picture and never higher. On the right, close to us, she stands with her back to the camera, cut off at the thighs by the bottom edge, filling the right half. On the left, three metres away from us, he stands facing us, small enough that we see all of him from his hair down to his socks. Between the two of them, in the centre, is the corner of a marble island with one wine glass on it. His face is always clearly visible in the gap to the left of her, never behind her shoulder or her arm.

THE LOOK: an ordinary present-day home video shot on a good phone. Nothing is staged, graded or lit for a camera. Honest exposure, true household colours, everything sharp from her sleeve to the window at the back, skin with pores, slight noise in the shadows. The comedy is played completely straight, like something that really happened.

LIGHT: only what is really in the room. Soft grey morning daylight comes through a wide window over the sink, at the back on the left, behind him. A few warm recessed ceiling lights fill the rest and shine as small round reflections in the polished marble. The camera stands on the darker side of both of them: the window light comes across from beyond him and draws a pale edge along his cheekbone, his ear, his shoulder and later the rim of the hood, while the side of his face nearest us stays a little darker and warm. His eyes can always be read. She is a warm, solid shape against the bright room, with the daylight running along her sleeves and the edges of her fingers. The light stays steady.

COLOUR: white marble with soft grey veins, cream walls, pale oak floor, pale sage-green lower cabinets, her rust-orange cardigan, his charcoal hoodie, and one small note of dark wine red on the white stone. Warm and ordinary.

LENS AND CAMERA: a phone held upright and level at chest height, its normal main lens with natural proportions, never the wide lens, no stretching at the edges. The person holding it stands still, a step and a half behind her. There is only a gentle breathing sway of a few millimetres. No zoom, no pan, no step forward, no refocusing.

SPEECH: she does all the talking, fast and breathless, half to him and half to the ceiling, and because her back is to us we never see her mouth and cannot make out the words. He says nothing at all: his lips stay closed from the first frame to the last.

EYES: he looks at her face, and once at the spot on the stone where she points. While the hood goes up his eyes are on the floor. After that they rest on a point in the air beside her, to the right of the lens, on nothing at all. He never looks at us. She looks at him, at the stone and at the ceiling.

ACTING: what causes it: his glass left a ring on her marble. How he hides what he feels: a flat, blank, patient face, like a man waiting for a bus in the rain. The moment control slips: he swallows, his shoulders creep up a little, and then the hood goes up, slowly and with great care, as if it could make him invisible. He is guilty of something more than the ring, and it only shows in that swallow. Small, dry and real: no mugging, no gaping mouth, no bulging eyes.
She is baffled more than angry. Her gestures are big, round and a little funny, the gestures of somebody who cannot believe that a grown man has never heard of a coaster. They go to the stone, to the ceiling and to her own head. She stays on her spot the whole time, well over an arm's length away from him. She never steps toward him, never points a finger in his face, never touches him and never makes a fist.

SHE is in her forties, seen only from behind for the whole take; her face is never visible, not even from the side. Brown hair twisted up in a loose bun. A soft rust-orange knitted cardigan with long sleeves down to the wrists, blue jeans. Bare hands with five fingers each, no rings, no bracelets, no watch.

HE is in his middle forties, with an ordinary, kind, slightly round face, clean-shaven, short sandy hair thinning at the front. No glasses, no cap, no beard. He wears a plain charcoal-grey pullover hoodie with a big soft hood that hangs down his back at the start, without any letters or pictures, loose light-grey sweatpants and thick white socks without shoes. They are the only two people in the house.

THE PLACE: a tall, bright, lived-in family kitchen in a modern American house with a high plain white ceiling. At the back on the left, behind him, a counter with a steel sink under a wide window, pale sage-green lower cabinets, a dish towel over the handle of the oven. Pale oak floorboards. In the centre the near corner of a big kitchen island, its top a thick slab of polished white marble with soft grey veins. Near that corner stands one stemmed wine glass with a finger of red wine left in it, and right beside it on the bare stone is the ring: one clear, round, dark-red ring of wine, as wide as the foot of the glass, easy to see. The rest of the marble is clean and empty.

THE TAKE, in one piece:
0-2 s. She is already in full flow. Her left arm is stretched out low over the island, her finger pointing straight down at the red ring beside the glass. She taps the air above it twice, then turns that hand palm up: just look at it. He stands dead still, one hand resting on the edge of the marble, and looks at her with a flat face.
2-3 s. Her arms sink to her sides and she goes on talking, her head shaking. He does not move.
3-4 s. Both her hands fly up beside her own head, palms open, fingers spread, toward the ceiling.
4-5 s. Her left arm goes out over the marble, palm up, and bounces there twice: how? He does not move.
5-7 s. She puts both hands flat on top of her own head and keeps them there, elbows wide, in pure disbelief. In the same moment he takes his hand off the marble, lifts both hands slowly behind his neck, takes hold of the hood and draws it up over his hair to his forehead, both elbows high, his eyes down. It takes him nearly two full seconds. The hood settles softly round his face.
7-10 s. Her arms drop, and her left hand points down at the red ring again and stays there. He lowers his hands from the hood and puts both of them on his hips. Under the hood his face is as blank as before. He swallows once and stares past her at nothing. The take ends there and nothing is solved.

RULES. Only live sound, as the phone records it, without music: her quick exasperated voice with a little kitchen echo and no words we can make out, the hum of the fridge, the rustle of the hood. Nobody else speaks. Nothing is thrown, nothing falls, nothing breaks, the glass stays standing where it is and nobody picks it up. There is one glass and one ring. The hood is part of his hoodie from start to finish and goes up once. Hands have five fingers and real weight. Nothing in the room carries readable words. One woman from behind, one man, no one else, no children, no pets. Nobody looks into the lens. One unbroken take with no cuts.
```

## Sound

- The sound of the original reel, from its first frame: the song "What a Wonderful World" (strings, voice from 1.1 s). No live sound, the telling-off is silent on purpose, as in the original. The sound of the Muse take is muted.
- Under the end card the song goes on with strings only: at 7.88 s it is joined, on the beat, to its own bar from 3.87 to 5.78 s, so no new sung line starts and is cut off.
- **To clear before posting:** this is a well-known recording under copyright. A business account needs a licence for it, or the same song added from the app's own music library if it is offered to business accounts there. Otherwise swap it for a calm, sweet strings track of the same speed.

## Rebuild

`assets/clips/r1_take1.mp4` (the Muse job above) and `assets/audio/ref.wav` (the sound of the original reel, 48 kHz stereo) have to be in place. Then:

```
python3 tools/reel.py campaigns/havent-told-her
```
