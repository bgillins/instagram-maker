# That quote seems fair now

Based on #155: https://www.instagram.com/reel/DgUDkrtxeDN/ (one locked shot, 8.2 s, a woman rolling paint onto a huge wall)

**Idea.** The original: she decided to paint the wall herself, and suddenly the painter's quote looks reasonable. Ours: she decided to polish the stone floor herself. One tile shines like a mirror, there are about a hundred dull ones to go, and when the film line about the 84 years comes she has sat back on her heels to look at the rest of the floor. Then she carries on.

Finished reel: `out/quote-seems-fair.mp4`, 10.5 s (8.2 s + end card), 1080x1920, 24 fps (the Muse take is 24 fps).

## Timeline

One shot, no cuts, camera locked off, like the original.

| Time (s) | Picture | Where it comes from | On-screen text | Sound |
|---|---|---|---|---|
| 0.0-4.4 | She kneels on an enormous dull stone floor and rubs one tile by hand. Only that tile shines: the lamp and the blue window stand upside down in it | Muse round 1, take 1, from 0 s | And suddenly that / quote from the stone guy / doesn't seem so unreasonable (first frame to last) | Original: instrumental of "My Heart Will Go On" |
| 4.4-5.5 | She slows down, stops and sits back on her heels | same take | same | The music dies away |
| 5.5-7.0 | She looks along the whole floor | same take | same | The film line, 5.72-7.58 |
| 7.0-8.2 | She bends down again and goes on with the same tile | same take, to 8.21 s | same | The sound of the film underneath, to 8.2 |
| 8.2-10.5 | End card (logo, what we do, phone, license) | tools/reel.py | End card | The last second rings out softly (`tail.wav`) |

Caption: TikTok Sans, semibold look (the medium cut with a 1.2 px white edge), white with a soft shadow, three centred lines, as in the original. In the original it lies in the middle of the picture; here the shining tile is there, so the caption sits on the empty dull floor just below it.

## Real clips and lifted parts

No real job footage and no picture from the original. Only its sound is lifted. The floor is generated, so this reel must never be shown as a real job or a before/after.

## Generation

Muse Video 2 (`muse_video_2_0`), 9:16, 9 s, 720p, two takes, no references attached. 18 credits.

| Take | Job | Credits | Used |
|---|---|---|---|
| 1 | `597cf746-3910-4a44-a8d8-5142854852bb` | 9 | **Yes**, 0-8.21 s. Straight grid, one shining tile, and she happens to sit back exactly when the music dies |
| 2 | `43104136-38e6-48e5-924f-7c6c6739851c` | 9 | No: the tiles are staggered and there are several shiny patches |

One round was enough.

## Sound

The original reel's own sound, 0-8.21 s, unchanged: an instrumental of "My Heart Will Go On" and then a line from the film Titanic. `tail.wav` is made from its last second and only plays under the end card.

**Clear before posting:** both the song and the film line belong to somebody. They need a licence for a business account, or the same audio attached inside Instagram if the account is allowed to use it.

## Rebuild

1. Put the original's sound at `assets/audio/ref.wav` (48 kHz stereo) and the Muse take at `assets/clips/quote-r1-take1.mp4`.
2. `python3 campaigns/quote-seems-fair/build_tail.py` (numpy; makes `tail.wav`)
3. `python3 tools/reel.py campaigns/quote-seems-fair`

## Prompt (take 1 used)

```
A single continuous shot of 9 seconds with no cuts, one unbroken take, filmed on a phone that stands locked off on a high shelf in a cleared-out family living room in the evening: a woman who decided to polish her own stone floor kneels at the right side of an enormous dull floor and rubs one single tile by hand in small circles. That one tile shines like a mirror, there are about a hundred more to go, and once she stops, looks out over all of them, and goes back to rubbing.

NO ON-SCREEN TEXT: no captions, no titles, no subtitles, no watermarks, no phone interface, from first frame to last.

THE LOOK: an honest, present-day home video from a good phone, the kind somebody props up on a shelf and forgets. Nothing is staged, graded or lit for a camera. True household colours, clean exposure, everything sharp from front to back, a trace of noise in the dark corners. It is played completely straight. Almost nothing happens, and that is the comedy.

THE PICTURE, the same in every frame. We look down from the shelf across the whole room. The top quarter of the picture is the far wall. Everything below it is floor: tile after tile after tile, running away from us to the far wall and out of the picture on the left. The woman kneels in the right third of the picture, about a third of the picture tall, and never comes further left. The one shining tile lies on the floor just left of her knees, a little below the middle of the picture. The centre and the left of the picture are empty dull floor.

THE FLOOR IS THE JOKE. Large square travertine tiles, each as wide as her shoulders, laid in a plain straight grid, never diagonal, never staggered. Thin, slightly darker grout lines: one set runs straight away from us to the far wall, the other crosses straight from left to right, like graph paper lying on the ground. Every line is ruler-straight from end to end and stands perfectly still in every frame. All the tiles are dull: dry, flat, chalky warm beige like unglazed clay, a little worn, with no shine and no reflection of the lamp or the window anywhere in them. All except one. The single tile right in front of her knees is finished. It is one complete square, exactly from grout line to grout line, with four sharp straight edges and four sharp corners, polished like still water: the warm lamp and the blue window stand upside down in it, bright and clear. The tiles around it are as dull as all the others, and the shine stops dead at the grout lines. One shining square in a field of about a hundred dull ones: it has to read at the first glance. It does not grow, spread or move.

LIGHT: only what is really in the room. One ordinary table lamp with a cream shade stands on the bare floor beyond her, warm and low. At the far left a wide glass door is full of deep blue evening. The lamp light comes across from beyond her and outlines her hair, her shoulder and her gloves, while her back, the side nearest us, stays a little darker but never black. The floor takes the light flat and soft. The light stays steady.

COLOUR: warm dull beige stone, cream wall, blue evening glass, a soft sage-green lounge set and one pair of bright yellow household gloves. Warm and ordinary.

LENS AND CAMERA: a phone standing upright on a shelf about two metres up, about three metres from her, tipped down over the room, its normal lens with natural proportions. Straight lines stay straight to the very edges of the picture. The camera is dead still for all 9 seconds: no pan, no tilt, no zoom, no shake, no refocusing. The framing of the first frame and of the last frame is identical.

EYES: on the tile under her hand. Once, for two seconds, on the far end of the floor at the left. Then on the tile again. Never on us. We see her from behind and a little from the side, her face turned away from us, so that we get no more than the edge of a cheek.

ACTING: dead serious and very small. What causes it: she had a price from a professional, thought she could do it herself, and has been on this one tile all day. How she hides it: she rubs on at the same tired, even pace, as if it were going well. The moment control slips: the hand slows down and stops, and her shoulders sink a few centimetres with one long breath while she looks at the rest of the floor. No head in her hands, no throwing of anything, no mugging.

THE WOMAN: an ordinary woman of about forty, average build, dark curly hair piled up in a loose knot on top of her head. Comfortable evening clothes: a loose sage-green long-sleeved top and matching wide trousers, bulky black knee pads strapped over the trousers, bright yellow household gloves, thick white socks. No jewellery. In her right hand a flat white hand pad no bigger than a bar of soap. She kneels on both knees, bent forward over the tile, her weight on her left hand.

THE PLACE: a big open living room in a one-storey family home, cleared for the job. A sofa covered with an old plain bedsheet is pushed against the far wall. Cream walls with nothing on them. Beside her on the floor a plain grey bucket, a heap of used rags and a small pile of worn white hand pads. The rest of the floor is bare.

THE TAKE, in one piece:
0-6 s. She rubs the shining tile with the pad: small, slow, steady circles, always inside that one tile. Her shoulder and her back rock gently with it. Nothing else in the picture moves.
6-8 s. Her hand slows down and stops. She sits back on her heels, the pad still in her hand, lifts her head and looks slowly along the whole length of the floor to the far wall at the left. Her shoulders sink.
8-9 s. She bends forward again, sets the pad on the same tile and goes on with the same small circles. The take ends there.

RULES. Only live sound, as the phone records it, without music: the soft dry scrape of the pad going round on stone, her breath, a quiet house in the evening. Nobody speaks. She is the only person, and nobody else enters. The bucket, the lamp and the sofa stand still. Two hands in yellow gloves, one pad. The bucket, the walls and the sheet are plain: no words, no labels, no pictures anywhere. The grid of the floor never bends, swims or changes. One unbroken take with no cuts, and the camera never moves.
```
