# spec.json

One file per campaign; it can hold several videos (video 1, video 2, ...). Paths are relative to the campaign folder. Stills are file names in `assets/plates/`.

```json
{
  "voice": {"id": "<ElevenLabs voice id>", "model": "eleven_multilingual_v2"},
  "brand": {
    "name": "Client name", "phone": "(555) 555-0100", "site": "example.com",
    "legal": "Client name  |  NV Lic. 00000",
    "logo": "assets/brand/logo.png",
    "accent": "#c8232c", "ink": "#15233f", "highlight": "#ffc43d"
  },
  "sfx": {"drip": ["Slow water drips into a shallow puddle, close up", 5]},
  "videos": [{
    "id": "01-why-pipes-burst",
    "music": ["assets/sfx/bed.mp3", 0.25],
    "scenes": [
      {"id": "hook", "vo": "Why do pipes burst?", "title": ["Why do pipes", "burst?"],
       "image": "street.jpg", "depth": "street_z.jpg",
       "action": "Quiet street before dawn, frost on the lawns. Slow push toward the house. Breath of wind in the trees."},
      {"id": "leak", "vo": "Water expands when it freezes.", "chip": [1, "Inside the wall"],
       "image": "pipe_dry.jpg", "after": "pipe_wet.jpg",
       "reveal": {"type": "radial", "at": [0.59, 0.42], "when": [0.1, 0.9]},
       "drips": [[0.58, 0.43, 0.9]],
       "action": "A copper joint splits; a fine spray, then a stream runs down the pipe and darkens the drywall.",
       "sfx": [{"name": "drip", "vol": 0.6}]},
      {"id": "end", "vo": "Know where your shutoff is.", "footage": "c++", "image": "room.jpg", "end_card": true,
       "callouts": [{"text": "Find your shutoff.", "y": 420, "size": 120, "hot": true}]}
    ]
  }]
}
```

`brand.accent` colors number badges and alerts, `ink` the end-card text, `highlight` the spoken words. `logo` is optional. `disclosure` (optional) adds a small line of your own text on screen for the whole video; there is none by default. A top-level `avoid` replaces the last line of the AI prompt.

## Scene fields

| Field | Meaning |
|---|---|
| `id`, `vo`, `image` | Required. Unique name, narration line, still |
| `footage` | `"ai"` (default) or `"c++"` |
| `action` | Required for AI scenes: what physically happens |
| `after` | Second still. The scene changes from `image` to `after` |
| `reveal` | How it changes. `type`: `fade`, `radial` (spreads from `at`), `right` (left to right), `down` (top to bottom). `when`: start and end as fractions of the scene |
| `depth` | Optional depth map (near = white) for a slight 3D shift as the camera moves |
| `parallax` | Strength of that shift, default 0.04. Above about 0.06 straight objects start to bend |
| `camera` | `[[x, y, zoom], [x, y, zoom]]`, start and end. Default is a slow push in. Zoom 1 is the full picture; above about 1.5 looks soft |
| `ease` | `smooth` (default), `linear`, `rush` (speeds up into the next shot) |
| `rain` | 0 to 1.5 |
| `drips` | List of `[x, top, bottom]`. Rough marks for the AI to replace; they don't pass for water in a C++ scene |
| `rings` | List of `[x, y, when]`: glowing blue rings that mark spots, popping on at `when` (fraction of the scene). Drawn only in finished C++ scenes and left out of the AI guide. A favorite with the agency on house cutaways |
| `title` | Big lines at the top; the last one is highlighted. For the hook |
| `chip` | `[number, "short label"]` badge near the top |
| `callouts` | List of `text`, `y`, `size`; `at` = narration word it appears on; `hot: true` = highlight color; `style`: `"note"` (small pill, for sources) or `"alert"` (accent box) |
| `end_card` | Brand card, held about 3 s after the last word |
| `captions` | `false` hides captions. Off by default on the end card, and where the title already says the whole line |
| `sfx` | List of `name`, `vol`, `at` (seconds into the scene); `once: true` plays once, otherwise it loops for the scene |
| `pad` | `[before, after]` silence in seconds around the line |

Positions (`at`, `drips`, camera) are 0 to 1 from the top left of the 9:16 picture. `y` is in pixels on a 1080x1920 frame. Titles and callouts fit between y 240 and 1000; captions sit at 1430; the end card fills 1010 to 1366. Leave everything below 1700 empty, because the apps cover it.

A chip sits at y 260 to 364 and a title starts at 330, so use one or the other, and start callouts at 440 or lower when there is a chip.

Files made: `assets/vo/`, `assets/sfx/` (cached, so only changed lines cost money), `build/v<N>/` (working files), `out/<id>.mp4` and `out/<id>.srt`.
