# Until He Noticed the Shine (Expert Stone Repair)

13.2 s reel, 9:16, 1080x1920, 30 fps. Based on #047: https://www.instagram.com/reel/DgIj_AOBsDy/

Robert lies flat on his belly on a stone floor and films a streak of sun with his phone. It looks silly. Then the beat drops and we see what he was after: six real slow-motion shots from our own jobs.

Same cuts on the same frames, same sound and same text style as the original.

## Timeline

| Time | Picture | Source | On-screen text | Sound |
|---|---|---|---|---|
| 0-4.8 s | One still phone shot at floor level: Robert on his belly, boots in the air, phone in both hands, floor machine behind him. The sun comes past the curtain, flares and lights a streak on the floor | Muse, round 1, take 2 (all 6 s at 1.25x) | Everything was fine until / he noticed the shine... | Quiet start of the original track, short gap at 4.6 s |
| 4.8-5.8 s | Steel wand pulls the water off a marble floor that mirrors the patio doors | Real, J159, 3.60-4.10 s | none | Beat drop at 4.87 s |
| 5.8-6.8 s | A yellow pad polishes wet dark marble with white veins; you see the line where the dull grey turns deep and dark | Real, J021, 10.20-10.70 s | none | Snare at 5.92 s |
| 6.8-7.87 s | Floor machine and the curved slurry trails behind it | Real, J200, 12.35-12.88 s | none | Bass hit at 6.95 s, a voice starts |
| 7.87-8.8 s | Yellow pad on black granite, the hanging lamps mirrored down the slab | Real, J233, 7.00-7.47 s | none | Snare at 8.0 s |
| 8.8-9.8 s | Cream marble with gold veins, ceiling lights mirrored in it | Real, J174, 0.20-0.70 s | none | Bass hit at 8.97 s |
| 9.8-10.9 s | Checkerboard entry and the finished marble floor behind it, doors and sky mirrored like water | Real, J305, 1.90-2.45 s | none | Snare at 10.0 s |
| 10.9-13.2 s | End card: logo, Natural stone repair & restoration, (702) 605-6528, License NV-0088050, Las Vegas, NV | builder | end card | The track runs on, on the beat, and fades out |

Cuts at frames 144, 174, 204, 236, 264 and 294, exactly like the original. The original's last 3 frames are black; here the last shot runs through them.

**Changed from the original on purpose**

- The text sits lower (1332-1500 px from the top, the original's at 1180-1370 px), so that it lies on the empty floor and never touches his hands or the phone.
- It says what he noticed ("the shine"), because that is our trade.

## What is generated, real or lifted

- **Generated:** only the first shot, the joke (Robert, the room and the floor in it).
- **Real job footage:** all six payoff shots, no generated stone. Only the speed and the colour are worked on, plus the wording of one wall print, see below.
- **Lifted:** only the sound of the original reel.

Notes on the real clips

- Only the last one (J305) shows a finished floor. The others show work going on, or stone with tape still at the edge, so do not call them "after" shots. Nothing in the reel says before or after.
- The marble in J021 is dark where it is wet. That is the work in progress, not the finished shine.
- No company name can be read in them. The man in J159 is one of the crew, not Robert.
- The wording of a wall print in the background of J159 is taken off in `slowmo.py`. Nothing on the floor is touched.
- J464 (steam on gold granite) was in the first cut. It came out because that kitchen belongs to #073.
- J233 is also in #152 and J305 in #040. Do not post those reels right after this one.

## Generation

Muse Video 2 (`muse_video_2_0`), 9:16, 6 s, 720p, 2 takes, **12 credits**. One round.

| Take | Job | Used |
|---|---|---|
| 1 | `ea88a2b3-b4f4-4732-8a55-098b375d2f4a` | No: fine picture, but his legs are mostly out of the frame, so the silly pose does not read, he hides the machine, and the patch of sun breaks up into an odd shadow at the end |
| 2 | `e6e68dc0-bd0f-4a23-a94b-615d3ed510ad` | Yes, complete: whole pose with the boots in the air, whole machine, steady face, glasses, hands and phone |

Reference (role `image_references`): Robert's character sheet `596eced0-0268-47f9-86e2-8c956321f3e4`. His element `robert-cap` is the tag in the prompt.

Muse delivers 24 pictures a second. The take has 144 pictures and the original's first shot is 144 frames long, so at 1.25x every picture is shown exactly once and nothing stutters.

### Prompt, round 1

```
A single continuous shot of 6 seconds with no cuts, one unbroken take, a plain phone video made by a workmate who has stood the phone on the floor: in an ordinary living room a stone floor repair man in his fifties lies flat on his belly on the stone floor and films one streak of sunlight on the stone with his own phone, as carefully as if it were a rare animal.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

HIS FACE is one solid, real, unchanging face from the first frame to the last: the same jaw, the same nose, the same mouth, the same square black glasses sitting level on the same nose. It never stretches, swells, melts or changes shape. He carries his head upright and level, chin a hand's width above the stone, never lying on its side and never pressed against the floor. It stays about three and a half metres away from the lens and hardly moves, so his features stay readable. Nothing covers his face: his phone is in front of him, not in front of his eyes.

THE LOOK: an ordinary present-day phone video, a little plain and a little clumsy, the kind a colleague takes to tease somebody. Nothing is staged, graded or lit for a camera. Honest exposure, true household colours, everything sharp from the near stone to the far wall, skin with pores, fine lines and light stubble, slight noise in the shadows. It is played completely straight, like something that really happened.

LIGHT: only the daylight that is really in the room. A wide sliding glass door stands at the back on the right, and the early sun is low behind it. At first the edge of a plain white curtain hides the sun and the room lies in soft even shade. Then the curtain stirs in the draught and the sun comes free: it flares in our lens as one small soft star, the air in front of the door gets a little hazy, and one long narrow streak of warm light lies on the stone, from the door, past the front of his phone, all the way toward us. The sun comes from beyond him: it draws a thin bright line along the peak of his cap, the rim of his glasses, the bridge of his nose and his knuckles, while the side of his face nearest us stays a little darker and can still be read.

COLOUR: beige stone, warm white walls, pale morning blue behind the glass, one sand-tan T-shirt, one black cap. Plain and ordinary. The only thing that shines is the streak.

LENS AND CAMERA: the phone stands upright on the floor with its lens ten centimetres above the stone and does not move at all: no pan, no tilt, no zoom, no shake. Its normal lens with natural human proportions, no stretching at the edges. The line where the floor meets the far wall runs just below the middle of the picture. THE WHOLE LOWER THIRD OF THE PICTURE IS EMPTY STONE FLOOR running toward us, tile after tile, with nobody and nothing on it except light. Above him there is a lot of plain wall and ceiling.

SPEECH: nobody speaks. His lips stay closed.

EYES: the whole time on the small screen of his own phone. He never looks at us and does not know that he is being filmed.

ACTING: completely straight. What causes the feeling: he was about to go back to work and the sun has just lit up the floor. He does not hide it, because he thinks he is alone: he is as serious as a wildlife photographer. The moment that shows it is tiny: he stops breathing, his eyebrows go up a few millimetres, and he creeps forward on his elbows by one hand's width, phone first, so as not to scare it away. No grin, no bulging eyes, no mugging, no cartoon face.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>. His face is exactly the face in the large left-hand portrait of @Image1: copy it precisely. Take his face, hair, build and clothes, never the grey studio, the poses or the three-panel layout. He is in his fifties, with short hair at the sides, square black glasses, and a plain black baseball cap that stays on his head the whole time, peak forward. A plain sand-tan crew-neck work T-shirt, dark charcoal canvas work pants, black leather work boots. He is the only person in the house.

HOW HE LIES: flat on his stomach, almost side-on to us, his head toward the right, his back and his legs stretched out behind him to the left, his boots just cut off by the left edge of the picture. He rests on both elbows. He holds one plain black phone sideways in both hands, its long lower edge resting on the stone, its back camera pointing to the right along the floor at the streak of light. He and his phone take up the left two thirds of the picture, just above the empty floor.

THE PLACE: an ordinary living room in a one-storey desert house, tidied up for a floor job: warm white walls, white baseboards, a sofa under a plain white sheet pushed against the far wall, the sliding glass door with one plain white curtain at the back on the right, a sand-coloured garden wall and pale sky behind the glass. The floor is made of big square beige stone tiles with thin grout lines, clean, with an ordinary soft satin finish. Two steps behind him, near the wall, a floor polishing machine is parked and switched off: a round grey motor housing, one wide round pad lying flat on the floor, one tall straight steel handle with a crossbar grip at the top, no brand.

THE TAKE, in one piece:
0-1 s. He already lies there, filming the plain floor, in the soft shade of the room. The curtain hides the sun.
1-2 s. The curtain swings a hand's width aside. The low sun comes free behind its edge and flares softly in our lens, and the long streak of light runs out over the stone.
2-5 s. He stops breathing. His eyebrows lift a little. Very slowly he creeps forward on his elbows by one hand's width and brings the phone closer to the light, his chin going down until it almost touches the stone.
5-6 s. He lies dead still and goes on filming. The take ends there.

RULES. Only live sound, as a phone on the floor records it, without music: the quiet hum of a house, the curtain, cloth sliding on stone. No voices, no narration. One man, no one else, no shadow and no reflection of a second person. There is one phone in his hands and one machine behind him, and neither doubles. Hands have five fingers. Clothes, cap, phone and machine are plain, and nothing in the room carries readable words or logos. His cap and glasses stay on. Nobody looks into the lens. One unbroken take with no cuts.
```

## The slow motion and the colour

`slowmo.py` in this folder cuts the six pieces out of the job clips at half speed. Phone clips have 30 pictures a second, so half speed alone would stutter. The script works out the pictures in between from the movement between two real neighbours (optical flow), at 720x1280. J021 exists only as a smaller file (478x850) and is scaled up; next to the others at full size it does not look softer. `tools/reel.py` only slows a clip down by repeating pictures, which is why this is a separate step.

All six have the same grade (a soft S-curve, 10% more colour, a light vignette). Only the brightness is set per clip, so that they match. The first shot has no grade: it should look like an ordinary phone clip.

## Sound

- `assets/audio/ref.wav` is the sound of the original reel: a quiet voice over a soft track, a short gap, then a slow, heavy beat with a hit about every second. The title is unknown.
- Under the end card the track goes on with its own earlier part (from 6.77 s). It repeats every 4.07 s, so the beat stays in time.
- **To clear before posting:** the rights to the track. The simple way is to post with the original reel's audio from Instagram and mute the file's sound.
- The sound of the generated clip and of the job clips is off.

## Rebuild

`assets/` and `out/` stay out of this public repo. The build needs:

| File | Where it comes from |
|---|---|
| `assets/clips/muse-r1-take-2.mp4` | Higgsfield job `e6e68dc0-bd0f-4a23-a94b-615d3ed510ad` |
| `assets/clips/real-1-...J159.mp4` to `real-6-...J305.mp4` | `python3 slowmo.py <folder with the job clips>` (J159, J021, J200, J233, J174, J305) |
| `assets/audio/ref.wav` | `ffmpeg -i <original reel> -vn -ac 2 -ar 48000 assets/audio/ref.wav` |

Then `python3 tools/reel.py campaigns/until-he-noticed-the-shine`.
