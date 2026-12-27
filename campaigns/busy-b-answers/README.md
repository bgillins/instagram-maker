# Busy B Answers: one year of cleaning questions, answered

150 vertical videos (9:16, 1080x1920, 2 to 3 minutes). Each opens on a question businesses search, tells a short story and names its sources. Credited as built and sponsored by Busy B.

| File | What it is |
|---|---|
| `CONTENT-LIST.md` | The complete list: calendar, volumes, every script, caption and source |
| `calendar.json` | Publish dates, Jan 4 to Dec 17, 2027, three a week |
| `questions.json` | The 150 questions from Ahrefs (US, Dec 2026) |
| `scripts/<id>.json` | Script and storyboard for each video |
| `FACTS.md`, `SCRIPTING.md`, `validate.py` | Source facts, writing rules, script checker |
| `tools/make.py` | Voiceover, timing, render, mix, subtitles |
| `page/` | The plan page (before/after, pilot, searchable list) |
| `out/<id>.mp4 .srt` | Finished videos |

## Make videos

1. Once per machine: `tools/anim/setup.sh` at the repo root (system packages are listed in `build.sh`; also ffmpeg, libstb-dev).
2. `python3 tools/make.py voice <id> ...`, about 400 to 480 ElevenLabs credits each, cached.
3. `JOBS=3 python3 tools/make.py render <id> ...`

January 2027 is realistic AI footage (Muse Video 2.0) with a drawn end card, marked "Dramatization"; see `muse/january.md`. The finished files are `out/<id>.muse.mp4`. The older `out/<id>.mp4` files are the C++ versions Brandon rejected; don't send them.

## Owner sign-off before publishing

1. Does Nevada require a contractor license number on the end card for any of these services? None was found on the site.
2. Confirm what scripts say Busy B does: hands clients inspection sheets, walks every building before quoting, cleans medical offices and warehouses, and does graffiti, gum, oil, dumpster-pad and pressure-washing work.
3. Check the trade knowledge that has no published source behind it: bonds and insurance, contract and switching terms, floor finish drying times and coats, linoleum, VCT, epoxy, terrazzo, rubber, porcelain, polished concrete, ceiling tiles, blinds, hood cleaning, waterless urinals, electrostatic sprayers, sewer smells, spill response, post-construction dust, window frequency.
4. Have someone qualified read the safety scripts: bleach mixes, chemical spills, SDS and disinfectant registration.
5. Turn on each platform's AI-content label. The voice is synthetic.
