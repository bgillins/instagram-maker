# January 2027 in Muse Video 2.0

The 12 January videos in realistic footage: "What is dwell time?" (see `what-is-dwell-time.md`) and the 11 in `january.txt`.

**Steps:** `january.txt` (shot plan) → `plan.py` (prompts) → Higgsfield batches → `check.py` (download, contact sheets) → `retake.py` (second takes) → `edl.py` with `fix.json` (edit list) → `cut.py` (final MP4 in `out/<id>.muse.mp4`).

**Credits (1 per second of clip):** test video 133, the other eleven 1,526 including 47 for eight retakes, reference pictures about 5. Failed and flagged clips cost nothing.

**Revision after the first review (28 December):** the janitorial services video was remade around touchpoints (clips 1 to 10), the bathroom smell video gained urine in grout (clips 9 to 11), and the gym video gained the alcohol explanation (clips 9 and 10). 224 credits for 15 clips, plus about 1 for four reference pictures. `revise.py` rebuilds the bathroom and gym edit lists from `v1/`, reusing the first footage. `scenes` in `fix.json` gives a scene its own shots, and `cue` starts a shot on a spoken word.

**Lessons**
- Give each clip one place and four short shots. The real cuts landed within about half a second of the plan.
- Name materials exactly. "Pouring a measured amount" in a bakery came back as yeast, and "scrubs in circles" came back as a man washing a pan. Say "pale-blue liquid cleaner" and "scrubs the concrete with a long broom".
- Gym consoles and paper packs invite real brand marks. Ask for an unmarked frame and loose rolls.
- A hand over the mouth beside chemicals was refused by the content filter. Opening a window for fresh air passed.
- Labels sit near the top (y 300) unless a face is there; then list them under `low` in `fix.json`.
