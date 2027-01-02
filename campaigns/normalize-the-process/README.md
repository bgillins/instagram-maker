# Normalize posting the process

Based on #152: https://www.instagram.com/reel/Df3R8OCNKm9/

**Idea.** Four small, quiet words sit in the middle of the picture for the whole reel. Behind them, eight real job clips flash by on the fast notes of the song, everything stops dead on one wide shot of two men at a black island, and then the same eight clips play longer on the beat. No claim and no pitch: a stone repair company showing what its days look like. The cut is the original's, frame for frame; only the trade has changed.

Video: `out/normalize-the-process.mp4`, 12.3 s (10.0 s like the original, plus the end card). Nothing was generated. Credits: 0.

## Timeline

Text from the first frame to 10.0 s, never moving: **Normalize / posting / the / process**, one word per line.

| Time (s) | Frames | Picture | Comes from | Sound |
|---|---|---|---|---|
| 0.00 | 0 | black, only the words | plain colour | song starts, fast notes |
| 0.03 | 1-3 | taping plastic around a cooktop | J334 | fast notes |
| 0.13 | 4-7 | drawing a vein by hand on dark marble | J016 | |
| 0.27 | 8-11 | polishing pad on dark granite | J240 | |
| 0.40 | 12-15 | long roller on the front steps | J046 | |
| 0.53 | 16-19 | polishing a stone border next to river stones | J425 | |
| 0.67 | 20-23 | two men at the black island | J233 | |
| 0.80 | 24-27 | marble floor, big floor machine in front | J225 | |
| 0.93 | 28-31 | man from behind at a white counter | J442 | |
| 1.07 | 32-35 | vein by hand | J016 | |
| 1.20 | 36-39 | taping | J334 | |
| 1.33 | 40-43 | polishing pad | J240 | |
| 1.47 | 44-47 | roller | J046 | |
| 1.60 | 48-51 | stone border | J425 | |
| 1.73 | 52-99 | **hold:** two men at the black island | J233, 0.2-1.8 s | the song stops dead, then the voice comes in |
| 3.33 | 100-127 | marble floor, floor machine in front | J225, 1.6-2.5 s | the beat starts |
| 4.27 | 128-150 | white counter from behind | J442, 0.6-1.4 s | beat |
| 5.03 | 151-173 | polishing pad on granite | J240, 1.0-1.8 s | beat |
| 5.80 | 174-215 | roller on the front steps | J046, 0.0-1.4 s | beat, voice |
| 7.20 | 216-257 | drawing the vein | J016, 1.6-3.0 s | beat, voice |
| 8.60 | 258-276 | taping the cooktop | J334 | beat |
| 9.23 | 277-299 | stone border | J425, 1.85-2.6 s | beat |
| 10.00 | 300-368 | end card (logo, phone, licence) | builder | the last bar of the song runs on, fades out |

## Prompts

None. Every picture is real job footage.

## Real clips used

| Clip | File in `assets/clips/` | What it shows |
|---|---|---|
| J334 | `J334-taping-around-the-cooktop.mp4` | crew member taping plastic around a cooktop |
| J016 | `J016-drawing-a-vein-by-hand.mp4` | vein drawn with a fine pen on dark marble |
| J240 | `J240-polishing-pad-on-dark-granite.mp4` | pad on dark granite under a work light |
| J046 | `J046-rolling-a-coat-on-the-front-steps.mp4` | long roller on curved front steps |
| J425 | `J425-polishing-the-stone-border.mp4` | kneeling man polishing a stone border |
| J233 | `J233-two-men-at-the-black-island.mp4` | two men at a black island, floor covered |
| J225 | `J225-rinsing-the-marble-floor.mp4` | wand on a marble floor, floor machine in front |
| J442 | `J442-polishing-the-white-counter.mp4` | man from behind, polishing under a work light |

Two things to know before recutting:

- **J334:** the patch on the cap shows an old phone number. That one line is softened in our copy (see "How to rebuild"). The company name on the patch stays.
- **J046:** use only 0.0-1.5 s. Later in the clip the camera tilts up and the house number comes into view.

## Look

- One warm brown grade on all eight clips, measured against the original shot by shot (in `spec.json`, `grade`).
- The words are set in Amiri Regular (free licence, SIL OFL), the same letters, size and place as in the original. The font is not in `tools/fonts`, so a small version with only these letters is built into the text in `spec.json`.

## Sound

The sound of the original reel: a cut from Electric Light Orchestra, "Last Train to London". The original stops dead at 10.0 s, so the last bar (1.95 s) is repeated under our end card.

**To clear before posting:** this is a commercial song. Add it from Instagram's own music library when you post (business accounts may not see it there), or get a licence. Do not use this file in a paid ad without one.

## How to rebuild

The clips, the sound and the render stay out of git (see `.gitignore`). With them in place:

```
cd /home/user/instagram-maker && python3 tools/reel.py campaigns/normalize-the-process
```

Sound (the original, then its last bar twice more):

```
ffmpeg -i original-152.mp4 -vn -ac 2 -ar 48000 -c:a pcm_s16le original-152-sound.wav
ffmpeg -t 10 -i original-152-sound.wav -ss 8.0364 -t 1.9636 -i original-152-sound.wav -ss 8.0364 -t 1.9636 -i original-152-sound.wav \
  -filter_complex "[0][1]acrossfade=d=0.012:c1=qsin:c2=qsin[a];[a][2]acrossfade=d=0.012:c1=qsin:c2=qsin" \
  -c:a pcm_s16le original-152-sound-with-two-extra-bars.wav
```

Cap patch in J334: frames 40-92 (at 30 fps) were written out, and a strip of about 60 x 15 px over the phone line got a 4 px Gaussian blur with a soft edge. Centre of the strip (x, y in the 960 x 1280 picture), straight lines in between: frame 40 (370,133), 44 (395,141), 48 (402,160), 52 (395,182), 56 (388,195), 60 (382,206), 64 (376,213), 68 (376,218), 72 (372,219), 76 (368,219), 80 (367,221), 84 (355,226), 88 (350,226), 92 (343,225).
