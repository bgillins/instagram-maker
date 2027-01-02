# Stop, look at this stone

Based on #040, https://www.instagram.com/reel/DfYkTBkRRLk/

The original is a builder's voice going "hey, stop, stop, stop, look at this, this, this ... and this", with every word on a new view of one house. Here every word sits on a different real surface the crew has finished. Floors, counters and vanities take turns, and the mirror floor behind the checkerboard entry comes last.

## Timeline

| Time | Picture | Job clip | Text on screen | Sound |
|---|---|---|---|---|
| 0.00-1.60 | Cream slab with gold and black veins, ceiling lights mirrored | J469 | "Heeeeeyyy" typed, then "Stop!" three times in three places | hey, stop, stop, stop |
| 1.60-2.27 | Black island, a pendant bulb mirrored in it | J419 | "Look at" | look at |
| 2.27-3.00 | Cream tile floor with black diamonds | J436 | "This" | this |
| 3.00-3.60 | Dark vanity top with white veins, close | J063 | "This" | this |
| 3.60-4.27 | Gold granite, a whole window mirrored | J416 | "This" | this |
| 4.27-4.83 | White vanity with gold veins, black tap | J390 | "This" | this |
| 4.83-5.43 | Beige counter, chandelier mirrored | J047 | "This" | this |
| 5.43-6.03 | Floor with the pool doors mirrored, husky outside | J393 | "This" | this |
| 6.03-6.73 | Cream and brown granite island with sink | J019 | "This" | this |
| 6.73-8.87 | Checkerboard entry, cream floor mirroring sky and doors | J305 | "Aaaaaanndddd" typed, then "This" | aaaand this |
| 8.87-10.67 | End card | | logo, phone, license | silent |

The cuts fall on the same frames as in the original. The last shot stays 0.27 s longer.

## What is real, lifted or generated

- All ten pictures are real job footage. Nothing is generated, 0 credits, so there are no prompts.
- The voice is lifted from the original reel.
- Only clips the catalogue lists as finished were used. J469 and J436 are not in the catalogue yet; they were checked by eye and look finished. J324 (the same black island) and J099 (a bath floor) were dropped because they were filmed before and during the work.
- The reel does not call anything a before or after, because most of these jobs have no matching before clip.

| Clip in this folder | Job clip | Original file |
|---|---|---|
| marble-slab-gold-black-veins.mp4 | J469 | marble-restoration-showpiece.mp4 |
| black-island-bulb-mirrored.mp4 | J419 | 00000414-VIDEO-2026-05-21-21-44-05.mp4 |
| floor-black-diamonds.mp4 | J436 | 00000475-VIDEO-2026-05-21-21-47-37.mp4 |
| dark-vanity-top-close.mp4 | J063 | 00000627-VIDEO-2026-08-21-17-03-39.mp4 |
| gold-granite-window-mirrored.mp4 | J416 | -0000530-VIDEO-2026-02-27-14-18-14.mp4 |
| white-vanity-gold-veins.mp4 | J390 | 00000418-VIDEO-2026-05-21-21-44-33.mp4 |
| counter-chandelier-mirrored.mp4 | J047 | -0000015-VIDEO-2026-07-20-18-41-00.mp4 |
| floor-pool-doors-husky.mp4 | J393 | 00000480-VIDEO-2026-05-21-21-47-46.mp4 |
| granite-island-sink.mp4 | J019 | 00000608-VIDEO-2026-08-21-17-03-36.mp4 |
| entry-mirror-floor-sky-original.mp4, and the repaired copy entry-mirror-floor-sky-smooth.mp4 | J305 | 00000217-VIDEO-2026-05-21-21-42-40.mp4 |

## Sound to clear

The voice belongs to the original creator (or to a meme they used). Ask them, use Instagram's own "use this audio" on the original reel, or have someone at the shop record the same words. There is no music.

## Rebuild

```
python3 tools/reel.py campaigns/stop-look-at-this-stone
```

- `assets/audio/ref.wav` is the sound of the original: `ffmpeg -i <original> -vn -ac 2 -ar 48000 ref.wav`
- The phone dropped three frames in the last shot (J305, at 1.78-1.88 s and 2.42 s), which made the camera hop. They are filled in from their neighbours, nothing else in the picture is changed:
  `python3 fill_dropped_frames.py assets/clips/entry-mirror-floor-sky-original.mp4 assets/clips/entry-mirror-floor-sky-smooth.mp4 0.94 3.2` (run inside this folder)
- Start the slab clip (J469) at 0.91 s or later: its first 0.87 s is one frozen frame. It is zoomed to 1.25 because blue masking film shows at the lower left.
- The lettering is Instrument Serif (SIL Open Font License, from `@fontsource/instrument-serif`). It is not in `tools/fonts`, so it is embedded in the first text of `spec.json`; the other texts only name it.
- The slab and the white vanity are graded slightly darker so the pale letters read. The shots where the camera stood still get a small push in.
