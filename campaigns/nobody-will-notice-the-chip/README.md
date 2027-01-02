# Nah, nobody will even notice that chip

Based on #139: https://www.instagram.com/reel/DgwqYGmxhwZ/ (a renovation site, a soothing line from "someone", then a woman with steam coming off her head)

**Idea.** Somebody waves away the damage: "Nah, nobody will even notice that chip." We look straight at two real chips that nobody could miss. Then "Me:" and the original's street clip, where steam seems to pour out of a woman's head. She is the homeowner we side with, so nothing makes fun of her.

Finished reel: `out/nobody-will-notice-the-chip.mp4`, 12.1 s (9.83 s + end card), 1080x1920, 30 fps.

## Timeline

The two cuts sit on the original's frames (53 and 123).

| Time (s) | Picture | Where it comes from | On-screen text | Sound |
|---|---|---|---|---|
| 0.00-1.77 | A chip in a quartz bar top (grey in the work light), hand-held, with a very small push in | Real job clip J235, from 1.0 s | 👤: / Nah, nobody will even notice / that chip | Original music from its first frame |
| 1.77-4.10 | A thumb-sized chip broken out of a white marble vanity edge, small push in | Real job clip J395, from 1.3 s | same label, does not move | Music, soft thuds at 1.9 and 2.25 |
| 4.10-9.83 | The woman crossing the street with steam behind her head, landscape clip on black, one take | Lifted from the original, 4.1 s to its end | Me: | Music, thud just after the cut, as in the original |
| 9.83-12.13 | End card: logo, Natural stone repair & restoration, (702) 605-6528, License NV-0088050, Las Vegas, NV | tools/reel.py | end card | The last chord rings out |

**Changed from the original on purpose**

- The original's bust emoji and colon stand loose above its label and half behind it. On white marble they would disappear, so here they are the first line of the label.
- The label stays where the original has it. The crops of both job clips keep the chip just above it, so the text never covers the chip.
- The original has no end card and its music stops dead. The last second now rings out like in a large hall (`tools/ring-out.py`).

## Real clips and lifted parts

- **Real job clips:** J235 (`J235.mp4`) and J395 (`J395.mp4`), two different stones. They are shown only as damage, and the reel does not claim a repair.
  - J235 is the untouched chip (its finished repair is J139, for another reel).
  - J395 was filmed during the repair: the chip is still open, and the strip of wood along the edge is the form for the filler. Only a stone pro would notice. The untouched version (J302) is too wide and soft, and bare feet are in the picture.
- **Lifted from the original reel:** the street clip (without the original's own label, which sat on the black above it) and the music.
- **Generated:** nothing. 0 credits, no prompts.

## Sound and rights: clear before posting

- **Music:** solemn instrumental from the original reel, no words. The title is not known. Before posting, pick the same sound on the original reel inside the app, or replace it with a licensed track.
- **Street clip:** a widely shared meme clip of a real passer-by. We do not own it. Decide whether to use it before the reel goes out on the company account.

## Rebuild

```
# street clip out of the original (frames 123-294, a few lines inside the picture's edge, back on black)
ffmpeg -i original.mp4 -an -vf "trim=start_frame=123:end_frame=295,setpts=PTS-STARTPTS,crop=1080:840:0:536,pad=1080:1920:0:536:black,setsar=1" -r 30 -c:v libx264 -crf 12 -pix_fmt yuv420p assets/clips/steaming-lady_from-original.mp4
# music, then its ring-out
ffmpeg -i original.mp4 -vn -ac 2 -ar 48000 assets/audio/original-music.wav
python3 tools/ring-out.py assets/audio/original-music.wav assets/audio/music-with-ring-out.wav
# labels (from the repo root), then the reel
node campaigns/nobody-will-notice-the-chip/tools/draw-labels.js
python3 tools/reel.py campaigns/nobody-will-notice-the-chip
```

The labels are one transparent video (`assets/labels/labels.mov`) and not two image layers: a layer that starts later than 0 can come in late in `tools/reel.py`, and "Me:" has to land on the cut.

Label font: Barlow Condensed Medium (SIL Open Font Licence), 72 px, black on white. The original uses Instagram's own condensed font.
