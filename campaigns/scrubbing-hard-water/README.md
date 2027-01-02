# Scrubbing the hard water off

Based on #033: https://www.instagram.com/reel/Dgkk8E9RAll/

**Idea.** First the dream: a calm hand glides a sponge over a stone shower wall, and the hard-water marks simply disappear. Then, exactly on the drop of the song, "How it actually goes": two giant film monsters fight, and one rams a whole tree into the other's mouth. In the original the calm part is a toddler who sits still while his teeth are brushed.

Final: `out/scrubbing-hard-water.mp4`, 12.37 s, 1080x1920, 30 fps, -14 LUFS.

## Timeline

| Time | Picture | Where it comes from | On-screen text | Sound |
|---|---|---|---|---|
| 0.0-5.97 s | Locked close shot, soft daylight. A hand glides a blue sponge slowly over light polished stone, the chalky marks are gone wherever it has been | Muse, round 2 | "How I imagine myself / scrubbing the hard water off" (small, black, thin white edge) | Original reel sound, the light part |
| 5.97-8.93 s | Hard cut to black, film picture in the middle: the ape monster rams a tree into the lizard monster's mouth | The original reel itself (film clip) | "How it actually goes" (white serif, just above the picture) | The drop, exactly on the cut |
| 8.93-10.07 s | Cut inside the film clip: closer view of the same fight | same | same text | same |
| 10.07-12.37 s | End card: logo, "Put the sponge down. We can help.", phone, license | `tools/reel.py` | "Put the sponge down. / We can help." | The song carries on, on the beat and a little quieter, and fades out |

## What is real, generated, lifted

- **Generated:** the calm shot. The stone and the clean wall are not one of ESR's results and must not be called one.
- **Real clips:** none. The job footage was searched for a calm wiping shot of a shower wall, and there is none so far. If one is ever filmed (locked camera, 6 s, light stone, empty upper third), it can replace the first clip without any other change.
- **Lifted from the original reel:** the film clip, 4.1 s, cut out without the original's caption, and the sound.

## Muse prompts

Model Muse Video 2 (`muse_video_2_0`), 9:16, 7 s, no references attached.

### Round 2, used: 1 take, 7 credits

Job `af96def8-3523-45c5-9ee7-cc2b80173067`. A sponge instead of a brush, lighter stone, slower hand. Hand, marks and reflection are natural and the wall is clean just before the cut.

```
A single continuous shot of 7 seconds with no cuts, one unbroken take, a real phone video somebody made in her own bathroom on a quiet morning: a hand glides a soft wet sponge slowly over a polished stone shower wall, the chalky white hard-water marks simply disappear under it, and it is the easiest, most peaceful job in the world.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

THE CAMERA NEVER MOVES. The phone stands on a small stand and nobody touches it. From the first frame to the last the joints between the tiles and the shower valve stay on exactly the same spot in the picture: no zoom, no pan, no tilt, no drift, no shake. Only the hand with the sponge moves.

THE LOOK: an ordinary present-day home video shot on a good phone. Nothing is staged, graded or lit for a camera. Bright, honest exposure, true household colours, the stone crisp and real with its fine veins and tiny pits, skin with pores, small creases at the knuckles and faint veins on the back of the hand. Calm and clean, and a little dreamy only because the morning is so quiet.

LIGHT: only what is really in the room. Soft, bright morning daylight from one frosted window outside the picture on the right. It fills the whole wall, lies on the polished stone as one wide, pale, milky shine, and catches the knuckles, the edge of the thumb and the wet rim of the sponge, while the side of the hand nearest to us stays a little darker and warm. The light stays steady.

COLOUR: very light ivory stone, almost as pale as a white door, with soft cream and pale honey veins; one light blue sponge; brushed nickel; warm skin. Light, clean and friendly. No dark areas, no brown.

LENS AND FRAMING: a phone held upright by the stand at chest height, straight in front of the wall, about seventy centimetres away, so the joints run level and upright. Its normal 50mm-equivalent lens with natural proportions, never the wide lens, no stretching at the edges. The wall fills the whole picture. The upper third is nothing but calm, plain, light stone that nobody touches. The hand with the sponge is in the middle of the picture. At the right edge, in the lower half and only partly in the picture, a plain round shower valve in brushed nickel with one small lever. A few clear water drops hang on the stone below it.

THE STONE: large rectangular tiles of polished light ivory marble with very thin, even joints. In the middle of the wall, over an area as wide as two hands, the stone is dull under a thin chalky white film: dried white drip lines and small round water spots, the kind hard tap water leaves behind. Everywhere else the stone is clean and shines.

THE HAND AND THE SPONGE: one hand and forearm of an ordinary woman of about forty come in from the lower left. The hand lies flat and relaxed on a plain soft bath sponge, rectangular, light blue, one single colour, about as large as her palm, its whole underside on the stone. We see the back of the hand, four fingers lying loosely side by side on the sponge and the thumb along its edge. Short plain nails, no polish, no ring, no watch, the sleeve of a light grey sweatshirt pushed up to the elbow. Five fingers, one hand, real weight. Of the woman we see nothing else.

THE ONE THING THAT HAPPENS: the sponge glides over the stone as slowly as if it were stroking a sleeping cat. There is no pressure, no effort, no scrubbing and no foam. Wherever the sponge has been, the chalky film is simply gone and the stone is clear, a little wet and shining, and it stays clear.

THE TAKE, in one piece:
0-3 s. From the very first frame the hand is already on the wall and moving. The sponge glides from left to right through the chalky marks in one long, slow, straight stroke and never leaves the stone. Behind it a wide clean path of shining stone appears.
3-6 s. Without lifting and without hurrying, the sponge sinks a hand's width lower and glides back from right to left at the same slow speed, and the rest of the marks is gone too.
6-7 s. The sponge comes to rest on the clean stone and the hand lies still on it. The daylight lies on the wall like on still water. The take stops there.

RULES. Only live sound, as the phone records it, without music: the soft hush of a wet sponge on smooth stone, one slow drop of water, a quiet room. Nobody speaks. One hand, one sponge, no other person, no reflection of a face or of a phone in the stone. Nothing falls, nothing is sprayed, no bottles, no brushes. The sponge keeps its size, its colour and its shape the whole time. The valve and the sponge are plain, and nothing carries words or a logo. The tiles and their joints stay straight and never change. Slow, calm, even movement from beginning to end. One unbroken take with the camera dead still.
```

### Round 1, rejected: 2 takes, 14 credits

Jobs `0ea0fef8-84db-4ce0-84b4-22315a1152c0` and `bcccefcb-0ee0-4855-b02d-3fbfa22a52a9`. Muse turned the bristles of the brush towards the camera and gave the brush a second row of bristles on the wall side. The hand also jerked back quickly in the middle, which broke the calm.

```
A single continuous shot of 7 seconds with no cuts, one unbroken take, a real phone video somebody made in her own bathroom on a quiet morning: a hand strokes a soft wooden brush slowly over a polished stone shower wall, the chalky white hard-water marks simply disappear under it, and it is the easiest, most peaceful job in the world.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no phone interface, no recording icons, from first frame to last.

THE CAMERA NEVER MOVES. The phone stands on a small stand and nobody touches it. From the first frame to the last the joints between the tiles and the shower valve stay on exactly the same spot in the picture: no zoom, no pan, no tilt, no drift, no shake. Only the hand with the brush moves.

THE LOOK: an ordinary present-day home video shot on a good phone. Nothing is staged, graded or lit for a camera. Honest exposure, true household colours, the stone crisp and real with its fine veins and tiny pits, skin with pores, small creases at the knuckles and faint veins on the back of the hand. Calm and clean, and a little dreamy only because the morning is so quiet.

LIGHT: only what is really in the room. Soft, bright morning daylight from one frosted window outside the picture on the right. It comes across the wall from the side, lies on the polished stone as one wide, pale, milky shine, and catches the edge of the thumb, the knuckles, the wooden handle and the tips of the bristles, while the side of the hand nearest to us stays a little darker and warm. The light stays steady.

COLOUR: light warm beige stone with soft cream and honey veins, pale beech wood, cream bristles, brushed nickel, warm skin. Light, clean and friendly. No dark areas.

LENS AND FRAMING: a phone held upright by the stand at chest height, about seventy centimetres from the wall and a little to the left, so that we look at the wall at a slight angle and can see the bristles bend softly where they touch the stone. Its normal 50mm-equivalent lens with natural proportions, never the wide lens, no stretching at the edges. The wall fills the whole picture. The upper third is nothing but calm, plain, light stone that nobody touches. The head of the brush is in the middle of the picture. At the right edge, in the lower half and only partly in the picture, a plain round shower valve in brushed nickel with one small lever. A few clear water drops hang on the stone below it.

THE STONE: large rectangular tiles of polished light beige marble with very thin, even joints. In the middle of the wall the stone is dull under a thin chalky white film: pale dried drip lines and small round water spots, the kind hard tap water leaves behind. Everywhere else the stone is clean and shines.

THE HAND AND THE BRUSH: one hand and forearm of an ordinary woman of about forty come in from the lower left and hold a simple wooden bath brush: a long straight handle of pale beech wood, and at its end an oval head full of soft cream bristles. She holds the handle lightly near its middle, the way one holds a large paintbrush, the thumb on top and the four fingers curled loosely under it. Short plain nails, no polish, no ring, no watch, the sleeve of a light grey sweatshirt pushed up to the elbow. Five fingers, one hand, real weight. Of the woman we see nothing else.

THE ONE THING THAT HAPPENS: the brush glides over the stone as slowly as if it were brushing a sleeping cat. There is no pressure, no effort and no foam. Wherever the bristles have been, the chalky film is simply gone and the stone is clear, a little wet and shining, and it stays clear.

THE TAKE, in one piece:
0-3 s. From the very first frame the brush is already on the wall and moving. It glides from left to right through the chalky marks in one long, slow, straight stroke. Behind it a wide clean path of shining stone appears.
3-6 s. Without lifting, the brush sinks a little lower and glides back from right to left just as slowly, and the rest of the marks is gone too.
6-7 s. The brush drifts on over the clean stone in a soft curve. The daylight lies on the wall like on still water. The take stops there.

RULES. Only live sound, as the phone records it, without music: the soft hush of bristles on smooth wet stone, one slow drop of water, a quiet room. Nobody speaks. One hand, one brush, no other person, no reflection of a face or of a phone in the stone. Nothing falls, nothing is sprayed, no bottles, no cloth. The brush keeps its size and its shape the whole time. The valve and the brush are plain, and nothing carries words or a logo. The tiles and their joints stay straight and never change. Natural speed, calm hand. One unbroken take with the camera dead still.
```

## Edit

- Calm shot: seconds 0-5.97 of the take at normal speed, slightly brightened. One big water drop that fell strangely slowly from the valve is taken out first (command below).
- Film clip: placed where the original has it, full width, 575 to 1345 px from the top, on black.
- Part 1 text: TikTok Sans. Part 2 text: Playfair Display, made narrower, close to the original's serif. Both are simply there, no animation, as in the original.

## Sound, and what to clear before posting

- The original reel's sound, 0-10.07 s: "Pedro" (Raffaella Carrà, the 2024 techno remix by Jaxomy and Agatino Romero). Under the end card seconds 7.68-9.98 play once more.
- **To clear, the song:** a licence for a business post, or post it with the song chosen from the app's own music library.
- **To clear, the film clip:** two monsters from a 1962 Japanese monster film ("King Kong vs. Godzilla", Toho). It is a well-known meme, but the rights are not ours.

## Rebuild

`REEL` is the downloaded reference reel. Run in this folder:

```
# 1. the calm take without the slow drop
ffmpeg -i assets/clips/muse-r2-take1.mp4 -an -filter_complex "[0:v]format=yuv444p,split=3[a][b][d];[b]crop=60:352:634:916,tmedian=radius=12,setpts=PTS+3/24/TB[c];[d]crop=28:28:639:889,tmedian=radius=12,setpts=PTS+3/24/TB[e];[a][c]overlay=634:916:enable='between(n,70,116)':eof_action=pass[f];[f][e]overlay=639:889:enable='between(n,74,79)':eof_action=pass,format=yuv420p" -c:v libx264 -crf 9 -preset veryfast assets/clips/take-no-drop.mp4
# 2. the film clip without the original's caption
ffmpeg -ss 5.9667 -i REEL -an -frames:v 123 -vf "crop=1440:1026:0:766,scale=1080:770:flags=lanczos" -c:v libx264 -crf 10 -preset veryfast assets/clips/film-clip-from-reel-033.mp4
# 3. from the top folder of the repo
python3 tools/reel.py campaigns/scrubbing-hard-water
```

Not in git: everything in `assets/clips/` and `assets/audio/` (Muse takes from the jobs above, the film clip, the sound of the reference reel) and `out/`.
