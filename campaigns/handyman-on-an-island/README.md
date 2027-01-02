# The handyman is on an island

Based on #036: https://www.instagram.com/reel/DbxZJtsozd2/ (a tradesman with his head in his hand, "Tradesmen when it's time to send the quote they promised...", then a stranger shouting that he is on a remote island)

**Idea.** A homeowner is on the phone about the crack beside her sink that somebody "fixed" with a thick smear of white filler. A calm voice says it is all fine, she asks the stone "fine?" with her open hand and lowers her face into the other. Hard cut to the most over-the-top excuse there is: a man on a beach, shouting that he is on a remote island off Alaska. The handyman himself is never seen, only the excuse.

Finished reel: `out/handyman-on-an-island.mp4`, 12.7 s (10.4 s like the original + end card), 1080x1920, 24 fps (the original and the Muse take are both 24 fps), -14 LUFS.

## Timeline

| Time (s) | Picture | Where it comes from | On-screen text | Sound |
|---|---|---|---|---|
| 0.00-2.2 | Bright kitchen, locked camera. She leans on dark granite, phone at her ear, eyes on the bad repair that runs toward us from the sink. One polite nod | Muse round 2, 0-4.33 s | The handyman when you call about / the crack he “fixed”... (first frame to last frame before the end card, same place on both parts) | Original: a calm voice over slow chords, the line that starts "Just trust me" (0.42-2.8) |
| 2.2-3.0 | She turns her palm up at the repair: fine? | same take | same | End of the line |
| 3.0-4.33 | Her face goes into her hand and stays there | same take | same | One soft chord at 3.05 |
| 4.33-10.42 | Hard cut on the original's own frame: the beach at dusk, the man in camouflage films himself, shouts, points at the ground | Lifted from the original, without the white line along its top edge. The clip's own small word-by-word captions are part of it and stay | same, now on black | The clip's own sound: he says he is on a remote island, on the edge of the Gulf of Alaska, at the very top of the Pacific Ocean. Wind |
| 10.42-12.71 | End card: logo, "Call a stone specialist.", phone, what we do, license | tools/reel.py | End card | The same soft chord once more |

Caption: Sofia Sans Extra Condensed Bold (SIL Open Font License), the typeface of the original, white with a black edge, same place as in the original. The font is inside `spec.json`.

**End line.** "We pick up." is funnier after this joke, but it is a promise the client has to agree to first. To use it, change `headline` in `spec.json`.

## Real clips and lifted parts

No real job footage. The island clip and the whole sound are lifted from the original reel. The woman, the kitchen, the granite and the bad repair are generated: it is nobody's real work and must never be shown as a real job or as a real before picture.

## Generation

9:16. 19.5 credits in all.

| Round | Model | Job | Credits | Used |
|---|---|---|---|---|
| 1, take 1 | Muse Video 2 (`muse_video_2_0`), 6 s, no references | `3d6f37f1-098e-4422-9a25-72599d99aaf9` | 6 | No as video: good acting and a good bad repair, but a dark, moody kitchen and her head in the place of the caption. One frame (0.5 s, brightened) became the reference for the still |
| 1, take 2 | same | `b02bf912-e78e-4004-ba41-dccfbe7daaed` | 6 | No: same two faults |
| Still A | Nano Banana 3 (`nano_banana_3`), 1 reference | `d771a4d7-a2ad-40cd-8b08-910dc438d251` | 0.75 | **Yes**, as the guide for round 2: bright room, empty wall above her, the whole repair visible. Moved down 50 px so her hair clears the caption |
| Still B | same | `1b086cdf-e39b-4f41-8473-53d89e40f696` | 0.75 | No: her head is too high |
| 2, take 1 | Muse Video 2, 6 s, still A attached as image reference | `954bc39b-ce87-4c24-b4c9-e1254393351f` | 6 | **Yes**, 0-4.33 s: framing held, palm up on "fine", face in her hand right after the line |

## Sound

The original reel's own sound, 0-10.42 s, unchanged. The generated clip is muted. Under the end card the soft chord from 3.03-4.32 s plays once more, 5 dB louder.

**Clear before posting**

- The voice at the start holds its notes over chords, so it is most likely a snippet of a song. Which one is not known. Find the audio on the original reel, then license it or attach it inside Instagram if the account is allowed to use it.
- The island clip shows the face and voice of a private person. It needs that person's permission.

## Rebuild

1. `ORIGINAL.mp4` is the original reel (1440x2560, 24 fps). It is not in the repo. Muse round 2 goes to `assets/clips/phone-call-r2-take1.mp4`.
2. From this folder:

```
ffmpeg -i ORIGINAL.mp4 -vn -ac 2 -ar 48000 assets/audio/ref.wav

ffmpeg -i ORIGINAL.mp4 -vf "trim=start_frame=104:end_frame=250,setpts=PTS-STARTPTS,crop=1440:1280:0:789,scale=1080:960:flags=lanczos" -an -c:v libx264 -crf 12 -pix_fmt yuv420p assets/clips/meme-remote-island.mp4
```

3. From the repo root: `python3 tools/reel.py campaigns/handyman-on-an-island`

The frame for the still was brightened with `curves=all='0/0 0.15/0.27 0.4/0.62 0.75/0.9 1/1',eq=saturation=0.92,colorbalance=rm=-0.03:bm=0.05`.

## Prompt, round 2 (used)

Attached: 1. still A, moved down 50 px (image reference).

```
A single continuous shot of 6 seconds with no cuts, one unbroken take, an honest phone video in a real, bright, lived-in kitchen: a homeowner leans on her dark granite countertop with the phone at her ear, looks at the terrible repair somebody has smeared over a crack beside her sink, and slowly lowers her face into her hand.

@Image1 is a photo of exactly this scene. Take everything from it: the camera position, the framing and the size of everything in the picture, the bright daylight, the room, the woman with her face, hair and clothes, her pose, the phone, the sink, the tap, the grey cloth, the dark granite, the smeared repair and the strip of blue tape. The shot looks like that photo coming to life, and it begins in her pose from the photo.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

THE LOOK: an ordinary present-day home video shot on a good phone. Nothing is staged, graded or lit for a camera. Bright honest exposure, true household colours, deep phone focus: the stone in front and her face behind it are both sharp. Skin with pores and fine lines, slight noise in the shadows. The comedy is dry and played completely straight, like something that really happened on a Tuesday.

LIGHT: an ordinary bright midday. White daylight from a big window outside the picture fills the whole room: the wall and the ceiling are bright, the granite shows its flecks and a soft sheen, and every lump of the smeared repair throws a tiny shadow. Her face is clearly lit, the cheek beside the phone stays a little darker, still easy to read. No dark corners, no yellow cast, no moody light. The light stays steady.

COLOUR: cream-white wall, near-black stone, chalky off-white filler, one small strip of blue, and her mustard-yellow cardigan.

LENS AND CAMERA: the phone that films stands still on something solid at the near end of the countertop. It does not move at all: no pan, no tilt, no zoom, no shake. The stillness is the point. Normal lens with natural proportions. The framing of @Image1 stays the same from the first frame to the last: the whole top third is only empty ceiling and plain wall, her head is in the middle of the height of the picture, the sink is below her, and the repair runs toward us through the lower part of the picture. She never straightens up and never comes closer to us. Her hair never rises into the empty top third: during the whole shot her head stays at the height it has in the photo or goes lower.

THE BAD REPAIR: one crooked, lumpy stripe of chalky off-white filler paste smeared along a single crack in thick, solid, polished natural granite, with thin dry streaks wiped out over the shiny stone on both sides, and one thin dark crack line open again down its middle. A short strip of blue painter's tape is still stuck beside it. All of it is dry, solid and exactly the same in every frame. Nobody touches it.

EYES: on the bad repair on the stone in front of her, well below the lens, until she closes them. She never looks at the lens.

ACTING: what causes it: the man who did this repair is on the phone, telling her for the third time that it is fine. How she hides what she thinks: she stays polite and listens with her lips closed, her head a little tilted. The moment control slips: her eyes close, a long breath goes out through her nose, and her whole head sinks. Tired, dry and funny. No tears, no shouting, no big gestures. She does not speak, and her lips stay closed.

HER FACE is one solid, real face from first frame to last, with the same eyes, nose, mouth and jaw at every angle. It never stretches or changes shape.

HER HANDS: one plain black smartphone stays in the same hand at the same ear, the hand on the left side of the picture, from the first frame to the last. Her other forearm rests on the stone at the start, and that is the free hand. Five fingers on each hand.

THE TAKE, in one piece:
0-2 s. She leans on the stone as in the photo and listens, her eyes on the smeared repair. Her lips press together and she gives one tiny slow nod, the polite kind.
2-3 s. She lifts her free hand from the stone and turns the palm up toward the repair for a moment, as if to ask: fine? Her eyebrows go up a few millimetres.
3-4 s. Her eyes close. The free hand comes up to her face and her forehead sinks slowly down into it, her fingers in her curls, that elbow firm on the stone.
4-6 s. She stays like that, face in her hand, phone still at her ear. Her shoulders rise once and sink. Nothing else happens. The take ends there.

RULES. Only live sound, as the phone on the countertop records it, without music: the quiet hum of a fridge, one drop from the tap into the steel sink, her sleeve on the stone, her long breath out. Nobody speaks, no voice is heard from the phone, no narration. One woman, no one else, no second person in a reflection. The sink, the tap, the cloth, the stone and the repair are solid and stay exactly where they are. Nothing falls, nothing breaks. No readable words and no logos anywhere. One unbroken take with no cuts, and the camera never moves.
```

## Prompt, still (A used)

Attached: 1. the brightened frame of round 1, take 1 at 0.5 s (image reference).

```
Use the attached photo as the source for the woman, the kitchen and the countertop, and take the same photo again from further back and a little higher, on a bright day.

KEEP exactly: the same woman with the same face and the same short silver-grey curls, the same mustard-yellow knitted cardigan over a plain white T-shirt, the same plain black phone held to the same ear, her other forearm resting on the stone, her lips closed, her tired eyes looking down at the repair. The same almost black polished granite with tiny flecks. The same terrible home-made repair: one crooked, lumpy stripe of chalky off-white filler smeared along a crack, with one thin dark crack line open again down its middle, and the same short strip of blue painter's tape stuck beside it. The same steel sink, tap and grey cloth.

NEW FRAMING, the most important part: an upright phone photo. The whole top third of the picture is completely empty: only a plain, bright, cream-white wall, no cupboards in it, nothing hanging on it. Her hair starts just below that line, so her head sits in the middle of the height of the picture. Her head, both shoulders and both elbows are inside the picture, with some room to the left and to the right of her. The sink is directly in front of her. From the sink the repair runs toward us through the centre of the picture and ends well before the bottom edge, so that all of it is visible, with clean dark stone around it on every side. The lowest part of the picture is only plain dark stone.

NEW LIGHT: an ordinary bright midday kitchen with a big window on the left. White daylight, a bright wall, her face clearly lit with a little soft shade on the side of the phone. No dark corners, no yellow cast, no moody light. It looks like an honest snapshot from a good phone, with real skin texture and a little noise, not like an advert and not like a film still.

Only one woman, two arms, two hands with five fingers each. No text, no labels, no logos.
```

## Prompt, round 1 (rejected)

No references.

```
A single continuous shot of 6 seconds with no cuts, one unbroken take, from an honest phone video in a real lived-in kitchen: a homeowner leans on her dark granite countertop with the phone at her ear, looks at the terrible repair somebody has smeared over a crack beside her sink, and slowly lowers her face into her hand.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

THE LOOK: an ordinary present-day home video shot on a good phone. Nothing is staged, graded or lit for a camera. Honest exposure, true household colours, deep phone focus: the stone in front and her face behind it are both sharp. Skin with pores and fine lines, slight noise in the shadows. The comedy is dry and played completely straight, like something that really happened on a Tuesday.

LIGHT: only what is really there. Low late-afternoon sun comes through one window outside the picture on the left and lies in a single long warm strip across the countertop, straight over the bad repair, so that every lump and smear of it throws a tiny shadow and is easy to see. The same window lights her face softly from the left. The side of her face with the phone, on the right of the picture, stays darker and warm, still easy to read. The rest of the kitchen is in quiet shade. The light stays steady.

COLOUR: near-black stone, chalky off-white paste, pale grey-green cabinets, cream wall, one warm strip of sun, and her mustard-yellow cardigan.

LENS AND CAMERA: the phone stands still on a shelf at the near end of the countertop, about half a metre above the stone and tipped down a little, looking along the countertop toward her. It does not move at all: no pan, no tilt, no zoom, no shake. The stillness is the point. Normal lens with natural proportions, never a wide lens, no stretched edges. The picture is built in three layers that never change: the lower two fifths are the dark polished countertop with the repaired crack in the middle, large and close, running away from us; behind it the steel sink; behind the sink the woman, about a metre and a half from us, seen from the waist up and turned almost toward us. Her head is in the middle of the picture and never rises above a line one third of the way down from the top. The whole top third is only closed pale cabinets and plain wall, quiet and empty.

THE BAD REPAIR, as important as her face: the countertop is thick, solid, polished natural granite, almost black, with tiny grey and gold flecks. One single crack, thin as a pencil line and slightly jagged, runs through the stone from the near corner of the sink toward us, about as long as a forearm. It is a crack in stone: one line only, no branches, no web, no shards, nothing like broken glass. Somebody has tried to hide it. A thick, crooked stripe of chalky off-white filler paste has been smeared along the whole length of the crack, two fingers wide, completely the wrong colour for the near-black stone. It has dried matte and lumpy and stands up from the polished surface like old toothpaste, with finger marks in it and thin dry streaks wiped out over the shiny granite on both sides. Down the middle of the paste the crack has already opened again as one thin dark line. A short torn strip of blue painter's tape is still stuck to the stone next to it. All of this is dry and does not change during the shot.

EYES: on the bad repair on the stone in front of her, well below the lens, until she closes them. She never looks at the lens.

ACTING: what causes it: the man who did this repair is on the phone, telling her for the third time that it is fine. How she hides what she thinks: she stays polite and listens with her lips closed, her head a little tilted. The moment control slips: her eyes close, a long breath goes out through her nose, and her whole head sinks. Tired, dry and funny. No tears, no shouting, no big gestures. She does not speak, and her lips stay closed.

HER FACE is one solid, real face from first frame to last, with the same eyes, nose, mouth and jaw at every angle. It never stretches or changes shape.

THE WOMAN: a Black woman in her mid-fifties, ordinary and likeable, short natural curls going silver, fine lines round the eyes, no make-up. A mustard-yellow knitted cardigan with the sleeves pushed up, over a plain white T-shirt. No glasses, no jewellery except one thin plain ring. One plain black smartphone, held upright in the hand on the right side of the picture, flat against the ear on that side from the first frame to the last. Her other arm is bent, with the elbow standing on the granite on the left side of the picture and the hand free. She is alone.

THE PLACE: an ordinary American kitchen. The dark granite countertop runs away from us down the middle of the picture. A rectangular stainless-steel sink is set into it, with one simple chrome tap on its far side. Behind her, soft and quiet, pale grey-green cabinet doors and a cream wall. A folded grey dishcloth hangs over the edge of the sink. The rest of the countertop is clear: no food, no bottles, no boxes, nothing with a label.

THE TAKE, in one piece:
0-2 s. She is already leaning there, phone at her ear, listening, her eyes on the smeared repair. She gives one tiny slow nod, the polite kind. 
2-3 s. She lifts her free hand from the elbow, turns the palm up toward the repair for a moment, as if to ask it: fine? Her eyebrows go up a few millimetres.
3-4 s. Her eyes close. The free hand comes back to her and her forehead sinks slowly down into it, her fingers in her curls, her elbow firm on the stone.
4-6 s. She stays like that, face in her hand, phone still at her ear. Her shoulders rise once and sink. Nothing else happens. The take ends there.

RULES. Only live sound, as the phone on the shelf records it, without music: the quiet hum of a fridge, one drop from the tap into the steel sink, the knit of her sleeve on stone, her long breath out. Nobody speaks, no voice is heard from the phone, no narration. One woman, no one else, no second person in a reflection. One phone, always in the same hand. Her hands have five fingers each. The sink, the stone and the repair are solid and stay exactly where they are. Nothing falls, nothing breaks. No readable words and no logos anywhere. One unbroken take with no cuts, and the camera never moves.
```
