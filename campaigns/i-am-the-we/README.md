# I'm the "We" (Expert Stone Repair)

11.7 s reel, 9:16, 1080x1920. Based on #050: https://www.instagram.com/reel/DfSz6_YJZ_-/

The boss promises the client that "we" can polish the whole floor by hand. The camera walks past him to the young helper, who is standing on a huge worn floor with one small pad in his hand. He is the "we".

Same joke, same one-take camera move and same caption timing as the original. Nobody speaks.

## Timeline

| Time | Picture | Source | On-screen text | Sound |
|---|---|---|---|---|
| 0-3.7 s | Robert at the right edge, side view, talks to a client we never see and waves an arm over the room. The helper stands far behind him. Robert slides out of the frame at 3.2 s, his last hand at 3.7 s | Muse, round 1, take 2 | My boss telling the client / not to worry, we’ll polish / the whole floor by hand (0-4.87 s) | Song from the original reel |
| 3.7-5.4 s | The helper alone on the floor, the camera keeps walking in | same take | none from 4.87 to 5.4 s | Song |
| 5.4-9.4 s | He looks at the small pad and feels it, gives a worried sideways look, then lifts his eyes to the ceiling | same take | Me worrying because I’m / the “we” (5.4-9.4 s) | Song, cut off mid-line like the original |
| 9.4-11.7 s | End card: logo, Natural stone repair & restoration, (702) 605-6528, License NV-0088050, Las Vegas, NV | builder | end card | The song's quiet opening again, faded out |

No cuts, as in the original. The caption times are the original's own (off at 4.867 s, back at 5.400 s).

**Changed from the original on purpose**

- The captions sit at 200 px from the top, the original's at 325 px, so that they never touch Robert's cap or the helper's hair.
- The label is drawn as a shape (the `html` of each text in `spec.json`), so it has the original's rounded inner corners. Font: TikTok Sans 800, 59 px, lines 70 px apart.
- A light grade (a soft S-curve and 10% more colour, the `grade` in `spec.json`), because the raw take was a touch flatter than the original.
- 24 pictures per second, the rate Muse delivers. At 30 every fourth picture would be shown twice and the walk would stutter.

## What is generated, real or lifted

- **Generated:** the whole picture (Robert, the helper, the house, the floor). It is a joke about the work and shows no result of a real job.
- **Real job footage:** none.
- **Lifted:** only the sound of the original reel.

## Generation

Muse Video 2 (`muse_video_2_0`), 9:16, 10 s, 720p, 2 takes, **20 credits**. One round.

| Take | Job | Used |
|---|---|---|
| 1 | `5e71f015-3507-43f7-8344-f62d2cbd091b` | No: good picture, but Robert's cap rises into the caption and the pad has left the frame at the end |
| 2 | `d473f1e2-b7fe-4233-ad79-ec00fcc1df4b` | Yes, 0-9.4 s at normal speed: face, glasses, cap and hands hold, the caption stays clear, and the pad is still in the picture when he looks up |

References, in this order (role `image_references`):

1. Robert's character sheet `596eced0-0268-47f9-86e2-8c956321f3e4`. His element `robert-cap` is the tag in the prompt.
2. The young helper's sheet `3cacc1df-5e34-4d4c-9221-8e37192921da`, made for `campaigns/boss-walks-by`. Used again so that the crew member is the same person in both reels. It cost nothing here.

### Prompt, round 1

```
A single continuous shot of 10 seconds with no cuts, one unbroken take, a real phone video filmed by a workmate on a job in a big empty house: close to us at the right edge the boss cheerfully promises a customer something about the enormous stone floor, then the camera walks slowly past him to the young helper who stands behind him with one tiny polishing pad in his hand and understands that he is the one who will be doing all of it.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

BOTH FACES ARE SOLID AND REAL. The boss has one unchanging face from the first frame until he leaves the picture: the same jaw, the same nose, the same mouth, the same square black glasses sitting level on the same nose, at every angle and in every movement. It never stretches, swells, melts or changes shape. His head never comes toward the lens and the lens never comes closer to his face than a metre and a half: he stays rooted on his spot and simply slides out over the right edge of the picture while we walk past him. The helper's face is just as solid: the same young man from far away to close.

HEADROOM: both men are framed low. The whole top third of the picture is always empty: only plain cream wall and ceiling are there. No head, no cap and no hand ever rises into it, not at the start and not at the end, when the helper is close.

THE LOOK: an ordinary present-day video shot on a good phone by somebody on the crew, for a laugh. Nothing is staged, graded or lit for a camera. Honest exposure, true colours, everything crisp from two metres to the far wall, skin with pores, fine lines and light stubble, stone dust on the clothes, slight noise in the shadows, the windows a little too bright. The comedy is played completely straight, like something that really happened.

LIGHT: only the daylight that is really in the room. A row of tall bare windows stands far away at the back and one more tall window is on the left, outside the picture. Late-morning desert light comes across both men from beyond them, never from our side. It catches the edge of the boss's cap, the rim of his glasses, the bridge of his nose and his forearms, while the side of his face nearest us stays a little darker. The same light lies along one side of the helper's face, on his copper hair, his eyebrow and the bridge of his nose. Their eyes can always be read. The light stays steady.

THE FLOOR IS DULL, and that matters. It is old, worn-out marble without any shine: dry, chalky, flat as unglazed clay, with a greyer worn path down the middle and faint scuffs. It gives back no mirror images, no bright reflections and no glossy highlights, only a soft pale haze where the window light falls on it. It looks like weeks of work.

COLOUR: bone-coloured stone, cream walls, pale daylight, one sand-tan T-shirt, one grey T-shirt, copper hair, one small white pad. True and ordinary.

LENS AND CAMERA: a phone held upright a little above the men's eye level and tilted slightly down, so the floor fills the lower half of the picture and runs away behind them. Its normal 50mm-equivalent lens with natural human proportions, never the wide lens, no stretching at the edges. The camera makes one slow move: for three seconds it almost stands still, about five metres from the helper, then it walks slowly and evenly forward in a straight line, past the boss on our right side, and ends about one and a half metres in front of the helper. Small natural footstep sway, steady hands. No zoom, no pan away, no whip, no circling. Nothing of the person filming is ever seen.

SPEECH: none that can be understood. While he is in the picture the boss talks in a low friendly murmur, his mouth small and in side view. The helper never speaks and his lips stay closed.

EYES: the boss looks only at the customer, who stands outside the picture on the left and is never seen, not even a hand or a shoulder. The helper first looks the same way, at the customer outside the left edge, then out over the floor, then at the pad, and last up at the ceiling. Nobody ever looks into the lens.

ACTING: completely straight. The boss is relaxed, friendly and very sure of himself. The helper has just heard the promise. What causes the feeling: the floor is enormous, the pad is tiny, and there is only him. How he hides it: the customer is still standing there, so he keeps a small polite smile. The moment control slips: the smile fades, his lips press together, his eyebrows lift a few millimetres, he swallows. It is quiet, dry and real, worried and not miserable. No bulging eyes, no gaping mouth, no mugging, no cartoon face.

THE BOSS is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>. His face is exactly the face in the large left-hand portrait of @Image1: copy it precisely. Take his face, hair, build and clothes, never the grey studio, the poses or the three-panel layout. He is in his fifties, with short hair at the sides, square black glasses, and a plain black baseball cap that stays on his head the whole time. A plain sand-tan crew-neck work T-shirt, dark charcoal canvas work pants, black leather work boots. Both his hands are empty.

THE HELPER is the man in @Image2: take his face, his hair, his build and his clothes, never the studio, the poses or the three-panel layout. He is twenty-seven, tall and lanky, with thick curly copper-red hair, freckles, a short reddish beard, no cap and no glasses. A plain heather-grey crew-neck T-shirt with pale stone dust on it, sand-khaki work pants with black knee pads, brown work boots. In his right hand, held in front of his stomach from the first frame to the last, is one small round white polishing pad, no bigger than a drink coaster. His left arm hangs down and that hand is empty. He looks nothing like the boss.

THE PLACE: an enormous, completely empty great room in a one-storey desert house. Plain cream walls, white baseboards, a high plain ceiling, tall bare windows far away at the back with pale sky behind them, and one wide square opening through which the same floor runs on into the next empty room. The whole floor is big square bone-coloured marble tiles with faint grey veins and thin grout lines, hundreds of them, running away from us in straight rows for about twenty-five metres. The helper stands alone in the middle of all that stone and looks small on it. One white plastic bucket stands on the floor a few steps behind him. No furniture, no boxes, no machines, no other tools.

THE TAKE, in one piece:
0-3 s. The camera almost stands still. At the right edge of the picture, about two and a half metres from us, the boss stands in side view facing left, seen from his cap down to his thighs. He is already talking and smiling to the customer outside the left edge. His near arm sweeps slowly across the whole width of the floor, palm open, then both hands open in an easy, no-problem gesture. Behind him in the middle of the picture, small and seen from his hair to his boots, the helper stands still with the little white pad in his hand and a small polite smile.
3-5 s. The camera starts to walk slowly forward past the boss. His cap, his shoulder and last his open hand slide out of the picture over the right edge, and before the end of the fifth second he is gone and does not come back. The helper is now seen from his knees up, alone in front of the endless floor. His smile is fading.
5-6 s. The camera keeps moving slowly in. The helper's eyes leave the customer and travel out over the floor, along the rows of tiles to the far windows.
6-8 s. His eyes come down to the little pad. He lifts it in front of his chest, turns it over once with his fingers and looks at it. He swallows.
8-10 s. Now we are close: his head and chest fill the lower two thirds of the picture, the pad still in front of his chest, the pale floor wide behind him. He lifts his eyes slowly up to the ceiling, lips pressed together, and lets a long breath out through his nose. The take ends there.

RULES. Only live sound, as the phone records it, without music: the low murmur of the boss in a big empty room, a soft echo, quiet footsteps on stone, one breath. No narration. Exactly two men are seen, the boss and the helper, and no one else, no shadow and no reflection of the person filming. There is one pad and it never leaves the helper's hand, never doubles and never grows. Hands have five fingers. Clothes, cap and walls are plain, and nothing in the room carries readable words or logos. The boss's cap and glasses stay on. Nobody looks into the lens. One unbroken take with no cuts.
```

## Sound

- `assets/audio/ref.wav` is the sound of the original reel: a slow, emotional pop vocal. Going by the words it is “Like a Prayer”, probably a slowed version or a cover.
- **To clear before posting:** the rights to the song. The simple way is to post with the same track from Instagram's own music library and mute the file's sound.
- The clip's own generated sound is off.

## Rebuild

`assets/` and `out/` stay out of this public repo. The build needs:

| File | Where it comes from |
|---|---|
| `assets/clips/muse-r1-take-2.mp4` | Higgsfield job `d473f1e2-b7fe-4233-ad79-ec00fcc1df4b` |
| `assets/audio/ref.wav` | `ffmpeg -i <original reel> -vn -ac 2 -ar 48000 assets/audio/ref.wav` |

Then `python3 tools/reel.py campaigns/i-am-the-we`.
