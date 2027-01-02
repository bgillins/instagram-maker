# Hearing a pan land on the counter

Based on #096: https://www.instagram.com/reel/DgVUDGkCfEc/ (a dad bursts in, "Me hearing my kids fighting:", then one meme clip per child)

**Idea.** A homeowner hears something heavy land in the kitchen, bursts through the door and stands there with one arm out, waiting for an explanation. Then everybody involved gets a meme clip: the countertop screams in the desert, the husband calmly looks away, and the pan is a wrestler flying off the top rope. The end card answers the only thing we can help with: "We can fix the countertop."

Finished reel: `out/hearing-a-pan-land.mp4`, 16.6 s (14.3 s like the original + end card), 1080x1920, 30 fps, -14 LUFS.

## Timeline

All cuts are on the original's own frames (137, 181, 243, 363, 429 at 30 fps).

| Time (s) | Picture | Where it comes from | On-screen text | Sound |
|---|---|---|---|---|
| 0.00-4.57 | She comes through the kitchen door, two fast steps, stops dead, one arm out, palm up, mouth open, and holds it. The corner of a white marble counter is close to the lens | Muse round 1, take 2, 0-4.57 s, moved down 290 px with its own ceiling extended above it | Me hearing a pan / land on the counter: | Song intro, strings only. She plants her feet on the deep hit at 2.0. Drum pick-up at 4.2 |
| 4.57-6.03 | Desert, wide: a woman on her knees howls at the sky | Lifted from the original | The countertop: | The beat drops, the verse starts at 4.7 |
| 6.03-8.10 | Same scene, close: the scream | Lifted | The countertop: | Verse |
| 8.10-12.10 | Talk-show guest, perfectly calm, then turns his whole head away | Lifted | My husband: | Verse |
| 12.10-14.30 | Wrestler on the top rope jumps, flies across the ring, lands | Lifted, cropped tighter so the league logo and a white phone bar are out of the picture | The pan: | Verse, stops after the same word as the original |
| 14.30-16.60 | End card: logo, "We can fix the countertop.", phone, what we do, license | tools/reel.py | End card | The string intro comes back exactly four bars later, so it stays in time, and fades out |

Labels: black TikTok Sans (medium weight with a 1.5 px edge, which gives the original's semi-bold) on white rounded boxes, same sizes as in the original. The first label is on two lines because ours is longer.

## Real clips and lifted parts

No real job footage. The three meme clips and the whole sound are lifted from the original reel, without its labels. The woman, the door and the marble corner are generated: no damaged stone is shown, and nothing here is a real job.

## Generation

Muse Video 2 (`muse_video_2_0`), 9:16, 6 s, 720p, two takes, no references attached. One round, 12 credits in all.

| Round | Job | Credits | Used |
|---|---|---|---|
| 1, take 1 | `88c83511-162c-4162-8a8c-ab7215cef398` | 6 | No: clean, but she looks worried instead of "are you serious" |
| 1, take 2 | `c4d9a553-d3e1-4525-a0e1-0cc9f5360e31` | 6 | **Yes**, 0-4.57 s: the better face, the whole open hand stays in the picture, and she stops exactly on the deep hit |

Both takes put her head higher than asked, where the label has to go. The camera is locked and the top of the picture is plain ceiling, so the take was moved down and the ceiling extended (command below) instead of paying for a second round.

## Sound

The original reel's own sound, 0-14.3 s, unchanged: the song "Gangsta's Paradise" (Coolio featuring L.V.), the intro and the start of the first verse. Checked for the seconds used: no swear words, no slurs. Under the end card the strings from 2.28-4.6 s play once more. The generated clip is muted.

**Clear before posting**

- The song is a commercial release. It needs a licence for a business account, or the same audio attached inside Instagram if the account is allowed to use it.
- The three meme clips belong to others and show real people: a scene from a TV drama, a talk-show clip, a TV wrestling clip.

## Rebuild

1. `ORIGINAL.mp4` is the original reel (1080x1920, 30 fps). It is not in the repo. Muse take 2 goes to `assets/clips/door-r1-take2.mp4`.
2. From this folder:

```
ffmpeg -i ORIGINAL.mp4 -vn -ac 2 -ar 48000 assets/audio/ref.wav

ffmpeg -i assets/clips/door-r1-take2.mp4 -filter_complex "[0:v]scale=1080:1920:flags=lanczos,split[a][b];[a]crop=1080:84:0:0,vflip,scale=1080:290:flags=bicubic,gblur=sigma=5,noise=alls=3:allf=t[t];[b]crop=1080:1630:0:0[m];[t][m]vstack[v]" -map "[v]" -an -t 5 -c:v libx264 -crf 13 -preset veryfast -pix_fmt yuv420p assets/clips/door-extended.mp4

ffmpeg -i ORIGINAL.mp4 -vf "trim=start_frame=137:end_frame=243,setpts=PTS-STARTPTS,crop=1080:1038:0:441" -an -c:v libx264 -crf 12 -pix_fmt yuv420p assets/clips/meme-desert-scream.mp4
ffmpeg -i ORIGINAL.mp4 -vf "trim=start_frame=243:end_frame=363,setpts=PTS-STARTPTS,crop=1080:1004:0:459" -an -c:v libx264 -crf 12 -pix_fmt yuv420p assets/clips/meme-looking-away.mp4
ffmpeg -i ORIGINAL.mp4 -vf "trim=start_frame=363:end_frame=429,setpts=PTS-STARTPTS,crop=880:758:200:566,scale=1080:930:flags=lanczos" -an -c:v libx264 -crf 12 -pix_fmt yuv420p assets/clips/meme-flying-wrestler.mp4
```

3. From the repo root: `python3 tools/reel.py campaigns/hearing-a-pan-land`

## Prompt, round 1 (take 2 used)

```
A single continuous shot of 6 seconds with no cuts, one unbroken take, from a homemade family comedy clip filmed on a phone that stands on the corner of a kitchen counter: a woman has just heard something heavy land in her kitchen, she bursts in through the hallway door, stops dead, throws one arm out with the palm up and waits for somebody to explain.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

HER FACE IS ONE SOLID, REAL FACE from the first frame to the last: the same eyes, nose, jaw and mouth at every angle and in every movement. It never stretches, swells or changes shape. Her head never comes close to the lens: the nearest she gets is two metres.

THE LOOK: an ordinary present-day home video shot on a good phone. Nothing is staged, graded or lit for a camera. Honest exposure, true household colours, crisp focus on her, skin with pores, freckles and fine lines, slight noise in the shadows, a little natural motion blur on the door and on her arm when they move fast. The comedy is played completely straight, like something that really happened.

LIGHT: only what is really there. Late-morning sun comes through the half-open slats of a window blind far off to the left of the picture and lays a few soft, pale stripes over the door and the wall. The hallway behind the door has its own daylight and is brighter than the kitchen, so she arrives out of a bright doorway. In the kitchen the daylight reaches her from the left, and the side of her face on the right of the picture stays a little darker and warm, still easy to read. The light stays steady.

COLOUR: cream walls, a white door, pale oak floor, soft grey veins in white marble, and only two strong colours in the whole picture: her faded royal-blue T-shirt and her copper hair.

LENS AND CAMERA: the phone stands upright on the counter, leaning against something, at the height of her ribs and tipped up a few degrees, the way people set a phone down to film themselves. It does not move at all: no pan, no tilt, no zoom, no shake, from first frame to last. The stillness is the point: everything that moves is her. Normal lens with natural proportions, never a wide lens, no stretched edges. The polished corner of the countertop, white marble with soft grey veins, reaches into the bottom left corner of the picture, close and slightly out of focus. The door stands about three metres away. The whole top third of the picture is only plain ceiling and bare wall above the door, empty in every frame: even when she is nearest to us there is a wide gap of empty wall above her hair.

EYES: she looks past the camera at the kitchen behind it, at a spot high and to the right of the lens, as if the accident had happened behind the phone. While she holds the pose her eyes move slowly from that spot to a second one to the left of the lens, at the height of a standing person, and stay there. She never looks into the lens.

ACTING: what causes it: from the next room she has just heard a very heavy bang on her countertop, and she was gone for one minute. How she carries it: she does not shout, she wants an explanation. It shows in the body: chin pushed forward, eyebrows pulled together in the middle, mouth hanging half open, shoulders up, one breath in that does not come out. Real disbelief from a tired, funny person, not rage. No bulging eyes, no cartoon face, no tears. She says nothing: her mouth hangs open but no word comes out, and her lips do not form words.

THE WOMAN: about forty-five, ordinary and likeable, medium height, soft build, freckled fair skin, no make-up, shoulder-length copper-red hair with a little grey at the temples, tied back in a loose low ponytail with strands falling out, as if she had been lying on a sofa. A plain faded royal-blue T-shirt without any print, loose light-grey sweatpants with a white drawstring, bare feet. No glasses, no jewellery except one thin plain ring, nothing in her hands. She is alone in the picture.

THE PLACE: the end of a lived-in American kitchen, with the door to the hallway. A plain white door with two flat panels and a black lever handle, hinged on the right side of the picture and opening toward us. A white door frame. A cream wall with one light switch on the left of the door. On the right the tall plain side of a light oak cupboard. Behind the door a short bright hallway with another white door. Nothing hangs on the walls, nothing is broken, nothing lies on the floor.

THE TAKE, in one piece:
0-1 s. In the very first frame the door is already swinging open toward us and we see a slice of her in the gap: half a face, a blue sleeve, one hand on the black handle. She shoves the door wide open to the right and comes through the doorway in one fast stride, already looking past the camera.
1-2 s. Two more quick steps toward us on bare feet and she stops dead, a little right of the centre, framed from the middle of her thighs up, her hair a good way below the top third of the picture.
2-3 s. The arm on the left side of the picture shoots out to the side, away from her body, to shoulder height, the forearm a little raised, the palm turned up and open, the fingers relaxed, the whole hand inside the picture. The other arm drops to her side.
3-6 s. She freezes like that and holds it to the end: arm out, palm up, mouth half open. Only three small things move: her eyes go from the right to the left, her head turns a few degrees after them, and her open hand gives one small shake, as if to ask: well? Then nothing. The take ends while she still stands there with her arm out.

RULES. Only live sound, as the phone on the counter records it, without music: the door handle, the door swinging and bumping softly against its stopper, quick bare feet on wood, one sharp breath in, then the quiet hum of a fridge. Nobody speaks, no narration. One woman, no one else, no child, no animal, no second person in a reflection. One door that stays open, one light switch, solid walls. Her hands have five fingers each and are empty. Nothing falls, nothing breaks, no pan and no broken thing is seen. No readable words and no logos anywhere. One unbroken take with no cuts, and the camera never moves.
```
