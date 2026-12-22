# Vegas mold questions (2 videos)

For Quality First Restorations. **Status: rendered. Not sent to the client yet.**

- `out/01-can-mold-grow-in-vegas.mp4` (46 s) and `out/02-is-this-black-mold.mp4` (53 s), 1080x1920, 30 fps, with matching `.srt` files.
- Every scene is AI-made: Higgsfield stills animated in C++, plus AI video clips in both videos. There is no on-screen tag (agency decision). **Turn on the platform's AI-content label when posting.**

## Video 1: Can mold grow in Vegas?

The final uses the best take of each scene:

| Scenes | Source |
|---|---|
| 1, 2 (house, into the wall), 6 (swamp cooler), 7 (monsoon) | Muse, `assets/clips/01-muse.mp4` |
| 4 (leak under the slab) | Happy Wan, `assets/clips/01-wan.mp4` |
| 5 (attic), 9 (mold close-up), 11 (drying room) | Muse, second section, `assets/clips/01-muse-b.mp4` |
| 3 (house with the glowing blue rings), 8 (split screen), 10 (hallway), 12 (end card) | C++ |

To swap a scene, render the C++ scenes without captions, list the takes in a `takes.json`, run `tools/bestof.py 1 takes.json best.mp4`, then `tools/dress.py 1 best.mp4 out/01-can-mold-grow-in-vegas.mp4`.

| # | Picture | Voiceover |
|---|---|---|
| 1 | Desert street in July, heat shimmer, bone-dry stucco house | It's the desert. It barely rains. So can mold even grow in Las Vegas? |
| 2 | Push through the stucco into a dark, wet wall cavity | Yes. Because mold doesn't need humid weather. It needs a wet spot. |
| 3 | House turns see-through; four wet spots light up | And a dry city still has plenty of those. |
| 4 | Under the floor: a pipe leaking at the slab | A pipe leaking under your floor. |
| 5 | Attic: AC drain pan fills and spills over | An AC drain that backs up in July. |
| 6 | Roof: evaporative cooler dripping | A swamp cooler dripping on the roof. |
| 7 | Monsoon cloudburst; water runs in at a roof crack | Or one monsoon storm that finds a crack. |
| 8 | Split screen: puddle on concrete shrinks, wall cavity stays wet | Outside, that water dries fast. Trapped inside a wall, it can stay wet. |
| 9 | Close-up: growth on damp drywall paper | And mold can grow right on the paper in your drywall. |
| 10 | Clean-looking hallway, faint green haze at the baseboard (stands for the smell) | You might not see it. But a musty smell can be a clue. |
| 11 | Wall cut open, air mover and dehumidifier, "24 to 48 hours" | So find the water. Fix it. And dry it out within twenty-four to forty-eight hours. |
| 12 | End card | Dry city. Wet wall. That's all it takes. |

## Video 2: Is this black mold?

| # | Picture | Voiceover |
|---|---|---|
| 1 | Boxes slide aside; dark patch in the corner; a light finds it | Is this black mold? |
| 2 | Phone camera hunts for focus on the patch | Honest answer? You can't tell by looking. And neither can we. |
| 3 | Dive into the patch, down to microscopic scale. Label: Stachybotrys chartarum | When people say "black mold," they usually mean one kind: Stachybotrys. |
| 4 | It spreads on wet drywall paper | It's greenish black, and it needs constant moisture to grow. |
| 5 | Three dark samples, numbered, no names | But plenty of other molds look dark too. |
| 6 | The three patches merge; one label: "Same rule: remove it" | And here's what surprises people. The CDC says you don't need to know which kind it is. Treat them all the same. |
| 7 | Air drifting through a lived-in room | Any mold can bother some people, especially with allergies or asthma. |
| 8 | Water stain runs down the corner; tape measure slides out | So forget the color. Ask two questions. Where's the water coming from? And how big is it? |
| 9 | 3 ft x 3 ft square drawn over the patch; growth spreads past it | Under about three feet by three feet, the EPA says you can often clean it yourself. Bigger than that, call a pro. |
| 10 | Paint roller covers it; patch bleeds back through | Just don't paint over it. That only hides it. |
| 11 | End card | Black, green, or white: fix the water, and remove the mold. |

## Fact check

Checked through search extracts only; these sites are blocked from the build environment. Open each link once before publishing.

| Claim | Source |
|---|---|
| Mold grows where there is moisture, such as leaks in roofs, windows or pipes | [CDC](https://www.cdc.gov/mold/faqs.htm) |
| Las Vegas is dry (about 30% average humidity) and gets monsoon moisture, typically July-August | [Current Results](https://currentresults.com/Weather/Nevada/Places/las-vegas-weather-averages.php), [NWS Las Vegas](https://weather.gov/vef/ClimateofLasVegas) |
| Musty smell can point to hidden mold; visible mold usually doesn't need sampling | [EPA](https://www.epa.gov/mold/mold-testing-or-sampling) |
| Dry within 24-48 hours (a drying window, not when mold appears) | [EPA](https://www.epa.gov/mold/brief-guide-mold-moisture-and-your-home) |
| Stachybotrys: greenish black, grows on gypsum board and paper, needs constant moisture; no need to identify the type; treat all molds the same for health risk and removal | [CDC](https://www.cdc.gov/mold-health/data-research/facts-stats/) |
| About 10 sq ft / 3x3 ft DIY rule of thumb; don't paint over mold | [EPA, Mold Cleanup in Your Home](https://www.epa.gov/mold/mold-cleanup-your-home). EPA adds: see a health professional first if you have health concerns. |

**Client to confirm from their own jobs:** the four Las Vegas causes in video 1 (slab leaks, AC drains, swamp coolers, monsoon roof leaks) and "trapped inside a wall, it can stay wet". No independent source ranks these, so the script doesn't say "most common".

Left out on purpose: "toxic", "deadly", any illness promise, how common mold is in Las Vegas.

## Before posting

- [ ] Client confirms the four causes and the "stay wet" line (above)
- [ ] Client is happy telling people small patches can be DIY, and saying "neither can we" about identifying mold by eye
- [ ] NV Lic. 91110 checked with the Nevada State Contractors Board; phone number is the right one for ads
- [ ] Source links opened once
- [ ] Someone listens to the full audio
- [ ] AI-content label on

## Video 2 sources

- Muse Video 2.0 (28 credits, Dec 2026, `assets/clips/02-muse-a.mp4` and `02-muse-b.mp4`): closet corner, phone shot, dive, spread on drywall, living room, two questions, paint roller.
- C++ engine: three samples, merge, 3 ft square (size must be exact), end card.
- Captions for posting: `captions.md`.

## Rebuild

`./build.sh 1` or `./build.sh 2`. After changing captions or timing, run `python3 tools/overlay.py` and `python3 tools/mix.py <n>` first.

- `assets/plates/`: Higgsfield stills (matched wet and dry versions, depth maps). `stucco` and `bench` are scanned textures from Poly Haven (CC0).
- `engine/render.cpp`: camera moves, spreading water, drops, rain, mold growth, light, dust, captions. It checks every frame for invalid pixels and exits with an error if it finds one.
- AI video test (Dec 2026, first 23 s of video 1): Muse Video 2.0 on Higgsfield, 23 credits, about 2.5 minutes, 720p. Guide = the engine's own render without captions, plus the seven stills. Good water motion; cuts drifted up to 1 s and the attic floor changed. `tools/retime.py` moves the cuts back onto the narration, `tools/dress.py` adds voice, captions and labels.
- Same test on Happy Wan: 46 credits, about 20 minutes, 720p. Cuts within 0.1 s of the guide and objects stayed put, but calmer water, and it copied the wavy edges on the attic AC box from our guide. Muse chosen as the default. The method is now the `bowtie-animation` skill.
- Known flaw in the finished C++ video 1: slightly wavy edges on the AC box in the attic shot (depth effect too strong).
- `tools/`: `voiceover.py` (narration), `sfx.py` (sound effects), `prep.py` (stills to raw buffers), `overlay.py` (timing, captions, labels, end card), `mix.py` (audio).
