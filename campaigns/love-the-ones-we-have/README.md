# We love the ones we have

Based on #088: https://www.instagram.com/reel/DeEJPmdNkri/ (a couple out of renovation money walk round their tired house pretending to adore it, 12.0 s)

**Idea.** The original works because everyone has talked themselves into loving something they cannot afford to change. Ours: a homeowner has just had a quote for new countertops, so today she adores the old ones. She strokes a dull, ring-marked stone top like a beloved dog, spins round to show off the kitchen, and hides a chip under her hand with a very convincing smile. The end card answers the joke: the ones you have can be restored.

Finished reel: `out/love-the-ones-we-have.mp4`, 12.0 s (9.73 s + end card), 1080x1920, 30 fps, -14.0 LUFS.

## Timeline

Cuts on the same frames as the original (95, 181, 292).

| Time (s) | Picture | Where it comes from | On-screen text | Sound |
|---|---|---|---|---|
| 0.00-3.17 | Across the peninsula: she bends low over the stone, strokes it across the pale rings, rises and looks along it with a proud smile | Muse round 1, take 1, from 1.00 to 4.17 s | The caption, all the way through | "Ooh, this is nice" |
| 3.17-6.03 | The back of her curly hair, then she spins round, mouths the one word and throws her arms wide | same take, 4.47 to 7.34 s, 1.08x zoom | same | "Girl," at 4.62 s, on her lips |
| 6.03-9.73 | From behind at the sink: she pats the chipped edge, covers it with her hand and gives a polite smile over her shoulder | same take, 8.63 to 12.33 s, 1.12x zoom | same | "this all just you right here?" 6.6-8.0 s, "Okay." 8.5-9.3 s |
| 9.73-12.03 | End card (logo, headline, phone, what we do, license) | tools/reel.py | Good news. The ones you have can be restored. | silence |

Caption, one fixed column in seven lines like the original: When the / quote for new / countertops is / starting to / look like we / love the ones / we have. TikTok Sans ExtraBold, white, soft shadow, no outline. It sits about 180 px lower than in the original so that it never touches her face; the two zooms are there for the same reason.

The original has a fourth shot with a line about roaches. It is left out, and the end card takes its place.

## Real clips and lifted parts

No real job footage and no picture from the original. Only its sound is lifted. The woman, the kitchen and the stone are generated, so nothing in this reel may be shown as a real job or a real result.

## Generation

28 credits, one round of video. The original reel was not uploaded anywhere.

| What | Model | Job | Credits | Used |
|---|---|---|---|---|
| Still A | Seedream 5.5 (picked by auto), 9:16 | `8480b86e-c997-49c8-ba6e-bb9cbbe8bc60` | 1 | **Yes**, as @Image1 for the video: the chip by the sink is in the picture and more of the room shows |
| Still B | same | `9fe95410-642d-46b9-80c6-5dd6f7f25472` | 1 | No: fine, but a tighter view of the room |
| Take 1 | Muse Video 2 (`muse_video_2_0`), 9:16, 13 s, 720p | `16dd702a-aaab-456e-aa20-bf03b3883760` | 13 | **Yes**, all three shots: her head stays high in the frame, her word falls on the cut's rhythm, and both open hands can be seen |
| Take 2 | same | `901c3d88-eb55-4cb4-a038-eaee9c12bcbd` | 13 | No: clean as well, but her face is in the middle of the frame where the caption has to go, and the word comes too early |

### Prompt for the still (2 pictures, no reference)

```
A real, unposed vertical photo taken on a good modern phone by someone standing in an old family kitchen. A homeowner in her mid-forties stands on the far side of the kitchen peninsula, facing us, both palms resting flat on its stone top, looking down at the stone with a small fond smile, as if it were an old dog. We look slightly down at her from across the peninsula: her head is near the top of the picture, her body is in the middle, and the stone top fills the whole lower third of the picture, close to us and in sharp focus.

THE WOMAN is an ordinary, likeable neighbour, about forty-five: warm olive skin with fine lines round the eyes, brown eyes, thick curly dark brown hair with a few grey strands, loose, down to her shoulders, no visible make-up. She wears a plain deep teal knitted cardigan, buttoned up, with the sleeves pushed to the elbows, and mid-blue jeans. No jewellery, no watch, no glasses, nothing in her hair.

THE COUNTERTOPS are real stone: old dark brown marble with a few thin cream veins and a rounded old-fashioned edge. Their polish is long gone. The top is cloudy and dull, with fine scratches, one big worn matt patch where the shine has rubbed away, and seven or eight pale, chalky rings the size of a drinking glass, some of them overlapping, clearly visible from two metres away.

THE KITCHEN was built around 1992. It is clean and cared for, but tired. Honey oak cabinets with arched raised-panel doors, the varnish worn pale around small brass knobs, one door hanging slightly crooked. Small beige square wall tiles. Behind her, under a window with a short ruffled curtain in faded cream, a steel sink with an old tap is set into the same dark brown marble, and the front edge of that counter has one pale chip the size of a thumb beside the sink. On the right an almond-coloured electric stove with a matching hood. A boxy ceiling light with a yellowed plastic cover. A dish towel, a wooden spoon jar, nothing fancy.

LIGHT: soft late-morning daylight from the window behind her left shoulder, edging her curls and her cheek, and the slightly yellow ceiling light filling the rest. The side of her face nearest us stays a little darker and warm. True household colours, skin with pores and fine lines, slight noise in the shadows, everything a little ordinary. Not a fashion photo, not an advertisement, no retouching, no filter.

She is the only person. Hands have five fingers. Nothing in the room carries readable words. No text, no watermark, no border.
```

### Prompt for the video, round 1 (two takes of 13 s, still A attached as an image reference)

```
A 13-second sequence of three shots with hard cuts, real phone video from a couple's playful home account, filmed by the husband, who is never seen or heard: in their tired early-nineties kitchen, a homeowner who has just had a shock quote for new countertops goes round acting as if she adored the dull, ring-marked old ones.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

FRAMING, the most important rule, in all three shots: her whole head is in the top quarter of the picture, close to the top edge, in every frame. Her body fills the middle. Her hands and the worn stone are in the bottom third. To get this, the phone is held a little higher than her head and tilted down at her and at the counter, and it moves with her: when she is bent low we are already looking down on her, and when she rises the phone rises with her. Her head never sinks to the middle of the picture.

THE LOOK: an ordinary present-day home video shot on a good phone on a weekday morning. Nothing is staged, graded or lit for a camera. Honest exposure, true household colours, crisp focus on her face and on the stone, skin with pores and fine lines, slight noise in the shadows. The comedy is played completely straight.

LIGHT: only what is really in the room. Late-morning daylight comes through the window over the sink, and a boxy ceiling light with a yellowed plastic cover fills the rest. We film her from the shadow side: the window is beyond her, so the daylight comes across from behind, edges her curls, her cheekbone, the bridge of her nose and her forearms, and lies as a long pale reflection on the worn stone, where every ring shows up as a dull pale circle. The side of her face nearest us is a little darker and warm, but her eyes and her smile can always be read. The light stays steady.

COLOUR: honey oak, dark brown stone, beige tiles, a yellow-cream stove, and one deep teal cardigan.

LENS AND CAMERA: a phone held upright, its normal lens with natural proportions, never the wide lens, no stretching at the edges. A relaxed husband films: gentle handheld breathing, half a beat behind her, small real steps. Every shot starts in one place and ends in another. No zoom, no whip pan.

SPEECH: one single word in the whole clip, in shot 2. She says "Girl," long, breathy and delighted, stretched over one full second, and her lips shape it clearly. In shot 1 and shot 3 nobody speaks and her mouth stays closed.

EYES: in shot 1 they stay on the stone. In shot 2, as soon as she has turned, they are on the man filming, straight at us, on purpose. In shot 3 they are on the edge of the counter, then straight at us over her shoulder, and they stay on us until the end.

ACTING: what causes it: the quote hurt, so today they have decided to love what they have. How she hides it: she behaves like a guest who is being shown a dream kitchen, tender, then thrilled, then politely convinced. The moment control slips: at the very end the polite smile stays on a moment too long and her eyebrows stay up. A warm, ordinary woman having fun with her own house. Nothing grotesque: no bulging eyes, no gaping mouth, no cartoon face.

THE WOMAN is the woman in @Image1. Copy her exactly: her face, her warm olive skin with fine lines, brown eyes, thick curly dark brown hair with grey strands, loose to her shoulders, the plain deep teal knitted cardigan, buttoned, sleeves pushed to the elbows, the mid-blue jeans. No jewellery, no watch, no glasses, nothing in her hair. She is the same in all three shots. She is the only person we see.

THE PLACE is exactly the kitchen of @Image1, in all three shots: honey oak cabinets with arched raised-panel doors and brass knobs, small beige wall tiles, a short ruffled cream curtain over the window, the steel sink under it, a yellow-cream electric stove with a matching hood, the boxy ceiling light, and the big stone peninsula in the middle of the room. All the countertops are the same old dark brown marble with thin cream veins, dull and cloudy, finely scratched, covered with pale chalky rings the size of a drinking glass, some overlapping, clearly visible from two metres away. The front edge of the counter beside the sink has one pale chip the size of a thumb. The rings and the chip are part of the stone and never move, fade or change.

THE SHOTS:
Shot 1, 0-4 s. Across the peninsula, looking down over it at her: the ring-marked marble fills the bottom of the picture, close and sharp. She is already bent low over it from the far side, her face turned three quarters to the right, and strokes the stone with her flat open palm, two long, slow, tender strokes straight across the pale rings, the way you stroke a beloved old dog. Then she rises slowly, her fingertips the last thing to leave the stone, and stands there looking along the counter from one end to the other with a small proud nod. The phone rises with her.
Shot 2, 4-8 s. Close behind her: the back of her curly hair and her teal shoulders fill the picture. For the first second and a half she walks away from us into the kitchen, between the sink counter on the left and the ring-marked peninsula on the right, and we follow and slow down. Then, in one light, quick turn, she spins round to face us, curls swinging, her whole face lit up, and says: "Girl," while both arms fly open wide, palms up, to show off the entire kitchen. We have stopped two metres from her: she stands there from the top of her head to her knees, arms wide, worn counters on both sides of her, oak cabinets and the old stove behind her. She holds the pose and beams.
Shot 3, 8-13 s. She stands at the sink counter under the window with her back to us, turned a little to the left. We are one step behind her, looking down past her arm at the front edge of the stone. Her right hand glides along the worn edge, finds the pale chip beside the sink and pats it twice, kindly. At 10 s she turns only her head and looks at us over her shoulder with a polite, convincing, closed-lipped smile and one small nod, while her hand stays flat on top of the chip and hides it. She holds that smile on us, a little too long, until the very end. The phone takes half a step closer and stops.

RULES. Only live sound as the phone records it, without music: her palm sliding over stone, soft footsteps on tile, the hum of an old refrigerator, her one word. No narration, no voice-over, no second voice. Hands have five fingers. Her hair and clothes never change. Nothing falls, nothing breaks. There is nothing readable anywhere in the room. One woman, no one else, exactly three shots and two hard cuts.
```

## Sound

Original reel sound: a viral recording of one woman's comedy voice, no music. We use its first 9.45 s from the start and stop in the pause before the next line. The sound of the generated clip is off.

To clear before posting: it is a real person's voice and we do not know who recorded it. Get permission from the owner, or post with the same sound picked inside the app if it is offered to business accounts there. Do not run it as an ad before that is settled.

## Rebuild

`python3 tools/reel.py campaigns/love-the-ones-we-have`

Needs `assets/clips/r1-take1.mp4` (job above) and `assets/audio/ref.wav` (the sound of the original reel, 48 kHz stereo). Neither is in git.
