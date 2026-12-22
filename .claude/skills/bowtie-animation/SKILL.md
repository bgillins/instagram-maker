---
name: bowtie-animation
description: Bow Tie Animation is Bowtie Effect's in-house way to make realistic vertical explainer videos (Reels, TikTok, Shorts) for clients. It goes from storyline to photoreal stills, a quick C++ guide animation, an AI video model on Higgsfield (Muse by default), then ElevenLabs voice, captions and a branded end card. Use it whenever someone says "bow tie animation" or "bowtie video", or asks for an educational or explainer video, an animated reel, a "how does X happen" or "what is X" video, or realistic animation for a client's social media, even if they never name the skill or the tools. Also use it to fix or re-cut a video made this way.
---

# Bow Tie Animation

Makes a 20 to 60 second, 1080x1920 explainer from a topic. Each part does what it is best at:

- **Stills** set the look: real textures, the right place, the right materials.
- **The C++ guide** sets shot order, framing and timing. It takes a minute or two and costs nothing.
- **The AI video model** adds what is hard to fake: running water, rain, smoke, light, movement.
- **Our own finish** adds voice, captions, labels and the end card, so words, phone numbers and licenses are always exact. AI models garble text.

Everything runs from one storyboard file, `spec.json`, through `scripts/bt.py` (below, `BT` means `python3 <this skill's folder>/scripts/bt.py`). It needs python3 with Pillow and numpy, g++, and ffmpeg. The Higgsfield connector makes stills and AI clips; ElevenLabs makes the voice.

Work in `campaigns/<campaign>/` if the project has a `campaigns/` folder; otherwise make a folder for the video. Copy the client's logo into its `assets/brand/`, and look for stills from earlier campaigns to reuse. Read the project's CLAUDE.md and the client's `profile.md` and `preferences.md` first when they exist: they hold brand details, feedback and rules that override anything here. (If CLAUDE.md also describes another way to make videos, use this one for animated explainers.)

## Two stops where the user decides

1. **After the storyline.** Show the script, shot list and a rough cost (from the table in step 5, plus the stills). Approval here also covers the ElevenLabs voice and sounds, so say so. Rewriting a line is free now and expensive later.
2. **Before spending Higgsfield credits.** This comes up twice, for the stills (step 3) and the AI clips (step 5). Get a live quote, say the number and the balance, and wait for a yes. A yes covers that quote only, so ask again before re-rolls or extra clips.

If the user has already approved a step in this conversation, don't ask again.

## Steps

### 1. Storyline

Answer one question a customer really asks. One short sentence per scene. Pauses and the 3-second end card eat time, so budget words: about 40 words and 5 to 7 scenes for 20 seconds, 70 and 8 to 10 for 35, 100 and 10 to 13 for 50.

- **Scene 1 is the hook:** the question, or something surprising, in the first two seconds, with a large on-screen title.
- **Then the answer, straight away.** Teach; don't sell. The brand appears on the end card.
- **Every scene needs something to see.** If you can't picture what moves, rewrite the line. Show the problem itself in the hook, and don't put near-identical views back to back.
- **End on a line worth repeating**, plus the end card.

Check every factual claim against a primary source (government, standards body, manufacturer), and keep the links in the campaign README. Say "can", not "will". If you couldn't open a source, tell the user.

Decide who draws each scene. Use `"footage": "ai"` for places, weather, water and movement. Use `"footage": "c++"` for the end card and anything that must be exact: measurements, diagrams, comparisons, numbers, and overview shots that point at things (`rings`). The AI will happily change those.

Write `spec.json` (all fields are in `references/spec.md`), then test the pacing for free. The stills don't need to exist yet, only the logo:

```
BT voice <campaign> 1 --draft && BT plan <campaign> 1
```

Show the user the script with times, who draws each scene, and the cost. **Stop 1.**

### 2. Voice

Using the client's voice from their profile:

```
BT voice <campaign> 1 ; BT sfx <campaign> ; BT plan <campaign> 1
```

Do this before the guide, because the real voice sets the length of every shot. Never clone a real person's voice without their permission.

### 3. Stills

Read `references/prompts.md` for prompts that worked. Get the quote for the whole set first (stop 2), then make them as a batch on Higgsfield and save them in `<campaign>/assets/plates/`.

- Make the "before" still first. Make the "after" by *editing* that same picture, so the two line up exactly.
- Look at every still at full size. Fix wrong plumbing, odd construction, extra fingers or fake text now, because the video model will copy it.
- Real client job photos beat generated ones when they exist and the client allows it.

### 4. Guide

```
BT guide <campaign> 1 --max 30      # the longest clip the chosen model allows
BT sheet <campaign> 1
```

Look at the sheet, and at a few full-size frames of anything with straight edges (ducts, counters, pipes). If they bend, lower `parallax` or drop `depth` from that scene: the AI model may copy the wobble. Each shot should show its idea without words. This makes, in `build/v1/upload/`, a guide clip, reference stills and a ready-to-use prompt for each AI clip (A, B, ...). Videos longer than the model allows are split on a scene change.

Read the prompt and improve it: the `action` lines should say what physically happens, in order, with materials and direction.

### 5. AI video

| Model | Use it for | What we measured (Dec 2026, 23 s, 720p) |
|---|---|---|
| **Muse** `muse_video_2_0` | Default. Fast, cheap, best water | 23 credits, about 2.5 min. Cuts drifted up to 1 s; changed one floor mid-shot |
| **Happy Wan** `happy_wan` | When the shots must match the guide, or a clip runs past 30 s | 46 credits, about 20 min. Cuts within 0.1 s; objects stayed put, but it also copied the guide's faults (wavy edges on a metal box) |

Models and prices change, so check with `models_explore` and quote every time.

1. `media_upload` the guide and stills, PUT the files, then `media_confirm`.
2. `estimate_video_cost` with `mode: "generate"`, whole-second `duration`, `aspect_ratio: "9:16"`, the prompt, and `medias`: the guide as `video_references`, the stills as `image_references`. For Happy Wan add `resolution` and `generate_audio: false`. Muse took neither: it returned 720p with its own sound, which `finish` throws away.
3. **Stop 2.** Then `generate_video` with the quote's `ref`, which guarantees the quoted settings and price.
4. `jobs_wait` until it is done, and download the clip into `build/v1/`. Never resubmit a slow job; that pays twice.

Don't upload client names, phone numbers or logos. The model doesn't need them.

### 6. Compare, then finish

```
BT sheet  <campaign> 1 build/A.mp4 A
BT finish <campaign> 1 --clip A=build/A.mp4
BT check  <campaign> 1
```

(Clip paths are relative to where you run the command. `finish` can take a few minutes, so run it in the background. With no `--clip` it makes an all-C++ version, silent if there is no voice yet; `check` then reports the missing sound, as it should.)

In the sheet, the guide is above and the AI clip below. Look for objects that change shape or vanish, water going the wrong way, extra cuts, or a picture that contradicts its line. A wrong picture in a teaching video is a wrong fact. 

**Build the final from the best take of every scene.** No single source wins everywhere. In our first video the agency picked C++ for the house cutaway with glowing rings on the wet spots, and Happy Wan for the leak under the slab; Muse was strongest on rain and pouring water. Go scene by scene, choose, and swap takes in with `--take`, giving the seconds to use from that file:

```
BT finish <campaign> 1 --clip A=build/A.mp4 --take xray=c++ --take slab=build/wan.mp4:12.6-15.0
```

Always show the user a complete video from the first line to the end card, not loose sections. If some sections aren't generated yet, fill them with C++ and say which.

For a bad shot, the cheapest fix comes first:

1. `--take <scene>=c++`, or a take from another clip you already have.
2. Re-roll just that scene as its own short clip.
3. Re-roll the whole clip with a clearer `action`.

`finish` moves the clip's cuts onto the narration and prints the speed of each shot. If it says no cut was found, look at that moment. When the picture is off, give the times yourself, one per scene change: `--clip A=build/A.mp4:5.1,8.7,12.3`.

`check` measures length, sound and flashes. It can't judge pictures, so open `final-sheet.jpg` and read every caption against its frame. You can't hear the audio either; ask the user to listen once.

### 7. Hand over

Send the MP4 and `.srt`. Say plainly what is AI footage, what flaws remain, what was spent, and what to confirm before posting. Follow the project's own steps for client review, feedback notes and git.

## Rules that protect the client

- Every video carries one small line, "Illustration. AI-generated scenes, animated." Never use the word "Dramatization"; the agency decided against it. Remind the user to turn on the platform's AI-content label.
- No competitor names, and no price, warranty, lifespan, insurance or health promises unless the client has them in writing.
- Copy the phone number, website and license from the client's profile, and put the license on the end card where the state requires it.
- No realistic fakes of real people, and never present AI footage as the client's own job or a real before/after.

## When something goes wrong

- **Straight things bend or surfaces ripple** (tables, beams, pipes): `parallax` is too strong, or the depth map has texture in it. Lower it, remake the map with the prompt in `references/prompts.md`, or drop `depth`.
- **"spec.json changed since plan":** run `plan` again. If a line changed, run `voice` first.
- **ElevenLabs or Higgsfield is unreachable:** say so and stop at the guide. Don't swap in another voice or model without asking.
- **A scene needs a custom diagram:** copy `scripts/guide.cpp` into the campaign and extend it. Keep `-ffast-math` off; it caused a flashing square in one of our videos.
