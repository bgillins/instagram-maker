# He's checking out the marble

Based on #077: https://www.instagram.com/reel/Da-iumgPaDy/ (two shots, 10.3 s: a husband in a cafe stares past the camera, his wife's caption suspects other women, then we see what he was really looking at)

**Idea.** The original turns a jealous caption into a work joke with one cut. Ours keeps both shots, the caption style, the cut and the song: Robert sips his coffee and cannot stop looking at something at the next table. His wife bets he is checking out other women. The cut shows the love of his life: a white marble cafe table full of cup rings, with a piece broken out of the edge.

Finished reel: `out/checking-out-the-marble.mp4`, 12.5 s (10.25 s + end card), 1080x1920, 24 fps (both Muse takes are 24 fps).

## Timeline

| Time (s) | Picture | Where it comes from | On-screen text | Sound |
|---|---|---|---|---|
| 0.0-2.2 | Robert at a small cafe table, the white mug in front of his mouth, his eyes locked on something to the right | Muse, shot 1, take 1, from 0.5 s | Stone guy's wife: / "I bet he's checking out / other women"... | Original: cafe murmur, the song very quiet behind it |
| 2.2-3.1 | He puts the mug down without looking at it | same take | same | same |
| 3.1-4.2 | He stares, presses his lips together and closes his eyes for a moment, as if in quiet pain | same take | same | same |
| 4.2-5.96 | Eyes open, back on the same spot, staring until the cut | same take, to 6.458 s | same | same |
| 5.96-10.25 | Over the rim of his mug: an empty round marble table, dull rings all over it, a large chip in the front edge, two squeezed lemon wedges. The camera creeps closer | Muse, shot 2, version C, 0-4.29 s | none, as in the original | The song comes in loud on the cut |
| 10.25-12.54 | End card (logo, what we do, phone, license) | tools/reel.py | End card | The song goes on: four beats of it once more, joined on the beat |

Caption: Montserrat 800, 60 px, white with a soft black halo, three centred lines, on from the first frame to the cut, no animation. Same letter width, line pitch and halo as the original. It sits on his shirt, under his chin, never on his face or cap.

## Real clips and lifted parts

No real job footage and no picture from the original. Only its sound is lifted. The cafe and the table are generated, so this reel must never be shown as a real job. Nothing in it is a before and after.

## Generation

Muse Video 2 (`muse_video_2_0`), 9:16, 720p, 24 fps. Reference stills: Higgsfield's automatic choice, which was `seedream_5_5`. 26 credits in all.

| Round | What | Job | Credits | Used |
|---|---|---|---|---|
| 1 | Shot 1, Robert, 7 s, take 1 | `abf88737-9e6f-457e-87f0-c424c40dc4cb` | 7 | **Yes**, 0.5-6.458 s. His face holds all the way through. The first three frames are skipped: the rim of the mug is still misshapen in them |
| 1 | Shot 1, Robert, 7 s, take 2 | `7c580997-3806-45a7-affb-cdf42cff87a7` | 0 | Failed on the server, no result |
| 1 | Table still A | `0e60b672-be2f-4c3e-9590-d40d4ce44c04` | 1 | Reference for version A and for still D |
| 1 | Table still B | `0799a446-4be8-4414-83b6-41ab3b45b665` | 1 | Reference for version B and for still D |
| 1 | Shot 2, version A, 5 s | `d0e7f589-9f00-4766-b820-21ee09b24f28` | 5 | No: some rings look wet instead of etched, and the push-in is so strong that the glass leaves the picture |
| 1 | Shot 2, version B, 5 s | `3db966e3-d9f6-4668-b830-82f742d068c1` | 5 | No: the wall came out dark brown, another cafe than shot 1, and the table is small in the picture |
| 2 | Table still C | `7ca1b640-76ce-4873-b852-58adb49244f8` | 1 | No: a few rings still look wet |
| 2 | Table still D | `abff1676-faf5-4c85-8eae-2cdc056b229a` | 1 | Reference for version C |
| 2 | Shot 2, version C, 5 s | `f91b70a6-f3d7-4c4e-94c9-fee9b0a3d76f` | 5 | **Yes**, 0-4.29 s. Dry, chalky rings, a chip you see at once, his own mug in the corner, a small push-in |

Attached: shot 1 has the Robert element and his character sheet (image job `596eced0-0268-47f9-86e2-8c956321f3e4`). Each table shot has one table still, as named above.

Shot 2 gets a light local sharpening (`unsharp=13:13:0.45`), so the rings also read on a small screen.

## Sound

The original reel's own sound, unchanged, 0-10.25 s: cafe murmur with a slow ballad far in the background, and the same song loud from the cut on. Under the end card a piece of it plays once more, from 7.836 s. The song repeats itself exactly every 2.354 s there, so the join is on the beat and cannot be heard.

**Clear before posting:** the song is a commercial ballad. Its title is not identified (the clip holds only the intro, no words). Look it up in the original reel's audio link, then license it for a business account, or attach the same audio inside Instagram if the account is allowed to use it.

## Rebuild

1. Put the original's sound at `assets/audio/original-reel-sound.wav` (48 kHz stereo), the Robert take at `assets/clips/robert-cafe-take-1.mp4` and the table take at `assets/clips/marble-table-C.mp4`.
2. `python3 tools/reel.py campaigns/checking-out-the-marble`

## Prompt, shot 1: Robert (take 1 used)

`muse_video_2_0`, 7 s, 9:16, 2 takes. Attached: character sheet `596eced0-0268-47f9-86e2-8c956321f3e4` as an image reference, and the Robert element inside the prompt.

```
A single continuous shot of 7 seconds with no cuts, one unbroken take, a real phone video filmed by a wife from her side of a small cafe table: her husband, a stone repair man in his work clothes, holds his coffee mug in front of his mouth and cannot stop staring at something at the next table, and she films him because she has noticed.

The attached image is a reference only. It is not a first frame and not a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

HIS FACE IS THE MOST IMPORTANT THING IN THE PICTURE. It is one solid, real, unchanging face from the first frame to the last: the same jaw, the same nose, the same mouth, the same square glasses sitting level on the same nose, in every movement. It never stretches, swells, melts or changes shape, also not while the mug passes in front of it. His head stays almost still for the whole shot: it turns no more than a few degrees and it never comes toward the lens. Only his hand, the mug, his eyelids and his lips move. His whole head, cap included, stays inside the picture in every single frame.

THE LOOK: an ordinary present-day home video shot on a good phone. Nothing is staged, graded or lit for a camera. Honest exposure, true household colours, crisp focus on his face, skin with pores, fine lines and light stubble, slight noise in the shadows. The comedy is played completely straight, like something that really happened before work on a weekday morning.

LIGHT: only what is really in the cafe. Soft morning daylight comes from a tall window on the right, outside the picture, on the side he is looking toward. It comes across his face from beyond him: the bridge of his nose, the rim of his glasses, his far cheekbone and the edge of the white mug are the brightest things, while the cheek nearest us stays a little darker and warm. The pale table top bounces light up under the peak of his cap, so his eyes can always be read behind the glasses. Two small warm pendant lamps glow far behind him, out of focus. The light stays steady.

COLOUR: cream wall, pale worn wood, black metal chairs, his sand-tan shirt, one white mug. Warm and ordinary.

LENS AND CAMERA: a phone held upright, using its normal 50mm-equivalent lens with natural proportions, never the wide lens, no stretching at the edges. She sits opposite him with her elbows on the table, the phone at the height of his chin, about one and a half metres from his face. He sits upright in the middle of the picture and fills it from just above the top of his cap down to the table: a strip of background above the cap, his chin about one third of the way down the picture, his chest and forearms in the middle, the wooden table top across the bottom quarter. A small plain steel milk jug stands close to the lens in the lower right corner, large and soft. The phone breathes with her: a tiny slow drift, no zoom, no pan, no shaking.

EYES: from the first frame his eyes are locked on one thing outside the picture on the right, at the next table, two metres away from him and only slightly lower than his own eyes. They stay on it while he drinks, while he puts the mug down, and until the last frame. He never looks into the lens and never at the person filming.

ACTING: what causes it: something over there is painful for him to look at, and he cannot leave it alone. How he hides it: he drinks his coffee as if nothing were wrong. The moment control slips is tiny: when the mug is down his lips press together into a thin line, he closes his eyes for half a second as if in quiet pain, lets a breath out through his nose, and his eyes go straight back to it. Small, dry and real. His eyes stay their normal size behind the glasses. No smile, no flirting, no raised eyebrows, no bulging eyes, no gaping mouth, no mugging, no cartoon face.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>. His face is exactly the face in the large left-hand portrait of @Image1: copy it precisely. Take his face, hair, build and clothes, never the grey studio, the poses or the three-panel layout. He is in his fifties, with short hair at the sides, square black glasses, and a plain black baseball cap that stays on his head the whole time. A plain sand-tan crew-neck work T-shirt, dark charcoal canvas work pants, black leather work boots. Nothing is printed on the cap or the shirt. He is the only person we see.

THE PLACE: a small quiet neighbourhood cafe with nobody else in it. He sits at a small table with a worn pale wooden top, a plain cream-painted wall a few metres behind him. At the left edge a narrow piece of window shows only bright blurred daylight. Behind him an empty table with two black metal chairs and two small pendant lamps, all soft and out of focus. No signs, no menu board, no posters, no lettering anywhere. On our table there is one plain white ceramic mug without any print and one small steel milk jug, and nothing else.

THE TAKE, in one piece:
0-3 s. Already in progress. His head is turned a quarter to the right. He holds the white mug by its handle in the hand on the left side of the picture, the mug in front of his mouth, hiding his mouth and chin. He takes one slow sip without tipping his head back. Above the rim of the mug his eyes are fixed on the thing on the right.
3-4 s. In one slow, smooth movement he lowers the mug past his chest and sets it down on the wood in the lower left part of the picture. His eyes do not follow the mug. They stay on the thing on the right.
4-7 s. His hand rests around the mug on the table. His lips press into a thin line. He closes his eyes for half a second, breathes out through his nose, opens them again, and they are back on the same spot on the right. The smallest shake of his head, almost nothing. He keeps staring at it until the take ends.

RULES. Only live sound, as her phone records it, without music: a quiet cafe room, a spoon touching a cup far away, the mug meeting the wood with a soft knock. Nobody speaks and his lips never form words. One man in the picture and no one else, no other person in a reflection. There is one mug, the same plain white mug from start to finish. The mug, the jug and the table are solid and have real weight. Hands have five fingers. His cap and glasses stay on. Nothing in the room carries readable words. He never looks into the lens. One unbroken take with no cuts.
```

## Prompt, shot 2, version C (used)

`muse_video_2_0`, 5 s, 9:16, 1 take. Attached: table still D (`abff1676-faf5-4c85-8eae-2cdc056b229a`) as an image reference.

```
A single continuous shot of 5 seconds with no cuts, one unbroken take, a real phone video filmed by a man sitting at his own table in a small quiet cafe: over the rim of his own coffee mug he looks across at the empty round marble table next to him, slowly and longingly, like a person one cannot stop looking at, and that table is in terrible shape, covered in old dull cup rings, with a big piece broken out of its edge.

The attached image is a reference only. It is not a first frame and not a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

THE LOOK: an ordinary present-day home video shot on a good phone. Nothing is staged, graded or lit for a camera. Honest, bright exposure, true household colours, crisp focus on the whole stone top from the broken edge at the front to the glass at the back, slight noise in the shadows.

LIGHT: only what is really in the cafe. Soft bright morning daylight comes from a tall window behind the table and glides low across the stone toward us. Wherever the polish is still alive the marble shines and mirrors the window in a long pale stripe. Wherever a cup ring has been eaten into the stone the shine is dead, and the ring stays pale, matt and chalky, also inside the reflection. As the phone creeps forward the pale stripe slides slowly over the stone and one dull ring after another shows up in it. Apart from that the light stays steady.

COLOUR: white marble with soft grey veins, cream-painted wall, black bentwood, worn pale wood, one yellow lemon, one plain white mug. Warm, light and ordinary.

LENS AND CAMERA: a phone held upright, using its normal 50mm-equivalent lens with natural proportions, never the wide lens, no stretching at the edges, from the eye height of a person sitting at the next table, about one and a half metres away. The round marble top fills the full width of the picture. For the whole five seconds the phone creeps slowly and evenly straight toward the front edge of the table, a very small move: at the end the stone is only about one fifth larger than at the start. The broken edge stays in the lower half of the picture and the whole empty glass stays inside the picture from the first frame to the last. Handheld: gentle breathing movement and tiny corrections, never a shake, no zoom, no pan, no stop. It never tilts away from the stone.

CLOSE TO THE LENS: the rim of his own plain white coffee mug stands in the lower right corner, very near, large and completely out of focus, with a little coffee in it. It never covers the broken edge. As the phone creeps forward it slides slowly down and out of the corner.

THE TABLE is exactly the table of @Image1: a round top of white marble with soft grey veins, about three centimetres thick, on a black cast-iron foot. About fifteen rings, each the size of a coffee cup or a drinking glass, many of them overlapping, are spread over the whole top. They are old and dry, flat marks in the stone itself: opaque, whitish, matt, chalky circles about one centimetre wide where the polish is gone, clearly visible from two metres away. This table is completely dry: there is no water, no wet ring, no drop, no puddle and no glitter on it. In the front edge, nearest to us, a piece as wide as a hand has broken out of the marble, rough, white and crystalline inside like sugar, with a sharp broken outline. Two squeezed lemon wedges lie directly on the stone beside one plain empty glass. Nothing on the table moves.

THE PLACE: a small neighbourhood cafe with nobody in it, a plain cream-painted wall, one black bentwood chair behind the table, a worn pale wooden floor. Through the panes of the tall window there is only plain white daylight, no street, no people, no cars. No signs, no menu board, no posters, no lettering anywhere.

THE TAKE, in one piece:
0-1 s. Over the blurred rim of his white mug we see the whole marble table, sharp and bright, with all its rings and the broken edge. The phone is already creeping forward.
1-5 s. The phone keeps creeping forward at the same slow speed. The pale stripe of daylight slides over ring after ring, the broken edge comes a little closer and grows clear and sharp, until the take ends on the ringed stone and the chip.

RULES. Only live sound, as the phone records it, without music: a quiet cafe room, a spoon touching a cup far away. Nobody speaks. Nobody is in the picture, no hands, no person in any reflection. The table, the glass, the lemon and the mug are solid and stay exactly where they are. The number, the place and the look of the rings do not change. Nothing in the room carries readable words. One unbroken take with no cuts.
```

## Prompt, table stills C and D (D used as the reference for version C)

`seedream_5_5` (automatic choice, edit), 9:16, 2 pictures. Attached: table stills A (`0e60b672-be2f-4c3e-9590-d40d4ce44c04`) and B (`0799a446-4be8-4414-83b6-41ab3b45b665`).

```
Keep the first picture: the same bright cafe, the same cream wall, the same tall white window, the same black bentwood chair, the same round white marble table on its black iron foot, the same camera position and the same bright soft morning light. Change only the state of the stone.

The rings: every ring on the marble is now old, dry and chalky, exactly like the rings in the second picture: an opaque, matt, whitish circle eaten into the polish, about one centimetre wide, with a clear edge, the size of a coffee cup or a drinking glass. About eighteen of them are spread over the whole table top, many overlapping, so that you see at first glance on a small phone screen that this marble is ruined. There is no water anywhere: no wet rings, no drops, no puddle under the glass. Between the rings the marble is still polished and mirrors the window, so the dull rings stand out against the shine.

The broken edge: in the front edge, nearest to us, a piece as wide as a hand has broken out of the marble, like the chip in the second picture but larger, rough, white and crystalline inside, with a sharp broken outline and two small crumbs of stone beside it.

Two squeezed lemon wedges lie directly on the stone beside the empty glass.

In the lower right corner of the picture, very close to the lens and completely out of focus, stands the rim of a plain white coffee mug, as if the photo was taken by someone sitting at the next table over his own coffee. It does not cover the broken edge.

Ordinary present-day phone photo, crisp focus on the stone, natural colours. Nobody in the picture. No logos and no lettering anywhere.
```

## Prompt, table stills A and B (references for the first round)

`seedream_5_5` (automatic choice), 9:16, 2 pictures, nothing attached.

```
A candid vertical phone photo taken by somebody sitting at the next table in a small quiet cafe, looking across at an empty round bistro table about one and a half metres away, from seated eye height, a little above the table, so the round stone top is seen as a wide ellipse that fills almost the full width of the picture in the lower half. The table top is white marble with soft grey veins, about three centimetres thick, on a black cast-iron foot, and it is in a terrible state. The polish is ruined: more than a dozen dull cup rings and glass rings are etched into it, many overlapping, each ring a clear chalky matt circle the size of a coffee cup where the shine has been eaten away, plus a few dull drip marks. Low daylight from a tall window behind the table glides across the stone, so the polished parts mirror the window and shine, and every dull ring stands out clearly from the shine, easy to see even on a small screen. At the front edge, nearest to us, a piece the size of two thumbs has broken out of the marble, a rough white crystalline chip with a sharp outline. Two squeezed lemon wedges lie directly on the stone next to one empty water glass standing in a small puddle. One black metal chair is pushed back from the table. Behind it a plain cream-painted wall, a worn pale wooden floor, a piece of tall window with blurred daylight. Nobody in the picture. Ordinary present-day phone photo: honest exposure, natural colours, crisp focus on the stone, slight noise in the shadows, nothing styled. No signs, no menu, no logos, no lettering anywhere, no napkins with print.
```

## Prompt, shot 2, version A (not used)

`muse_video_2_0`, 5 s, 9:16, 1 take. Attached: table still A (`0e60b672-be2f-4c3e-9590-d40d4ce44c04`) as an image reference.

```
A single continuous shot of 5 seconds with no cuts, one unbroken take, a real phone video filmed in a small quiet cafe from the seat at the next table: an empty little round marble table in the morning light, looked at slowly and longingly, like a person one cannot stop looking at, and it is in terrible shape, covered in dull cup rings, with a piece broken out of its edge.

The attached image is a reference only. It is not a first frame and not a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

THE LOOK: an ordinary present-day home video shot on a good phone. Nothing is staged, graded or lit for a camera. Honest exposure, true household colours, crisp focus on the whole stone top from the broken edge at the front to the glass at the back, slight noise in the shadows.

LIGHT: only what is really in the cafe. Soft morning daylight comes from a tall window behind the table and glides low across the stone toward us. Wherever the polish is still alive the marble shines and mirrors the window. Wherever a cup ring has been eaten into the stone the shine is dead, and the ring stays pale, matt and chalky inside the reflection. As the phone creeps forward the bright reflection of the window slides slowly over the stone, and one ring after another shows up in it. This sliding reflection is the most important movement in the shot.

COLOUR: white marble with soft grey veins, cream-painted wall, black iron and black bentwood, worn pale wood, one yellow lemon. Warm and ordinary.

LENS AND CAMERA: a phone held upright, using its normal 50mm-equivalent lens with natural proportions, never the wide lens, no stretching at the edges, from the eye height of a person sitting at the next table. It starts about one and a half metres away with the whole round top just inside the picture, the back of the chair and the cream wall above it. For the whole five seconds it creeps slowly and evenly straight toward the front edge of the table, until the stone is about a quarter larger in the picture and the rings and the broken edge fill it. Handheld: gentle breathing movement and tiny corrections, never a shake, no zoom, no pan, no stop. It never tilts away from the stone.

THE TABLE is exactly the table of @Image1: a round top of white marble with soft grey veins, about three centimetres thick, on a black cast-iron foot. More than a dozen rings, each the size of a coffee cup, many of them overlapping, are spread over the whole top. They are old and dry, flat marks in the stone itself: pale, dull, matt circles where the polish is gone, clearly visible from two metres away. There is no liquid in them and they do not shine. In the front edge, nearest to us, a piece as large as two thumbs has broken out of the marble, rough, white and crystalline like sugar. Two squeezed lemon wedges lie directly on the stone beside one plain empty water glass. Nothing on the table moves.

THE PLACE: a small neighbourhood cafe with nobody in it, a plain cream-painted wall, a tall window with bright blurred daylight, one black bentwood chair behind the table, a worn pale wooden floor. No signs, no menu board, no posters, no lettering anywhere.

THE TAKE, in one piece:
0-2 s. The whole table is in the picture. The phone is already creeping forward. The reflection of the window lies over the left half of the stone and the first rings stand out in it.
2-5 s. The phone keeps creeping forward at the same slow speed and sinks a hand's width lower. The reflection slides across to the right over ring after ring, and the broken edge at the front comes closer and grows clear and sharp, until the take ends on the ringed stone and the chip.

RULES. Only live sound, as the phone records it, without music: a quiet cafe room, a spoon touching a cup far away. Nobody speaks. Nobody is in the picture, no hands, no person in any reflection. The table, the glass and the lemon are solid and stay exactly where they are. The number and place of the rings do not change. Nothing in the room carries readable words. One unbroken take with no cuts.
```

## Prompt, shot 2, version B (not used)

`muse_video_2_0`, 5 s, 9:16, 1 take. Attached: table still B (`0799a446-4be8-4414-83b6-41ab3b45b665`) as an image reference.

```
A single continuous shot of 5 seconds with no cuts, one unbroken take, a real phone video filmed in a small quiet cafe by a man sitting at his own table: over the rim of his own coffee mug he looks across at the empty little round marble table next to him, slowly and longingly, like a person one cannot stop looking at, and it is in terrible shape, covered in dull cup rings, with a piece broken out of its edge.

The attached image is a reference only. It is not a first frame and not a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

THE LOOK: an ordinary present-day home video shot on a good phone. Nothing is staged, graded or lit for a camera. Honest, bright exposure, true household colours, crisp focus on the whole stone top from the broken edge at the front to the far rim, slight noise in the shadows.

LIGHT: only what is really in the cafe. Bright soft morning daylight comes from a tall window behind and to the left of the table and glides low across the stone toward us. The whole room is light. Wherever the polish is still alive the marble shines and mirrors the window. Wherever a cup ring has been eaten into the stone the shine is dead, and the ring stays pale, matt and chalky inside the reflection. As the phone moves forward the bright reflection of the window slides slowly over the stone, and one ring after another shows up in it.

COLOUR: white marble with soft grey veins, cream-painted wall, black iron and black bentwood, worn pale wood, one yellow lemon. Warm, light and ordinary.

LENS AND CAMERA: a phone held upright, using its normal 50mm-equivalent lens with natural proportions, never the wide lens, no stretching at the edges, from the eye height of a person sitting at the next table. In the first second the rim of his own plain white coffee mug and the corner of his own pale wooden table stand very close to the lens in the lower right corner, large and out of focus. Behind them, sharp, the marble table fills the width of the picture. For the whole five seconds the phone creeps slowly and evenly straight toward the marble table, past the mug, which slips out of the picture, until the stone is about a third larger in the picture and the rings and the broken edge fill it. Handheld: gentle breathing movement and tiny corrections, never a shake, no zoom, no pan, no stop. It never tilts away from the stone.

THE TABLE is exactly the table of @Image1: a round top of white marble with soft grey veins, about three centimetres thick, on a black cast-iron foot. More than a dozen rings, each the size of a coffee cup, many of them overlapping, are spread over the whole top. They are old and dry, flat marks in the stone itself: pale, dull, matt circles where the polish is gone, clearly visible from two metres away. There is no liquid in them and they do not shine. In the front edge, nearest to us, a piece as large as two thumbs has broken out of the marble, rough, white and crystalline like sugar. Two squeezed lemon wedges lie directly on the stone beside one plain empty water glass. Nothing on the table moves.

THE PLACE: a small neighbourhood cafe with nobody in it, a plain cream-painted wall, a tall window with bright blurred daylight, one black bentwood chair beside the table, a worn pale wooden floor. No signs, no menu board, no posters, no lettering anywhere.

THE TAKE, in one piece:
0-1 s. Over the blurred rim of the white mug we see the whole marble table, sharp and bright. The phone is already creeping forward and the mug slides out of the picture at the lower right.
1-5 s. The phone keeps creeping forward at the same slow speed. The reflection of the window slides over ring after ring, and the broken edge at the front comes closer and grows clear and sharp, until the take ends on the ringed stone and the chip.

RULES. Only live sound, as the phone records it, without music: a quiet cafe room, a spoon touching a cup far away. Nobody speaks. Nobody is in the picture, no hands, no person in any reflection. The table, the glass and the lemon are solid and stay exactly where they are. The number and place of the rings do not change. Nothing in the room carries readable words. One unbroken take with no cuts.
```
