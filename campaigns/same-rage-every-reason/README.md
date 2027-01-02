# Same rage, every reason

Based on #180: https://www.instagram.com/reel/Dfr62UGOjWN/ (one two-second clip of a tradesman slamming his cap down, looped eight times, 16.0 s)

**Idea.** The original: a man storms at the camera and slams his cap on the ground, and the same clip comes back eight times with a new reason each time. The reasons cancel each other out, and then the sentence itself runs out. Ours: the stone guy strides out of his garage, whips the towel off his shoulder and slaps it on the driveway. He is just as angry when the marble gets cleaned with vinegar as when it gets cleaned without. At the end only "When" is left. The captions are about marble, never about a customer or a company.

Finished reel: `out/same-rage-every-reason.mp4`, 18.3 s (16.03 s + end card), 1080x1920, 30 fps.

## Timeline

The same two seconds eight times, hard cuts on the same frames as the original (61, 121, 181, 241, 301, 361, 421). The towel lands 1.77 s into every loop, on the slap that is in the original sound.

| Time (s) | Picture | Where it comes from | On-screen text | Sound |
|---|---|---|---|---|
| 0.00-2.03 | He stands in the open garage with a hand on his hip, strides at us, whips the white towel off his shoulder, slaps it on the driveway and turns away to the right | Muse round 1, take 2, from 0.27 to 2.81 s, 1.25x speed | When the marble gets cleaned / with vinegar | Original reel sound (light jazz), slap at 1.77 |
| 2.03-4.03 | the same clip | same, from 0.31 s | When the marble gets cleaned / without vinegar | slap at 3.77 |
| 4.03-6.03 | the same clip | same | When the marble was / never sealed | slap at 5.78 |
| 6.03-8.03 | the same clip | same | When the marble was / sealed 9 times | slap at 7.78 |
| 8.03-10.03 | the same clip | same | When the marble has / one water ring | slap at 9.78 |
| 10.03-12.03 | the same clip | same | When the marble has / zero water rings | slap at 11.78 |
| 12.03-14.03 | the same clip | same | When the marble | slap at 13.79 |
| 14.03-16.03 | the same clip | same | When | held chord, slap at 15.79, hard stop |
| 16.03-18.33 | End card (logo, what we do, phone, license) | tools/reel.py | End card | The first phrase of the same tune once more, in tempo, from 16.3 s |

Captions: Sofia Sans Condensed Medium (`assets/fonts`, open licence, the closest match to the original's story font; it is built into `spec.json`), white with a soft shadow, centred, no outline. As in the original the letters grow as the sentence gets shorter. They sit over his legs and the garage, never over his face.

## Real clips and lifted parts

No real job footage and no picture from the original. Only its sound is lifted. The man, the garage and the marble slab on the rack are generated, so nothing in this reel may be shown as a real job.

## Generation

Muse Video 2 (`muse_video_2_0`), 9:16, 5 s, 720p, three takes, one round. 15 credits. References: the element `robert-cap` (`1a89e934-7c31-4bbb-a549-84c15930b0af`) in the text and his character sheet (`596eced0-0268-47f9-86e2-8c956321f3e4`) as @Image1.

| Take | Job | Credits | Used |
|---|---|---|---|
| 1 | `6b82d70b-44f5-43f6-98e0-5f009f49584a` | 5 | No: the towel crosses in front of his face and he stops to bend down |
| 2 | `ca2f0e0b-2ee1-44dc-9a59-edfa14bce4f2` | 5 | **Yes.** He never stops walking, face, cap and glasses stay solid and in view, the towel lands flat at 2.5 s |
| 3 | `dc99058d-6ec4-427b-9834-5349dfcc2cfb` | 5 | No: he bends so deep that the cap hides his face |

One round was enough.

## Sound

The original reel's own sound from first to last frame: a light comic jazz instrumental (title not confirmed) with a slap mixed in every two seconds. Under the end card the first phrase of the same tune plays again, placed on its beat. The sound of the Muse clip is off.

**To clear before posting:** the music comes from the original reel. Use it through the original audio on Instagram if it is offered there for a business account, or swap it for a licensed light jazz piece and put a towel slap at 1.77 s and then every two seconds.

## Rebuild

1. Download take 2 from Higgsfield (job id above) as `assets/clips/r1-take2.mp4`.
2. Put the sound of the original reel in `assets/audio/original-reel-sound.wav` (48 kHz stereo).
3. `python3 tools/reel.py campaigns/same-rage-every-reason`

To change a caption, edit `texts` in `spec.json`. The long block of letters in the last caption is the font.

## Prompt, round 1 (takes 1, 2 and 3)

```
A single continuous shot of 5 seconds with no cuts, one unbroken take, an ordinary phone video from a small tripod on a driveway: a stone repair man in his fifties comes storming out of his open garage, whips the white towel off his shoulder, slaps it down flat on the concrete and marches out of the picture, completely fed up.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

HIS FACE IS THE MOST IMPORTANT THING IN THE PICTURE. It is one solid, real, unchanging face from the first frame to the last: the same jaw, the same nose, the same closed mouth, the same square glasses sitting level on the same nose, at every angle and in every movement. It never stretches, swells, melts or changes shape, not even while he swings his arm. His whole body, from the top of his cap to the soles of his boots, stays inside the picture until he walks out at the side. He is never closer to the lens than four metres. His cap and his glasses stay firmly on his head the whole time.

THE LOOK: an ordinary present-day home video, shot on a good phone that a man at work has propped up. Nothing is staged, graded or lit for a camera. Honest exposure, true colours, crisp focus on him, skin with pores and fine lines, a little stone dust on his work pants, slight noise in the shade of the garage. The comedy is played completely straight, like something that really happened.

LIGHT: only the sun and what it bounces off. Afternoon desert sun stands on the left and lights the whole driveway; inside the garage it is cool and dark. He begins in the shade and steps out into the sun. The sunlight comes across from the left side of the picture, from slightly beyond him, and catches the edge of his cap, the rim of his glasses, the bridge of his nose, one cheek, his forearm and the white towel, while the other side of his face stays a little darker, filled by soft light bouncing up from the pale concrete. His eyes can always be read under the peak of the cap. The light stays steady.

COLOUR: sand-coloured stucco, pale grey concrete, deep shade inside the garage, a clear blue sky, one bright white towel. Warm and ordinary.

LENS AND CAMERA: a phone held upright on a small tripod at hip height, six metres from the garage opening, using its normal 50mm-equivalent lens with natural proportions, never the wide lens, no stretching at the edges. The camera is dead still: it never moves, pans, tilts, zooms or shakes. The open garage stands in the middle of the picture, the roof edge and a strip of blue sky above it, and the bare concrete of the driveway fills the bottom third. In the garage opening the man is a little under half the height of the picture. Where he slaps the towel down he is about two thirds of its height, cap to boots.

THE TOWEL: one plain white cotton work towel, slightly damp, about as long as his arm. At the start it hangs over his right shoulder, the shoulder on the left side of the picture. There is only ever one towel. It stays in one piece, moves like real heavy cloth, lands flat on the concrete half a metre in front of his boots with one flat slap, and stays exactly where it lands.

EYES: on the ground in front of him, on the spot where the towel is going to land. On his way out, straight ahead, past the right edge of the picture. Never into the lens.

ACTING: what causes it: he has just heard one more thing about marble that he did not need to hear. He says nothing. His lips are pressed together, his eyebrows are low over the glasses, he breathes out hard through his nose and his shoulders are up. It is the temper of a decent, tired working man who takes it out on a towel: dry and funny, never frightening. No shouting, no open mouth, no bared teeth, no clenched fists, no cartoon face.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>. His face is exactly the face in the large left-hand portrait of @Image1: copy it precisely. Take his face, hair, build and clothes, never the grey studio, the poses or the three-panel layout. He is in his fifties, solidly built, with short hair at the sides. He wears square black glasses, a plain black baseball cap, a plain sand-tan crew-neck T-shirt with nothing printed on it, dark charcoal canvas work pants and black leather work boots. He is the only person.

THE PLACE: the driveway and the open garage of a plain single-storey house in the desert: sand-coloured stucco walls, a low tiled roof, a clean pale concrete driveway with one straight joint across it. The wide garage door is rolled all the way up. Inside, in the shade, a tall polished slab of white marble with soft grey veins leans on a wooden rack against the back wall, next to a plain workbench, two plain buckets and a stack of folded canvas cloths. No vehicle, no signs, no house number, no lettering anywhere.

THE TAKE, in one piece. From his first step to the slap it is fast, all in about two seconds:
0-1 s. He stands in the shade just inside the garage opening, square to us, weight on one leg, left hand on his hip, right hand up on the towel on his shoulder. He stares at the ground. He breathes out through his nose, and goes.
1-2 s. Three fast heavy strides straight toward us, out of the shade into the sun, his boots loud on the concrete.
2-3 s. On the third stride his right hand pulls the towel off his shoulder and up over his cap, where it opens out bright white against the dark garage, and in the same swing his arm comes down and slaps it flat on the concrete in front of his boots. He bends a little with the swing, his face still toward us.
3-4 s. He does not stop to look at it. He straightens up, turns to the right and marches out through the right edge of the picture, arms swinging.
4-5 s. Nobody. The open garage, the empty driveway and the white towel lying flat in the sun.

RULES. Only live sound, as the phone records it, without music: his boots on concrete, one flat cloth slap, a little desert wind, a dog far away. Nobody speaks, no narration. One man, nobody else, no reflection of anybody else. Hands have five fingers. The towel is the only thing that leaves his hands. Nothing breaks, nothing falls over, nobody is hurt. The marble slab, the rack, the workbench and the buckets stand still the whole time. Nothing in the picture carries readable words. One unbroken take with no cuts.
```
