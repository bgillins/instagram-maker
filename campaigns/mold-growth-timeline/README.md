# How long does it take for mold to grow?

One 66-second vertical educational video (1080x1920, 24 fps). Built in Blender (Cycles). For Quality First Restorations; client details are in `clients/quality-first-restorations/profile.md`.

## Story and script

| Shot | Clock | Voiceover |
|---|---|---|
| Room, then through the wall | none | How long does it take for mold to grow? Let's look inside this wall. |
| Fitting drips | Hour 2 | It starts with a tiny leak at a pipe fitting. Just a drip. |
| Paper wicks water | Hours 2-24 | Then a steady trickle. The paper on the drywall soaks it up. Damp, but not soaked through. |
| Drying window | Hours 24-48 | This is your window. The EPA says dry it within twenty-four to forty-eight hours, and in most cases, mold won't grow. |
| Magnified spores | Hours 48-72 | Miss it, and spores that were already there can start to grow. Too small to see. |
| Time-lapse, day and night | Days 3-18 | Warm days. Cooler nights. It keeps going, as long as it stays wet. In one controlled study, visible mold showed up on wet drywall at around two weeks. |
| Room | Day 20 | And from the room? The wall still looks fine. |
| Fitting fails | Day 21 | Then the fitting fails, and that little drip becomes a flood. |
| Wall opened | Day 23 | Now we open the wall, and it's a much bigger mess than a small leak. |
| Removal, then clean and drying | none | The IICRC mold standard is clear. Fix the moisture, and physically remove the mold. Don't just spray it. |
| End card | none | So if you find a leak, stop the water, and start drying today. |

## Fact check

The source pages could not be opened from the build environment. These were checked through search extracts, so open each link once before publishing.

| Claim | Basis | Note |
|---|---|---|
| Dry within 24-48 hours and in most cases mold won't grow | [EPA, Brief Guide to Mold, Moisture and Your Home](https://www.epa.gov/mold/brief-guide-mold-moisture-and-your-home) | This is a *drying window*, for clean water. It does not say visible mold appears in 48 hours, so the video doesn't either. |
| Visible mold at around two weeks on wet drywall | [Krause et al., 2006, J. Occup. Environ. Hyg. 3:435-441](https://healthyhousingsolutions.com/clearinghouse/controlled-study-of-mold-growth-and-cleaning-procedure-on-treated-and-untreated-wet-gypsum-wallboard-in-an-indoor-environment) | Untreated wallboard: none detected at week 1, growth at week 2. One study; other conditions can be faster or slower. |
| Fix the moisture; physically remove mold rather than only spraying | [ANSI/IICRC S520](https://blog.ansi.org/ansi/ansi-iicrc-s520-2024-professional-mold-remediation/) | Paraphrased, not quoted. The clearest wording found was in a 2024 public-review draft marked "do not cite". **Confirm against a licensed copy of S520.** |
| Warmer days, cooler nights | Illustrative (67-77 F) | No claim that the swing speeds growth up. Research suggests moisture matters more than temperature. |
| Fitting fails on day 21 | Illustrative | On-screen label: "Illustration. Timing varies with material, moisture and temperature." |

## Before publishing

- Confirm NV Lic. 91110 is active with the Nevada State Contractors Board.
- Replace the logo with a clean original; the website's file is slightly clipped at the top.
- Have an IICRC-certified person at the client confirm the S520 line.
- Turn on the platform's AI-content label: the narration is synthetic and the surface textures were AI-generated.

## Rebuild

```
python3 tools/voiceover.py && python3 tools/plan.py          # voice (ElevenLabs "Brian"), then shot lengths
uv venv -p 3.13 .venv && uv pip install -p .venv -r tools/requirements.txt
.venv/bin/python tools/scene.py <shot> --device METAL --res 1080x1920 --spp 48    # each shot in shots.json; resumable
.venv/bin/python tools/compose.py                             # clock, captions, end card, sound -> out/
```

`tools/compose.py` reads voice files from `assets/vo/` (copy them from `build/vo/` after re-recording).

## Next time: render faster

The agency asked for C++ next time because this render took far too long: about 3 hours of GPU time (6-13 s a frame at 48 samples), plus a night lost when the Mac's 2-hour background limit stopped the job.

- The slow part is path tracing, not the language: Blender's Cycles is already C++ running on the Mac GPU. Use a **real-time renderer** instead (a C++/Metal app, Unreal, or Blender EEVEE).
- Test one 5-second shot first. Agree on the look and the measured time per frame before building the rest.
- Get the storyboard approved from stills before the full render, and never leave a render that needs a manual restart overnight.
