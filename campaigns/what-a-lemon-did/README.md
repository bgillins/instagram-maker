# What a lemon did (Expert Stone Repair)

Based on [#086](https://www.instagram.com/reel/DefUo7xqaFD/) on the inspiration board. 10.6 s, 9:16.

Robert sits in his parked truck and stares out of the windshield. Nothing happens. The stepped white label above him says in one tired sentence what the job really is: mostly fixing what a lemon did to marble somebody swore was sealed. It is also true: sealed marble can still be etched by lemon juice.

## Timeline

| Time | Picture | Where it comes from | Text | Sound |
|---|---|---|---|---|
| 0-8.37 s | Robert behind the wheel, phone at arm's length, heavy eyelids, a few tired blinks | Generated: Muse, take 1, 0-8.37 s | POV / Realizing your job is / mostly fixing what a lemon / did to marble somebody / swore was sealed | The original reel's music from its first frame |
| 8.37-10.57 s | End card | `tools/reel.py` | Natural stone repair & restoration, phone, license | The music goes on (its last bar once more, on the beat) and fades out |

One shot, no cuts, like the original. The label is on screen from the first frame to the last, also like the original, and can be read twice in that time.

## Edit notes

- Label: TikTok Sans SemiBold, 49.5 px, lines 59.6 px apart, measured from the original (same letter size, same steps, same small round corners). It sits about 140 px higher than in the original because Robert's head is higher in the picture.
- In `spec.json` the label is drawn twice: a white copy whose steps are rounded by a filter, and the black text on top of it. To change the words, change `text` and both copies inside `html`. The font is inside the html; the full font and its license are in `assets/fonts/`.
- The top 14 px of the clip are cut off (`grade` in `spec.json`) to lose a corner of a yellow sun visor label.
- The sound of the clip is muted.

## Muse prompt

Model `muse_video_2_0`, 10 s, 9:16, 2 takes, 20 credits. Attached: the element tag `robert-cap` inside the prompt, and the robert-cap character sheet `596eced0-0268-47f9-86e2-8c956321f3e4` as the only image (role `image_references`, @Image1 in the prompt).

| Take | Job | Used |
|---|---|---|
| 1 | `2e126d6a-7f03-4fc0-b7e6-194f6d05dabb` | **Yes, 0-8.37 s.** Heavy eyelids, mouth corners down, head as large as in the original, face steady. After 8.4 s a smirk starts, so it ends before that |
| 2 | `d96d506e-17d3-49e9-94b0-3e28a63048fd` | No. Also steady, but the face is smaller and it looks more worried than tired |

```
A single continuous shot of 10 seconds with no cuts, one unbroken take, a real phone video from an ordinary working day: a stone repair man sits behind the wheel of his parked pickup truck with the phone propped up on the dashboard in front of him, and he stares out through the windshield at nothing because he has just understood what his job really is.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no stickers, no phone interface, no recording icons, from first frame to last.

HIS FACE IS THE MOST IMPORTANT THING IN THE PICTURE. It is one solid, real, unchanging face from the first frame to the last: the same jaw, the same nose, the same closed mouth, the same square glasses sitting level on the same nose. It never stretches, swells, melts, or changes shape or size. His head rests in one place for the whole take and is completely inside the picture, cap included, always about an arm's length from the phone. It never comes toward the lens and it never turns. Only his eyelids, his breathing and one small muscle beside his mouth move.

THE LOOK: an ordinary present-day video shot on a good phone in daylight, the kind a tradesman records alone in his truck between two jobs. Nothing is staged, graded or lit for a camera. Honest exposure, true everyday colours, his face crisp and everything behind him readable, skin with pores, fine lines, light stubble and a little shine, slight noise in the shadows. Not a film look: no grain, no teal, no blurred-out background. The comedy is played completely straight, like something that really happened.

LIGHT: only what is really there. Mid-morning desert sun comes in through the windshield and the driver's window from beyond him. It lays a warm, clean patch on his far cheek, the bridge of his nose, the rim of his glasses and the shoulder of his T-shirt. The cheek nearest the phone stays in soft open shade, a little cooler, and still fully readable, because the pale dashboard bounces light back up under his chin. The peak of his cap shades only his forehead. His eyes are clear and easy to read behind clean, clear lenses, with no glare and no reflections over them. The light stays steady from start to end.

COLOUR: pale grey ceiling, dark grey seats, sand-tan cotton, black cap, warm skin, a piece of hard blue sky and pale desert stucco through the glass. Ordinary and a bit dusty.

LENS AND CAMERA: a phone standing upright by itself on the middle of the dashboard, a little to one side of him, at the height of his chest and tilted up slightly, so we see him in a gentle three-quarter view turned a little toward the right side of the picture, the same angle as the large portrait in @Image1. It uses its normal 50mm-equivalent lens with natural proportions, never the wide selfie lens, no stretching at the edges. Nobody holds it. The frame stands still for the whole take, with only the faintest settling when he breathes. No zoom, no pan, no drift, no refocus.

FRAMING: he sits low in the tall picture. The upper two fifths of the frame, everything above his cap, is plain and empty: the pale cloth ceiling of the cab, the back edge of a folded sun visor with no label on it, the top of the rear window. The button on top of his cap sits just above the middle of the picture. From there he fills the frame down to the middle of his chest, his head about one third of the picture tall, in the centre. A dark, soft piece of the steering wheel rim crosses the bottom right corner.

EYES: from the first frame to the last he looks at one fixed point far down the street, straight ahead of him through the windshield. Seen from the phone, that point is to the right of the lens and a little above it. His eyes rest there and come back to exactly that point after every blink. He never looks at the phone and never into the lens.

ACTING: a thousand-yard stare, small, dry and real. What causes it: it has just dawned on him that his whole working life is other people's tiny accidents. How he hides it: he doesn't move. The moment control slips: one long breath goes out through his nose and his shoulders sink by a centimetre. His brow is slightly creased, his lips are closed and flat, his jaw is loose. Tired, patient, dry. Never angry, never sad, no tears, no smile, no head shake, no raised eyebrows, no mugging.

THE MAN is <<<1a89e934-7c31-4bbb-a549-84c15930b0af>>>. His face is exactly the face in the large left-hand portrait of @Image1: copy it precisely. Take his face, hair, build and clothes from it, never the grey studio, the poses or the three-panel layout. He is in his fifties, with short hair at the sides. His outfit is a plain black cotton baseball cap with a curved peak, worn level, with nothing on it; square black glasses with clear lenses; a plain sand-tan crew-neck T-shirt with short sleeves and no lettering; charcoal work pants; black work boots. The pants and the boots are below the picture. A dark seat belt is still fastened across his chest. His arms hang down and his hands rest in his lap, out of the picture for the whole take. He is alone in the truck.

THE PLACE: the driver's seat of a grey, modern, full-size electric pickup with a crew cab, parked and switched off. A dark grey headrest behind his head, a dark grey back seat with a folded oatmeal canvas drop cloth on it, the rear window and a side window behind him. Through the glass a quiet desert suburb street: a sand-coloured stucco house, a gravel yard, one palm tree. The truck is parked: the street outside stands perfectly still and nothing slides past the windows. No badge, no emblem, no label and no lettering anywhere.

THE TAKE, in one piece:
0-3 s. He is already staring when the video starts. Nothing happens. One ordinary blink. His chest rises and falls.
3-6 s. A long slow breath goes out through his nose, his mouth staying shut, and his shoulders sink a centimetre. His eyes do not leave the point down the street.
6-8 s. One slow, heavy blink. The lids stay down half a second, then his eyes open on the same point.
8-10 s. The corner of his mouth tightens by a millimetre and lets go. He keeps staring. The take ends there, with him still in the same place.

RULES. Only live sound, as the phone on the dashboard records it, without music: the hush of a closed cab, his breath through his nose, a dove somewhere outside, a car far away. Nobody speaks and his lips stay closed from the first frame to the last. One man, no one else, nobody in the street. His cap and glasses stay on and do not move. The belt, the seat and the headrest are solid and stay where they are. Nothing anywhere carries readable words, numbers or logos. It is the present day. Nobody looks into the lens. One unbroken take with no cuts.
```

## Real clips used

None.

## Sound

- The music is lifted from the original reel: a dreamy indie track, about 112 beats per minute, drums alone for two seconds and then the band. I could not identify the song.
- **Clear this before posting.** The easiest way is to open the original reel in Instagram, use its sound from there, and post this video with that sound. For a business account the song may not be available, or may need a license.

## Rebuild

`assets/clips/`, `assets/audio/` and `out/` stay out of this public repo. The build needs take 1 as `assets/clips/robert-truck-stare-take1.mp4` and the music:

```
ffmpeg -i <original reel> -vn -ac 2 -ar 48000 campaigns/what-a-lemon-did/assets/audio/ref-086-music.wav
python3 tools/reel.py campaigns/what-a-lemon-did
```
