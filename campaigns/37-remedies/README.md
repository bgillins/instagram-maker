# 37 remedies for one water ring

Based on #183: https://www.instagram.com/reel/DfGJJFcvnEu/ (one locked phone shot, 7.2 s: a woman face down on her bathroom floor, comes up to type a to-do list, drops flat again)

**Idea.** The original is about a renovation that never stops asking questions. Ours keeps the locked shot, the title lettering, the note card that is being typed, the song that stops for the typing, and the flop. Only the cause changes: one water ring on a marble island, and an internet full of home remedies. Everything she tried stands around the ring, and the ring is still there. The last remedy on her list is to give up: tell everyone it came with the house.

Finished reel: `out/37-remedies.mp4`, 9.0 s (7.2 s + end card), 1080x1920, 30 fps.

## Timeline

One shot, no cuts, camera locked off, like the original.

| Time (s) | Picture | Where it comes from | On-screen text | Sound |
|---|---|---|---|---|
| 0.0-1.5 | She lies face down on the marble floor, arms out, phone loose in one hand. On the island in front: one dull water ring, baking soda, a squeezed tube, an open jar of mayonnaise, half a lemon, a sponge | Muse take 1, its first half second forwards and backwards | When you just wanted / one water ring gone / and the internet gave / you 37 remedies. (first frame to 7.2 s, no animation) | Original: the song |
| 1.5-2.57 | Her head comes up, she pushes herself onto her elbows, both hands at the phone | same take, 0.6-2.6 s, tightened | same | The song stops dead at 2.55 |
| 2.63-5.27 | Propped up, head low over the screen, typing fast | same take, 2.6-6.1 s, 10 frames shorter | Note card: TODAY'S RING REMEDIES: / Baking soda / Toothpaste, the whole tube / Mayonnaise. Yes, mayonnaise / Put a bigger fruit bowl on it / then typed live, with a cursor: Tell everyone it came with the house and don't PANIC!!!!! | Only the keyboard. A new word on every click |
| 5.03-5.6 | Arms slide out, she drops flat. The card goes at 5.27 | same take, 6.1-6.75 s | Title only | Soft thud at 5.42, as her chest lands |
| 5.6-7.2 | Flat and still, exactly as at the start | same take, 6.8-8 s, forwards and backwards | Title only | The song comes back at 5.60 |
| 7.2-9.0 | End card (logo, what we do, phone, license) | tools/reel.py | End card | The song rings out (`tail.wav`) |

Title: Limelight, the typeface of the original, 73.5 px, pale cream #F8F6CF, no outline and no shadow, four centred lines at the same height as the original. Note card: Inter with the one-storey "a", 30 px, the closest open font to the phone's own notes app; same place, size, line pitch, empty circles and yellow cursor as the original. Both fonts are under the SIL Open Font License and sit inside `spec.json`.

## Real clips and lifted parts

No real job footage and no picture from the original. Only its sound is lifted. The kitchen, the ring and the packages are generated or drawn, so this reel must never be shown as a real job. None of the packages carries a label or a brand.

## Generation

Muse Video 2 (`muse_video_2_0`), 9:16, 720p, 24 fps. Reference stills: Higgsfield's automatic choice, which was `seedream_5_5`. 20 credits in all, one round of video.

| What | Job | Credits | Used |
|---|---|---|---|
| Kitchen still A | `15708007-8f1c-4095-8786-d50dc53ba702` | 1 | No: the remedies stand where the title goes, and the packages have invented print |
| Kitchen still B | `e71b3dd9-ad5f-4661-87ec-873c5b9a0f02` | 1 | No: same reasons |
| Kitchen still C | `190cd0f8-fdc2-4050-87a1-a140ffefa6a2` | 1 | **Reference for the take** |
| Kitchen still D | `8f05be1f-0526-4d2c-a819-274f78ff65dc` | 1 | No: tilted, and her head would lie under the note card |
| The take, 8 s, take 1 | `2c23846b-9f97-4058-aa9a-a392419f2fce` | 8 | **Yes**, retouched and re-timed (below). The lit screen and both hands on the phone say "typing" at once |
| The take, 8 s, take 2 | `51afcf6a-8ab8-4e44-b4f3-bf7a82c72869` | 8 | No: the phone stays black, one hand looks wrong, and the ring is a circle of powder |

### Retouch and timing (`edit.py`, no credits)

The camera does not move at all, so the island is repaired once and laid over every frame.

1. Muse printed invented lettering on the box, the tube and the jar. All of it is gone, the packages are blank.
2. The ring was only a hairline. It now has the dull, whitish, slightly uneven line of a real etched ring, drawn exactly on the hairline.
3. The top third is a fifth darker, so the cream title reads as well as it does in the original.
4. The take is put on the beats of the original sound: up when the song stops, down on the thud. Muse left out one frame in every five, which made the quick movements jolt. Eight in-between frames are drawn in at those places, and the clip is now an even 30 fps.

## Sound

The original reel's own sound, 0-7.15 s, unchanged: the song, the keyboard clicks, the thud, the song again. The song is "exile" by Taylor Swift with Bon Iver. `tail.wav` is made from its last second and only plays under the end card.

**Clear before posting:** the song is a commercial release. It needs a licence for a business account, or the same audio attached inside Instagram if the account is allowed to use it. The typing clicks and the thud belong to the original creator's edit; any keyboard sound can take their place at 2.6-5.4 s.

## Rebuild

1. Put the original's sound at `assets/audio/original-reel-sound.wav` (48 kHz stereo) and take 1 at `assets/clips/floor-take-1.mp4`.
2. `python3 campaigns/37-remedies/edit.py` (numpy, opencv-python, ffmpeg; makes `assets/clips/floor-edit.mp4`)
3. `python3 campaigns/37-remedies/build_tail.py` (numpy; makes `assets/audio/tail.wav`)
4. `python3 tools/reel.py campaigns/37-remedies`

In `spec.json` the first text is the title (with both fonts inside), the second is the empty note card with the four finished items, and each of the others is one state of the line being typed.

## Prompt, the take (take 1 used)

`muse_video_2_0`, 8 s, 9:16, 2 takes. Attached: kitchen still C (`190cd0f8-fdc2-4050-87a1-a140ffefa6a2`) as an image reference.

```
A single continuous shot of 8 seconds with no cuts, one unbroken take from a locked camera, a real phone video from a phone left standing on top of a tall kitchen cabinet: a homeowner who has tried everything in the house on one water ring lies flat on her stomach on her marble kitchen floor, pops up onto her elbows just long enough to type something into her phone, and flops flat again.

The attached image is a reference only. It is not a first frame and not a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

THE LOOK: an ordinary present-day home video shot on a good phone. Nothing is staged, graded or lit for a camera. Honest exposure, true household colours, everything in focus from the stone counter to the door, slight noise in the shadows. The comedy is played completely straight, like something that really happened on a weekday afternoon.

LIGHT: only what is really in the room. Soft grey-white daylight comes from the window over the sink on the right. It lies low across the polished floor, so the marble mirrors the window in long pale shapes, and it catches her hair, the shoulder of her sweater and the edge of the stone counter, while the side of her nearest the island stays a little darker. The light stays steady.

COLOUR: white marble with soft grey veins, white cabinets, oatmeal wool, black leggings, one yellow sponge and half a lemon. Pale, calm and ordinary.

LENS AND CAMERA: a phone standing upright on top of a tall cabinet, about two and a half metres above the floor, looking steeply down the length of the kitchen with its normal lens. THE CAMERA IS DEAD STILL: no pan, no tilt, no zoom, no drift, no shake, not one millimetre from the first frame to the last. What is where: the whole upper third of the picture is calm and empty, a white pantry door and pale wall and white cupboards. The near end of the kitchen island fills the lower left corner, its white marble top seen from above. She lies on the floor to the right of the island, her feet toward the door, her head toward us, right of the centre and about three quarters of the way down the picture. Her whole body, both arms, both hands and the phone stay inside the picture the whole time.

EYES: she never looks at the camera. Her face is turned down the whole time. While she lies it is hidden by her hair and the floor. While she types it is bent low over the small screen, so that we see the top of her head, her parting, and at most a little of her forehead.

ACTING: what causes it: she has put everything she could think of on one ring and the ring is still there. She does not cry and she is not hurt and not asleep, she has simply run out of ideas and lain down, the way a person drops onto a bed after a long day. Then she remembers one more thing, pops up, types it with great seriousness, and goes straight back down. Tired, dry and funny.

THE WOMAN is the woman in @Image1: in her forties, dark brown shoulder-length hair, loose and messy, falling over her face, an oversized oatmeal-coloured knitted sweater with long sleeves, plain black leggings, thick white socks. She holds one black phone in the hand on the right side of the picture. She is the only person.

THE PLACE is exactly the kitchen of @Image1: polished white marble floor tiles, large and square, with soft grey veins, white cupboards along the left wall, a white panelled pantry door in a pale wall at the far end, a white counter with a sink under the window along the right, and the marble island in the lower left corner. On the marble top of the island, large and easy to see, there is one single water ring the size of a drinking glass. It is flat, a mark in the stone itself: a pale, dull, matt circle where the shine of the marble is gone. It is not powder and not liquid. Around it stand the things she has tried: a small open white cardboard box of white powder with a spoon in it, a squeezed white tube, an open glass jar of thick cream-coloured mayonnaise, half a lemon, a yellow sponge. Every package is completely blank: bare white cardboard, bare white plastic, bare clear glass. None of these things moves during the whole take.

THE TAKE, in one piece:
0-2 s. She lies flat on her stomach and does not move at all, both arms stretched out to the sides, face down, the phone loose in the hand on the right. Only her back rises and falls once with a slow breath.
2-3 s. All at once she pushes herself up onto her elbows, her chest off the floor, her hips and legs staying flat, and brings both hands together on the floor in front of her face with the phone between them. Her hair swings down.
3-6 s. Propped on both elbows, her head bent low over the phone, she types fast with both thumbs. Her thumbs are the only thing that moves.
6-7 s. She is done. Her arms slide out to the sides again and she lets herself sink flat onto the floor in one soft flop, chest first and cheek last, slowed down by her arms. The phone stays in the same hand.
7-8 s. She lies exactly as she lay at the start, flat, arms out, completely still, until the take ends.

RULES. Only live sound, as the phone on the cabinet records it, without music: the quiet hum of a fridge, the rustle of wool, soft tapping of thumbs on glass, one soft thump of a sleeve on the floor. Nobody speaks. There is one woman and no one else, no pets. She has one body, two arms, two hands with five fingers each, two legs. There is one phone, always in the same hand or between both hands, and its screen cannot be read. Her head never hits the floor hard. The floor, the island and everything on it are solid and have real weight. Nothing in the room carries readable words. One unbroken take, no cuts, and a camera that never moves.
```

## Prompt, kitchen stills C and D (C used as the reference)

`seedream_5_5` (automatic choice), 9:16, 2 pictures, nothing attached.

```
A candid vertical phone photo taken from a phone standing on top of a tall kitchen cabinet, about two and a half metres above the floor, looking steeply down into a bright lived-in family kitchen.

What is where in the picture. The whole upper third is calm and empty: a plain white panelled pantry door in a pale grey wall, and bare floor in front of it. In the middle and the lower right a woman in her forties lies flat on her stomach on the kitchen floor, her head toward us and her feet away from us, both arms stretched out to the sides, her face turned down to the floor and completely hidden by her hair. Her feet are just below the middle of the picture, her head is right of the centre and about 82 percent of the way down. She is not hurt, she has simply given up for a minute, like a person who flopped down on a bed. The lower left corner of the picture is filled by the near end of a kitchen island: its thick white marble top is close to the camera and seen from above.

On that marble in the lower left corner, large and easy to see, there is one single water ring: a pale, dull, chalky circle the size of a drinking glass, where the shine of the stone is gone. Crowded around the ring stands everything she has tried on it: an open small white cardboard box full of white powder with a spoon in it, a squeezed white toothpaste tube with its cap off, a round glass jar of thick creamy mayonnaise without its lid, half a lemon, a yellow sponge. Every box, tube and jar is completely blank: bare white cardboard, bare white plastic, bare clear glass, no label, no print, no barcode, no letters.

The woman: dark blonde hair in a messy low ponytail that has fallen over her cheek, an oversized oatmeal-coloured knitted sweater, plain black leggings, thick white socks. A black phone lies loosely in the hand on the right side of the picture.

The floor is polished white marble in large square tiles with soft grey veins, clean and shiny, with the daylight of a window mirrored in it. Nobody else. Ordinary present-day phone photo: honest exposure, soft daylight from a window on the right, natural colours, slight noise in the shadows, nothing styled. No logos and no lettering anywhere.
```

## Prompt, kitchen stills A and B (not used)

`seedream_5_5` (automatic choice), 9:16, 2 pictures, nothing attached.

```
A candid vertical phone photo taken from a phone standing on top of a tall kitchen cabinet, about two and a half metres above the floor, looking steeply down the length of a bright lived-in family kitchen. A woman in her forties lies flat on her stomach on the kitchen floor, her head toward us and her feet away from us, both arms stretched out to the sides, her face turned down to the floor and hidden by her hair. She is not hurt, she has simply given up for a minute, like a person who flopped down on a bed. Dark blonde hair in a messy low ponytail that has fallen over her cheek, an oversized oatmeal-coloured knitted sweater, plain black leggings, thick white socks. A black phone lies loosely in the hand on the right side of the picture. Her head is in the lower part of the picture, a little left of the middle, about 85 percent of the way down, and her feet are just below the middle of the picture. The floor is polished white marble in large square tiles with soft grey veins, clean and shiny, with the daylight of a window mirrored in it. Along the left edge of the picture runs the end of a kitchen island with a thick white marble top, seen from above. On that marble there is one single pale dull water ring the size of a drinking glass, clearly visible, and crowded around it is everything she has tried on it: an open plain white cardboard box of baking soda with a spoon in it, a squeezed plain white tube, a glass jar of mayonnaise without its lid, half a lemon, a yellow sponge, a plain white spray bottle. At the far end of the kitchen, filling the whole upper third of the picture, a plain white panelled pantry door in a pale grey wall, calm and empty. Nobody else. Ordinary present-day phone photo: honest exposure, soft daylight from a window on the right, natural colours, slight noise in the shadows, nothing styled. None of the boxes, tubes, jars or bottles has a label. No logos and no lettering anywhere.
```
