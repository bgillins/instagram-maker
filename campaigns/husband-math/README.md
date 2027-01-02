# Husband math: polishing kits

Based on #064: https://www.instagram.com/reel/DgYPnEdTgnc/ (one locked time-lapse, 9.8 s: a couple puts trim on a wall at night while the text does "husband math")

**Idea.** A husband tries to rub one scratch out of a marble island at night. The phone stands on a shelf and films it as a time-lapse: one polishing kit after another turns up on the stone, his wife watches with her arms folded, and the dull patch only gets bigger. The text does the "husband math", with kits and months in place of the dollars of the original, because we never show prices.

Finished reel: `out/husband-math.mp4`, 12.07 s (9.77 s + 2.3 s end card), 1080x1920, 30 fps, -14 LUFS.

## Timeline

The camera never moves, as in the original. The original is one take. Ours jumps between the best moments of two takes that share the same picture to the pixel, which reads as a time-lapse. As in the original, most of the movement is in the first half, and the last seconds are nearly still, so there is time to read.

| Time (s) | Picture | Where it comes from | On-screen text | Sound |
|---|---|---|---|---|
| 0.00-1.83 | One open kit. He rubs, pours from a small bottle, wipes. She looks up at the ceiling | Round 2, 0.0-4.3 s (1.9x to 2.5x) | husband math: / why pay someone / to fix one scratch / when I can buy 5 polishing kits / and take 2 months / to make it worse? (first frame to last, no animation) | Original song from its first frame: slow drums and synth |
| 1.83-2.33 | Two kits, he rubs on | Round 1, 3.3-4.55 s at 2.5x | same | same |
| 2.33-4.20 | He walks in with the next kit, opens it, crouches to look along the stone, wipes | Round 2, 4.36-8.15 s (1.25x to 2.5x) | same | the singer comes in at 3.46 |
| 4.20-6.20 | The patch is bigger. He fetches another kit, stands with his hands on his hips, rubs again | Round 2, 8.27-11.95 s (1.25x to 2.5x) | same | chorus line |
| 6.20-7.03 | Kit four, then kit five right in front of her | Round 1, 5.92-7.45 s at 1.9x | same | same |
| 7.03-8.00 | He rubs faster | Round 1, 7.5-8.35 and 9.75-11.3 s at 2.5x | same | the line ends at 8.04 |
| 8.00-9.77 | He stops and scratches the back of his head over the big dull patch. She has not unfolded her arms | Round 1, 11.4-12.0 and 8.45-9.6 s at normal speed | same | only the music |
| 9.77-12.07 | End card (logo, what we do, phone, license) | tools/reel.py | End card | music goes on, no voice (see Sound) |

**Text look.** As in the original: lower case, medium condensed, white with a tight dark shadow down to the right, no outline, six centred lines. The closest open font is Sofia Sans Extra Condensed, weight 500, made 12.7 % wider (SIL Open Font License 1.1). It is not in `tools/fonts`, so it is embedded in `spec.json`. Size 77 px, 236-740 px from the top. The original has its text in the middle of the picture, over an empty wall. Ours sits higher, on the empty ceiling, because the heads are in the middle.

## Repairs in the edit (no credits, in the `grade` lines of `spec.json`)

- Both takes were darker than the original, so they are brightened to about its level, each with its own curve so that they match.
- Two of the four ceiling lamps would have shone through the letters. They are painted out of the plain ceiling (`delogo`). The two lamps below the text stay.
- The same line converts the colours from bt.601 (how Muse files are tagged) to bt.709 (how the builder tags its file).
- Left out on purpose: round 1, 2.85-3.25 s and 4.6-4.85 s, where he leaps off the floor.

## Real clips and lifted parts

No real job footage and no picture from the original, only its sound. The kitchen, the people and the stone are generated, so the patch must never be shown as a real job. Neither of the two is Robert.

## Generation

28 credits in all: two rounds of stills (4) and two rounds of Muse Video 2 (24).

| Step | Model, length, takes | Attached | Job | Credits | Used |
|---|---|---|---|---|---|
| Still 1a | Seedream 5.5 (picked by "auto"), 9:16 | none | `77501aac-391f-4e86-b9f0-8cecbc23da65` | 1 | No: odd camera position on top of the cabinet |
| Still 1b | same | none | `684f91c3-be6d-48c9-8148-02fe2f3208b2` | 1 | **Yes**, the start of the night: room, camera, couple |
| Still 2a | Seedream 5.5, edit | still 1b | `23c000f2-169a-45d2-a9a9-73877c56c4c5` | 1 | **Yes**, the end of the night: five kits, bigger patch |
| Still 2b | same | still 1b | `5a1deeb8-957f-4be1-89b0-2a94ad872c85` | 1 | No: it looks like six kits |
| Muse, round 1 | `muse_video_2_0`, 9:16, 12 s, 1 take | still 1b (@Image1), still 2a (@Image2) | `0d3b5d12-de30-4ba8-bb80-ca29fb86d230` | 12 | **Partly.** Five kits and a growing patch, but he leaps off the floor twice and she hardly moves. Used for kits two, four and five and for the ending |
| Muse, round 2 | `muse_video_2_0`, 9:16, 12 s, 1 take | the same two | `9d6465c3-3c79-4d62-ad0c-301b5858a78e` | 12 | **Yes**, the main part. Changed for this round: the words "snaps", "hops" and "jumps" are gone, a paragraph keeps his feet on the floor, he fetches the kits from outside the picture, and she keeps shifting |

(The stills are counted at 1 credit each, the price other campaigns logged.)

### Still 1, prompt

```
One frame of a real phone time-lapse of a do-it-yourself evening at home, filmed late at night in an ordinary modern American family kitchen. An honest, slightly noisy phone picture, nothing staged or graded.

CAMERA: the phone was left standing on top of a tall cabinet at the end of the room, a little above head height, and looks straight ahead and level across the whole kitchen. Wide, upright, symmetrical and calm, like a security camera, natural proportions.

FRAME, very important: the whole upper half of the picture is only empty: a plain flat ceiling in warm taupe shadow with three small glowing round recessed downlights, and below it a bare plain beige wall with soft cones of light on it. No cupboards, no hanging lamps, no shelves in the upper half. The heads of the two people are just below the middle of the picture, never higher. They are small in the frame, about four metres away. The lower half holds the kitchen island, the people and a few floorboards.

THE ISLAND: a long kitchen island with a thick polished white marble top with soft grey veins lies across the picture from left to right, seen from its long side and a little from above, so the whole top can be seen as a pale shining strip that mirrors the downlights. Its front is plain dark walnut wood. Behind it a low counter with a switched-off oven and a dark window.

THE MAN stands at the left end of the island, seen from the side, turned to the right, his whole body visible down to the floor. He is about forty, sturdy, clean-shaven, with thick dark hair, a faded olive-green T-shirt, grey shorts and white socks without shoes. He is bent low over the marble and rubs it hard with a small round white pad under both hands, very concentrated. Right in front of his hands the shine of the marble is gone: a cloudy, dull, matt patch the size of a dinner plate, while the stone around it still shines.

THE WOMAN, his wife, stands at the far right end of the island behind it, about forty, brown hair in a ponytail, a loose cream sweater, her arms folded, her weight on one hip. She looks at the dull patch with a tired, flat face.

ON THE MARBLE next to the man lies one single open polishing kit: a plain white cardboard box without any print, with its lid open, two small plain white bottles and two round felt pads beside it. The rest of the marble is empty.

LIGHT: only the recessed downlights, dim and warm, brownish grey shadows, black night behind the window. Everything is sharp and still. No text, no letters, no logos, no labels, no clock, no screens, no phone interface. Exactly two people, each with two arms and five fingers on each hand.
```

### Still 2, prompt (edit of still 1b)

```
Edit this photo. Keep the camera position, the framing, the room, the ceiling lights, the window, the kitchen island, the man and the woman, their faces, their clothes, their size and the place where they stand exactly as they are. It is the same night, some hours later, seen by the same phone that has not moved. Change only these things.

1. Instead of one open polishing kit there are now five of them: five plain white cardboard boxes with open lids in a loose, untidy row along the back edge of the marble top, from the man all the way to the woman, with small plain white bottles, round white felt pads and a few crumpled white cloths strewn between them. Nothing carries any print, letters, logos or labels.

2. The dull patch on the marble in front of the man has grown from the size of a plate to the size of a large tray: a cloudy, matt, greyish area with faint circular swirl marks, without any reflection, while the rest of the marble still shines. The stone is not broken, not cracked, not burnt and not dirty, only dull.

3. The man has straightened up a little. He rests one hand with the round white pad on the stone and scratches the back of his head with the other hand, looking down at the patch, puzzled. The woman still stands with her arms folded and looks at the patch with the same tired, flat face.

Everything else stays identical: the same dim warm night light, the same dark window, the same wooden cabinet fronts, the same floor. Exactly two people, each with two arms and five fingers on each hand. No text anywhere.
```

### Muse round 1, prompt

```
A single continuous shot of 12 seconds with no cuts, filmed by a phone that was left standing on a high shelf and never moves: a real time-lapse of one long do-it-yourself night in a family kitchen, hours squeezed into seconds, in which a husband tries to rub one small scratch out of a marble island with one polishing kit after another, while his wife stands at the far end with her arms folded and watches the shiny stone slowly go dull.

THE ATTACHED IMAGES: @Image1 shows the exact camera position, framing, room, light and people at the beginning of the night. @Image2 shows the same camera position, the same room and the same two people at the end of the night. The film starts in the situation of @Image1 and arrives in the situation of @Image2. The framing of both pictures is the framing of every frame: the empty ceiling with its four small round lights fills the upper half, the island and the people fill the lower half, both heads just below the middle of the picture.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no clock, no timecode, no phone interface, from first frame to last.

TIME-LAPSE is what this picture is. The phone recorded one picture every second and plays them back at normal speed, so everything that moves, moves very fast and in small quick jumps, many times faster than life. His arms flicker over the stone, his shoulders pump, his body snaps from one pose to the next within a few frames, her weight hops from one hip to the other. Nobody ever moves at ordinary human speed. Everything that does not move stays perfectly solid and sharp and does not shift by a single pixel from the first frame to the last: the ceiling, the lights, the window, the cabinets, the edge of the island. The two people stay solid as well: no ghosts, no transparent doubles, no melting, no smears left behind.

THE LOOK: an ordinary present-day phone video of a dim kitchen at night. Nothing is staged, graded or lit for a camera. Honest exposure, a little noise in the shadows, true household colours. The comedy is played completely straight.

LIGHT: only the four small recessed ceiling lights, warm and dim, with soft cones on the beige wall and small round reflections in the polished marble. Black night behind the window. The light comes from above and beyond him and catches the top of his hair, his cheekbone, his forearms and the back of his hands, while the side of his face nearest us stays a little darker and warm. The light stays steady for the whole night.

COLOUR: taupe ceiling, beige wall, dark walnut wood, pale grey-white marble, his faded olive T-shirt, her cream sweater.

LENS AND CAMERA: a phone's normal main lens, a little above head height, looking straight ahead. Locked. No pan, no zoom, no shake, no drift, no refocusing.

SPEECH: none. Nobody speaks.

EYES: he looks only at the stone and at his own hands. She looks at the dull patch and now and then at him. Nobody ever looks into the lens.

ACTING: what causes it: one small scratch, and the idea that he can do this himself. How he hides his doubts: he rubs harder. The moment control slips: he stops, scratches the back of his head, and for one second he sees that it is getting worse. Then he bends down and rubs even faster. He is likeable, stubborn and hopeful. She is not angry, only tired: she has seen this kind of night before. Small, dry and real, no mugging.

HE is the man of @Image1 and @Image2: take his face, hair, build and clothes. About forty, sturdy, thick dark hair, a faded olive-green T-shirt, grey shorts, white socks without shoes. He stays at the left end of the island the whole time, always seen from the side, and never walks away. In his hands there is always one round white pad.

SHE is the woman of @Image1 and @Image2: take her face, hair and clothes. About forty, brown hair in a ponytail, a loose cream sweater. She stays at the right end behind the island the whole time and her arms stay folded from the first frame to the last.

THE PLACE is exactly the kitchen of @Image1: the long island with the thick polished marble top and dark walnut front, the beige wall, the dark window on the right, the low counter behind.

WHAT CHANGES DURING THE NIGHT: at first one open polishing kit stands on the marble, a plain white cardboard box with two small white bottles. Then there are two, three, four, five open boxes, in an untidy row along the back edge of the marble, from him toward her, with pads, small bottles and crumpled white cloths between them. In a time-lapse a new box is simply there from one blink to the next, standing solid on the stone, and from then on it never moves again. And the dull patch in front of him grows: first as big as a plate, at the end as big as a large tray, a cloudy matt area with faint round swirls that no longer mirrors the lights. The rest of the marble keeps its shine. Nothing is cracked, burnt or broken, it is only dull.

THE TAKE, in one piece, always in time-lapse speed:
0-3 s. One open box. He is bent low over the marble with both hands on the round pad and rubs in frantic little circles, his shoulders pumping, shifting his feet. She stands with her arms folded.
3-5 s. He snaps upright, looks at the stone with his head tilted, and bends down again. A second open box stands beside the first. He rubs with the other hand.
5-8 s. He rubs from one side, then from the other, then leaning on it with his whole weight. A third box is there, then a fourth, each one nearer to her. The patch is wider and cloudier. She hops from one hip to the other.
8-10 s. A fifth box is there, right in front of her. He stops, one hand on the pad, the other hand scratching the back of his head, looking down at the big dull patch. She slowly shakes her head.
10-12 s. He bends down once more and goes on rubbing, faster than ever. She has not unfolded her arms. The take ends there and nothing is solved.

RULES. Only quiet live sound without music: the hum of the fridge and a fast soft scrubbing. No narration, no voices. The boxes, the bottles and the pads are plain white and carry no print, no letters and no labels, and nothing in the room carries readable words. Hands have five fingers. Nothing falls, nothing breaks, nothing is thrown, there is no machine and no dust. One man, one woman, no one else, no children, no pets. Solid objects stay where they stand. Nobody looks into the lens. One unbroken take from a camera that never moves.
```

### Muse round 2, prompt

```
A single continuous shot of 12 seconds with no cuts, filmed by a phone that was left standing on a high shelf and never moves: a real time-lapse of one long do-it-yourself night in a family kitchen, in which a husband cannot stop working on one dull spot in a marble island. He rubs, pours, wipes, bends down to check, fetches yet another polishing kit from outside the picture and starts all over again, while his wife stands at the far end with her arms folded and cannot believe it.

THE ATTACHED IMAGES: @Image1 shows the exact camera position, framing, room, light and people at the beginning of the night. The film starts in the situation of @Image1, with one single open box on the marble. @Image2 shows the same camera position, room and people much later that night and is only here to show what the further boxes look like and where on the marble they stand; the film never gets as far as five boxes, it ends with three. The framing of both pictures is the framing of every frame: the empty ceiling with its four small round lights fills the upper half, the island and the people fill the lower half, both heads just below the middle of the picture.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no clock, no timecode, no phone interface, from first frame to last.

TIME-LAPSE is what this picture is. The phone recorded all evening and the film is played back about six times faster than life. Ten minutes pass in every second. So everything he does is over in a blink: a walk out of the picture and back takes half a second, pouring from a bottle takes a quarter of a second, his hands on the stone are a quick blur of circles. He never keeps one pose for longer than half a second and never pauses. His body has real weight all the time: he walks and stands on both feet like any grown man, only played back much faster. Everything that does not move stays perfectly solid and sharp and does not shift by a single pixel from the first frame to the last: the ceiling, the lights, the window, the cabinets, the edge of the island. The two people stay solid as well: no ghosts, no transparent doubles, no melting, no smears left behind.

HIS FEET, very important: both white socks are always on the floorboards, flat, with their shadow right under them. When he straightens up, his feet stay where they are and only his back comes up. He does not leap, he does not rise on his toes, there is never a gap between his socks and the floor.

THE LOOK: an ordinary present-day phone video of a dim kitchen at night. Nothing is staged, graded or lit for a camera. Honest exposure, a little noise in the shadows, true household colours. The comedy is played completely straight.

LIGHT: only the four small recessed ceiling lights, warm and dim, with soft cones on the beige wall and small round reflections in the polished marble. Black night behind the window. The light comes from above and beyond him and catches the top of his hair, his cheekbone, his forearms and the back of his hands, while the side of his face nearest us stays a little darker and warm. The light stays steady for the whole night.

COLOUR: taupe ceiling, beige wall, dark walnut wood, pale grey-white marble, his faded olive T-shirt, her cream sweater.

LENS AND CAMERA: a phone's normal main lens, a little above head height, looking straight ahead. Locked. No pan, no zoom, no shake, no drift, no refocusing.

SPEECH: none. Nobody speaks.

EYES: he looks only at the stone, at his own hands and at the box he carries. She looks at the dull patch, at him, once up at the ceiling. Nobody ever looks into the lens.

ACTING: what causes it: one small scratch, and the idea that he can do this himself. How he hides his doubts: he gets busier. The moment control slips: for a blink he stands with both hands on his hips and looks at the patch, and it is bigger than before. Then he bends down and goes on. He is likeable, stubborn and hopeful. She is not angry, only tired. Small, dry and real, no mugging.

HE is the man of @Image1: take his face, hair, build and clothes. About forty, sturdy, thick dark hair, a faded olive-green T-shirt, grey shorts, white socks without shoes. His place is at the left end of the island, seen from the side. Twice he walks out of the picture on the left and is back at once with a new box under his arm.

SHE is the woman of @Image1: take her face, hair and clothes. About forty, brown hair in a ponytail, a loose cream sweater. She stays at the right end behind the island the whole time and her arms stay folded from the first frame to the last. But in this speed she is never quite still: her weight is on the left leg, then on the right leg, her head tilts, she leans back against the counter behind her and comes forward again, she looks up at the ceiling and down at the patch again.

THE PLACE is exactly the kitchen of @Image1: the long island with the thick polished marble top and dark walnut front, the beige wall, the dark window on the right, the low counter behind.

WHAT CHANGES DURING THE NIGHT: at first one open polishing kit stands on the marble, a plain white cardboard box with two small white bottles. He adds a second box and later a third, each one put down at the back edge of the marble, a little further toward her, and a box that stands there never moves again. The dull patch in front of him grows from the size of a plate to twice that width: a cloudy matt area with faint round swirls that no longer mirrors the lights. The rest of the marble keeps its shine. Nothing is cracked, burnt or broken, it is only dull.

THE TAKE, in one piece, always in time-lapse speed:
0-2 s. One open box. He is bent over the marble with both hands on the round white pad and rubs in wide fast circles, his shoulders working, his weight going from one leg to the other.
2-4 s. He takes a small white bottle, pours a little on the stone, puts it back, rubs again with the other hand, wipes the spot with a white cloth.
4-5 s. He walks out of the picture on the left and is back at once with a second white box under his arm, puts it on the marble beside the first one and folds its lid open.
5-8 s. He bends his knees until his eyes are level with the marble and looks along the stone against the light, straightens up, rubs, wipes, looks along it again, rubs with his whole weight.
8-9 s. He walks out on the left and is back at once with a third white box, puts it down beside the second one and folds its lid open.
9-12 s. He rubs in wide fast circles, steps back, stands for a blink with both hands on his hips and looks at the bigger patch, steps in again and rubs faster than before. The take ends while he is rubbing and nothing is solved.

RULES. Only quiet live sound without music: the hum of the fridge and a fast soft scrubbing. No narration, no voices. The boxes, the bottles and the pads are plain white and carry no print, no letters and no labels, and nothing in the room carries readable words. Hands have five fingers, and each person has two arms and two legs. Nothing falls, nothing breaks, nothing is thrown, there is no machine and no dust. One man, one woman, no one else, no children, no pets. Solid objects stay where they stand. Nobody looks into the lens. One unbroken take from a camera that never moves.
```

## Sound

- The sound of the original reel, from its first frame: the intro and one chorus line of Phil Collins, "In the Air Tonight". The sound of both Muse takes is muted.
- Under the end card the music goes on without a voice: at 9.61 s and at 10.26 s it is joined, on the beat, to earlier bars of the same intro (from 2.02 s and from 0.14 s).
- **To clear before posting:** this is a very famous recording under copyright. A business account needs a licence for it, or the same song added from the app's own music library if it is offered to business accounts there. Otherwise swap it for a slow, dark drum-machine track.

## Rebuild

`assets/clips/r1_take1.mp4` and `assets/clips/r2_take1.mp4` (the two Muse jobs above) and `assets/audio/ref.wav` (the sound of the original reel, 48 kHz stereo) have to be in place. Then:

```
python3 tools/reel.py campaigns/husband-math
```
