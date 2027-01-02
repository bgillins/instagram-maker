# A horror film where nobody uses a coaster

Based on #156: https://www.instagram.com/reel/DdjgFwCgTwP/ (one locked phone shot, 6.9 s, film title over a woman who backs away from white paint patches)

**Idea.** The original announces a tiny home-owner problem like a horror film: film-title lettering, a droning song, and a woman who takes it dead seriously. Ours keeps the title card, the sound and the slow retreat, and swaps the paint for white marble: she wanders up with a spoon in her mouth, finds used glasses standing straight on the stone with pale rings in front of them, looks up in dread, and backs away until she hits the fridge.

Finished reel: `out/horror-no-coaster.mp4`, 8.7 s (6.9 s + end card), 1080x1920, 24 fps (the Muse take is 24 fps).

## Timeline

One shot, no cuts, camera locked off, like the original.

| Time (s) | Picture | Where it comes from | On-screen text | Sound |
|---|---|---|---|---|
| 0.0-0.7 | She steps up to the island, spoon in her mouth. Four used glasses on the bare marble, six pale rings in front of them | Muse round 1, take 1, from 0.42 s, retouched | A HORROR FILM WHERE YOU HAVE / WHITE MARBLE AND NOBODY / USES A COASTER (first frame to last, no animation) | Original: dark drone |
| 0.7-2.3 | She leans over the glasses and looks down at them | same take | same | The woman's line starts at 1.54 |
| 2.3-3.3 | Her eyes come up, full of dread | same take | same | The line goes on to 4.36 |
| 3.3-6.2 | She straightens up and backs away | same take | same | The heavy drone hits at 4.4, while she is backing away, as in the original |
| 6.2-6.9 | Flat against the fridge, staring at the counter | same take, to 7.33 s | same | Drone, stops dead at 6.92 |
| 6.9-8.7 | End card (logo, what we do, phone, license) | tools/reel.py | End card | The last drone rings out (`tail.wav`) |

Title: Aboreto (SIL Open Font License), the typeface of the original, 44 px, warm cream #F7EBD0 with a faint glow. It sits on the wall above her head, so it never touches her face. In the original it sits at 34-40 % of the height; here that is where her face is.

## Real clips and lifted parts

No real job footage and no picture from the original. Only its sound is lifted. The kitchen, the marble and the rings are generated and drawn, so this reel must never be shown as a real job.

## Generation

Muse Video 2 (`muse_video_2_0`), 9:16, 8 s, 720p, two takes a round, no references attached. 32 credits in all.

| Round | Job | Credits | Used |
|---|---|---|---|
| 1, take 1 | `1779fec8-7924-4036-8c79-f8cb51164f80` | 8 | **Yes**, 0.42-7.33 s, after the retouch below. By far the best acting: a readable, frightened face and a clean walk backwards |
| 1, take 2 | `db49a3e7-0fd7-4528-8ea7-fcc4de015c34` | 8 | No: the spoon hangs in her mouth without a hand for half a second |
| 2, take 1 | `c0d559f9-9eab-4ed7-bd5e-5ad51a462d81` | 8 | No: the marks came out as tan stains, and her head is too high for the title |
| 2, take 2 | `50c3008d-4405-4947-9672-a43a524cc1a7` | 8 | No: eyes down the whole time, so she looks asleep; rings too faint |

### Retouch (`retouch.py`, no credits)

Round 1, take 1 had two faults, and the camera does not move by a tenth of a pixel, so both could be fixed on a still and laid over the clip:

1. The rings were thick, painted-looking and also lay round the feet of the glasses, where they read as coasters. They are taken out of the stone, and six etch rings, the size a glass leaves, are put on the open marble instead. They are the same marble, only a little lighter and duller: 14 % lighter at the strongest point, never white, no glow, and the veins run on through them. The line is uneven, from 1 to 3 px wide in the 720 px clip (1.5 to 5 px in the finished picture), hard on the inside and soft on the outside. Two rings are open, and two have a faint dull skin inside. They can still be read in a picture 270 px wide.
2. Between 1.9 and 4.1 s the spoon turned into a fork. It now has the same round bowl from start to finish.

## Sound

The original reel's own sound, 0-6.92 s, unchanged. By its words it is the song "House" by Charli xcx with John Cale. `tail.wav` is made from its last second and only plays under the end card.

**Clear before posting:** the song is a commercial release. It needs a licence for a business account, or the same audio attached inside Instagram if the account is allowed to use it.

## Rebuild

1. Put the original's sound at `assets/audio/ref.wav` (48 kHz stereo) and Muse round 1, take 1 at `assets/clips/horror-r1-take1.mp4`.
2. `python3 campaigns/horror-no-coaster/retouch.py` (numpy, opencv-python, ffmpeg)
3. `python3 campaigns/horror-no-coaster/build_extras.py` (numpy; makes `tail.wav`. The title font is already inside `spec.json`)
4. `python3 tools/reel.py campaigns/horror-no-coaster`

## Prompt, round 1 (take 1 used)

```
A single continuous shot of 8 seconds with no cuts, one unbroken take, filmed on a phone that stands locked off on a small tripod in an ordinary family kitchen in the early evening: a woman in her pyjama trousers wanders up to her white marble island with a spoon in her mouth, finds used glasses standing straight on the bare stone with pale rings all around them, freezes, and then backs away from the counter, very slowly, without taking her eyes off it, until her back touches the fridge.

NO ON-SCREEN TEXT: no captions, no titles, no subtitles, no watermarks, no phone interface, from first frame to last.

THE LOOK: an honest, present-day home video from a good phone. Nothing is staged, graded or lit for a camera. True household colours, clean exposure, everything sharp from the marble in front to the wall behind, skin with pores and faint lines, a trace of noise in the shadows. It is played completely straight, as if a counter top were the monster in a film. The comedy is only in how seriously she takes it.

THE PICTURE, the same in every frame. The upper third is nothing but a plain taupe wall in soft evening shade, calm and empty. The woman is in the middle of the height, her head always below that empty upper third. The lower right half of the picture is the marble island: we look down onto its top at an angle, so the whole white surface lies open to us, and the glasses and the rings are large and clear in the foreground. The tall steel fridge stands at the far left edge. Between the fridge and the island there are about two metres of open floor.

LIGHT: only what is really in the room. The last soft daylight comes through a wide window beyond the right edge and lies flat across the stone toward us. Two warm recessed ceiling lights fill the rest. The daylight comes across from beyond the island and catches her forehead, the bridge of her nose, the spoon and the front of her sweatshirt, while the side of her nearest us stays a little darker and warm. Her face can always be read. The light stays steady.

COLOUR: warm taupe wall, white cabinets, brushed steel, cool grey-white stone, one faded brick-red sweatshirt, and the deep red of a little wine in a glass. Warm and ordinary.

LENS AND CAMERA: a phone on a tripod at a standing person's eye height, a little more than two metres from her, tipped slightly down, its normal lens with natural proportions, no stretching at the edges. The camera is dead still for all 8 seconds: no pan, no tilt, no zoom, no shake, no refocusing. The framing of the first frame and of the last frame is identical.

THE STONE IS THE OTHER CHARACTER. A thick slab of polished white marble with soft grey clouds and thin grey veins. In this evening light it reads as a pale cool grey. Four used glasses stand directly on the bare stone, well apart from each other: a stemmed wine glass with a finger of red wine left in it, a tall glass with the last of some orange juice, and two plain water tumblers, half full. Around and between them are the marks that glasses have left: six bare rings, complete circles exactly as wide as a glass, two of them overlapping, with nothing standing on them. Each ring is a flat chalk-white line as thick as a pencil, dull where the stone around it shines, clearly brighter than the grey marble and easy to see from across the room. They are dry marks in the stone itself. They are there from the first frame and they never move, grow or fade. No coasters, no tray, no cloth, nothing else on the island.

EYES: on the stone, always. First from glass to ring to glass, then fixed on the nearest ring, just right of the middle of the picture. Her eyes stay on it all the way back to the fridge and until the last frame. She never looks at us.

ACTING: dead serious and very small. What causes it: this white marble is her pride, and while she was out of the room somebody put wet glasses on it. How she hides it: she does not gasp, she does not frown, she only stops chewing. The moment control slips: her breath stops, her eyelids lift by a millimetre, and her foot moves back before the rest of her does. No open mouth, no bulging eyes, no hands to the face, no mugging.

THE WOMAN: an ordinary woman in her early forties, average build, a friendly, slightly tired face, no make-up, light brown hair tied up in a loose messy bun with a few strands at the neck. She is dressed for an evening at home: an oversized faded brick-red crew-neck sweatshirt, plain, without any print, loose grey and cream checked pyjama trousers, thick oatmeal socks, no shoes. No jewellery. In her right hand one plain steel dessert spoon, its bowl in her mouth, as if she had just been at the ice cream. Her other hand rests on her hip. We see her from the side, facing right.

THE PLACE: a lived-in, well kept suburban kitchen. A tall brushed steel fridge at the left edge, its doors bare, set into white shaker cabinets. A plain taupe wall with nothing on it. Large pale floor tiles. In front of us on the right the end of the island, a soft grey painted base under the thick marble top.

THE TAKE, in one piece:
0-2 s. She is already walking on the open floor in the middle of the picture, in profile, facing right, relaxed, the spoon in her mouth, one hand on her hip. Two easy steps bring her to the end of the island. Her eyes drop to the stone.
2-4 s. She bends forward a little from the waist over the end of the island and looks closely at the nearest ring. Then she stops. The spoon stays where it is. For one full second nothing in the picture moves.
4-7 s. She backs away. Her face, her chest and her toes keep pointing at the island the whole way. She does not turn round and we never see her back. She straightens up slowly and takes four small, slow, careful steps backwards in her socks, toward the left, each heel feeling for the floor behind her, as if the counter might notice her. The spoon stays in her mouth and her hand stays on her hip.
7-8 s. Her shoulder blades touch the fridge at the left edge. She stands flat against it, perfectly still, staring across the empty floor at the glasses. The take ends there.

RULES. Only live sound, as the phone records it, without music: the hum of the fridge, soft socks on tile, a far-off evening street. Nobody speaks and she makes no sound. She is the only person, and nobody else enters. She touches nothing on the island, and the glasses stand still. One spoon, one woman, two hands with five fingers each. The fridge doors, the wall and the sweatshirt are plain: no magnets, no pictures, no words anywhere. One unbroken take with no cuts, and the camera never moves.
```

## Prompt, round 2 (not used)

Changed after round 1: eyes kept down on the stone, natural etched rings on free stone away from the glasses, a wooden spoon.

```
A single continuous shot of 8 seconds with no cuts, one unbroken take, filmed on a phone that stands locked off on a small tripod in an ordinary family kitchen in the early evening: a woman in her pyjama trousers wanders up to her white marble island with a wooden spoon at her lips, finds used glasses standing straight on the bare stone and pale rings left all over it, freezes, and then backs away from the counter, very slowly, staring down at it the whole time, until her back touches the fridge.

NO ON-SCREEN TEXT: no captions, no titles, no subtitles, no watermarks, no phone interface, from first frame to last.

THE LOOK: an honest, present-day home video from a good phone. Nothing is staged, graded or lit for a camera. True household colours, clean bright exposure, everything sharp from the marble in front to the wall behind, skin with pores and faint lines, a trace of noise in the shadows. It is played completely straight, as if a counter top were the monster in a film. The comedy is only in how seriously she takes it.

THE PICTURE, the same in every frame. The top quarter is nothing but a plain taupe wall, calm and empty, and her head always stays below it. The marble island comes toward us from the middle of the picture and fills the lower right half: we look down onto its top at an angle, so the whole white surface lies open to us. The stretch of stone nearest to us is bare, and there the rings are, large and clear. The woman stands at the far end of the island. The tall steel fridge stands at the far left edge. Between the fridge and the island there are about two metres of open floor.

LIGHT: only what is really in the room. The last soft daylight comes through a wide window beyond the right edge and lies flat across the stone toward us. Two warm recessed ceiling lights fill the rest. The daylight comes across from beyond the island and catches her forehead, the bridge of her nose, the spoon and the front of her sweatshirt, while the side of her nearest us stays a little darker and warm. Her face can always be read. The light stays steady.

COLOUR: warm taupe wall, white cabinets, brushed steel, cool grey-white stone, one faded brick-red sweatshirt, and the deep red of a little wine in a glass. Warm and ordinary.

LENS AND CAMERA: a phone on a tripod at a standing person's eye height, a little more than two metres from her, tipped slightly down, its normal lens with natural proportions, no stretching at the edges. The camera is dead still for all 8 seconds: no pan, no tilt, no zoom, no shake, no refocusing. The framing of the first frame and of the last frame is identical.

THE STONE IS THE OTHER CHARACTER. A thick slab of polished white marble with soft grey clouds and thin grey veins. In this evening light it reads as a pale cool grey with a soft sheen. At her end of the island four used glasses stand directly on the clean bare stone, glass on marble, with nothing at all under them and nothing round their feet: a stemmed wine glass with a finger of red wine left in it, a tall glass with the last of some orange juice, and two plain water tumblers, half full. On the open stone in front of them, nearest to us, are the marks of the glasses that stood there before: five empty rings, each as wide as the foot of a glass, two of them overlapping. They are what a wet glass leaves when it has eaten into the polish: pale, milky, dull marks in the stone itself, cloudy and a little uneven, thin on one side and thicker on the other, one of them not quite closed. They are not painted and not drawn. They are clearly paler than the grey marble and can be seen from across the room. They are there from the first frame and they never move, grow or fade. No coasters, no tray, no cloth, nothing else on the island.

HER EYES ARE DOWN ON THE STONE, the most important thing about her. From the moment she reaches the island her chin is tucked and she looks down at the marble right under her face. While she bends over it we see her lowered lids and her lashes. While she walks backwards her chin stays low and her eyes stay down on the glasses and the rings, staring at the counter top from under her brow. At the fridge she is still staring down across the gap at the same spot. Her eyes never rise to the level of the room, never go to the window or the wall, and never come near the lens.

ACTING: dead serious and very small. What causes it: this white marble is her pride, and while she was out of the room somebody put wet glasses on it. How she hides it: she does not gasp, she does not frown, she only goes still. The moment control slips: her breath stops, her eyebrows lift by a few millimetres, and her foot moves back before the rest of her does. No open mouth, no bulging eyes, no hands to the face, no mugging.

THE WOMAN: an ordinary woman in her early forties, average build, a friendly, slightly tired face, no make-up, light brown hair tied up in a loose messy bun with a few strands at the neck. She is dressed for an evening at home: an oversized faded brick-red crew-neck sweatshirt, plain, without any print, loose grey and cream checked pyjama trousers, thick oatmeal socks, no shoes. No jewellery. In her right hand she holds one plain wooden cooking spoon upright by its handle, pale beech wood, its round end resting against her closed lips, as if she had just tasted a sauce. It is the same wooden spoon in every frame and it never leaves her lips or her hand. Her other hand rests on her hip.

THE PLACE: a lived-in, well kept suburban kitchen. A tall brushed steel fridge at the left edge, its doors bare, set into white shaker cabinets. A plain taupe wall with nothing on it. Large pale floor tiles. The island has a soft grey painted base under the thick marble top.

THE TAKE, in one piece:
0-1 s. She is already walking on the open floor, facing right, relaxed, the spoon at her lips, one hand on her hip. Two easy steps bring her to the far end of the island, and she turns to it, so that she faces us across the stone. Her eyes drop to the marble.
1-3 s. She bends forward from the waist over the glasses, chin down, and looks closely at the stone. Then she stops. The spoon stays where it is. For one full second nothing in the picture moves.
3-6 s. She backs away. She straightens up slowly, and with her face, her chest and her toes still pointing at the island she takes four small, slow, careful steps backwards in her socks, toward the left, each heel feeling for the floor behind her, as if the counter might notice her. She does not turn round and we never see her back. The spoon stays at her lips, her hand on her hip, her eyes down on the glasses.
6-8 s. Her shoulder blades touch the fridge at the left edge. She stands flat against it, perfectly still, chin low, still staring down across the empty floor at the glasses on the stone. The take ends there.

RULES. Only live sound, as the phone records it, without music: the hum of the fridge, soft socks on tile, a far-off evening street. Nobody speaks and she makes no sound. She is the only person, and nobody else enters. She touches nothing on the island, and the glasses stand still. One wooden spoon, one woman, two hands with five fingers each. The fridge doors, the wall and the sweatshirt are plain: no magnets, no pictures, no words anywhere. One unbroken take with no cuts, and the camera never moves.
```
