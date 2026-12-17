# "QC Department" skit: reusable recipe

A 9–10 second vertical Reel. A boss hovers over a new hire doing one small finishing task. The new hire slips and damages the finish. The boss grabs his head, and the video cuts away on the lean into a meme end clip. A POV caption carries the hook.

First made for Quality First Restorations (`campaigns/qfr-qc-department/`). Swap in your own client, trade, crew, task and service areas.

## What you need from the client

| Input | Example (QFR) |
|---|---|
| Two crew photos each: a face close-up and a full body | Worker 1 (boss) and Worker 2 (new guy) |
| Uniform: shirt colour and the exact logo text | Navy polo, "1st Quality RESTORATION" |
| A jobsite photo of the room | Kitchen remodel with white-oak shaker cabinets |
| The finishing task and the mistake | Driving a cabinet-pull screw; the bit slips and scratches the door |
| Business name, phone, website | Quality First Restorations, (702) 979-7309, qualityfirstrestorations.com |
| Service, with 2–3 cities and their states | Water damage restoration: Las Vegas NV, Bullhead City AZ, St. George UT |
| Contractor licence, if the state needs it on video | NV licence number |
| Social accounts (Metricool brand) | Quality First, brand id 7136526 |

## Pipeline (do these in order; each step showed the user its output before the next)

1. **Character sheets.** Use `/castkit-v1` with Nano Banana 3 (`nano_banana_3`), 16:9 at 2k. Make one 3-panel sheet per worker: headless front, rear, face. Put both workers in the client's logo shirt. Remove third-party logos (shoe swooshes, cap patches, school shirts) and write the logo text exactly.
2. **Plates.** Use `/scenecraft-v1` with Nano Banana 3, 9:16 at 2k. Make the room from the jobsite photo, empty. Then edit it so the action spot holds the right object (a door, not drawers).
3. **Seed frame.** This is the start frame of the video, so get it right and show it to the user before animating. Attach these four references and state in the prompt what each one governs:
   - the reel frame for blocking only;
   - each worker's sheet for identity;
   - the plate for the room.

   Match the reel's blocking: the new guy kneels in the left foreground, back three-quarters to the camera, face in profile. The boss stands across the work at frame-right, bent forward, with his head about 40–50 cm from the new guy's head, close enough for the grab. The work surface is clean, with pencil marks on the right part, and the tool is raised with a screw on the bit. Then fix it with edits that change only those things and protect everything else. See `campaigns/qfr-qc-department/assets/seeds/` for v1→v3.
4. **The take.** Use `/happydirector-v1` with Happy Wan (`happy_wan`): 9:16, 7 s, 1080p, audio on, and the seed as `start_image` (it can't be combined with reference images). The template is `prompts/grab-take-prompt-v2.txt`.
5. **Ending.** Trim the good take to just before the boss reaches, then run Happy Wan with `mode: video_extend` (the trimmed clip goes in as `video_references`). This adds the grab and the forehead kiss without risking the slip again.
6. **Edit** with ffmpeg; the commands are below.
7. **Captions and scheduling** in Metricool; the formulas are below.

## Lessons from the first run (read before prompting)

- **Make the mistake big enough to see at the camera distance.** A 2 mm scratch seen from 2 m gets skipped entirely. Write a "bright pale streak about 15 cm long, plainly visible from across the room", a drill that "kicks hard", and a screw that "flashes silver as it falls". Add "the drill stays calmly on the mark with no slip" to the closing negatives.
- **Send the slip away from the free hand.** The skid should run the opposite way from where the hand rests on the door.
- **Lock idle hands.** The boss raised his gloved hand to his chin unscripted. The fix is a lock that says that hand stays on his knee and never rises to his face.
- **Real hardware goes on from inside the door.** Drilling the pull's hole from the front, or driving a pilot screw, is the realistic version of the slip.
- **Don't stack the gag.** One continuous take beat the version with separate clips and an insert close-up.
- **The cut point is the joke.** Cut mid-lean, as the boss's head drives toward the new guy and before contact. The end clip opens on the same forward motion. In our take that was 7.4 s.

## Edit commands (ffmpeg)

```bash
# 1. Join the good take (trimmed at the reach) and the kiss extension
ffmpeg -i take-trim.mp4 -i kiss-extend.mp4 -filter_complex "[0:v]fps=30,scale=1080:1920,setsar=1[v0];[1:v]fps=30,scale=1080:1920,setsar=1[v1];[0:a]aresample=48000[a0];[1:a]aresample=48000[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac take-master.mp4
```

```bash
# 2. Final: take up to the cut point T, then the reel's end clip from its cut (8.5 s in our reel).
#    The reel's music is shifted by (8.5 - T) so its beat lands on our cut.
#    The caption is burned only into the take, so the end clip stays text-free.
T=7.4; OFF=1.1   # OFF = 8.5 - T
ffmpeg -t $T -i take-master.mp4 -ss 8.5 -i reel.mp4 -ss $OFF -i reel.mp4 -filter_complex "\
[0:v]fps=30,scale=1080:1920,setsar=1,\
drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf:fontsize=58:fontcolor=black:box=1:boxcolor=white:boxborderw=18:x=(w-tw)/2:textfile=l1.txt:y=210,\
drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf:fontsize=58:fontcolor=black:box=1:boxcolor=white:boxborderw=18:x=(w-tw)/2:textfile=l2.txt:y=304,\
drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf:fontsize=58:fontcolor=black:box=1:boxcolor=white:boxborderw=18:x=(w-tw)/2:textfile=l3.txt:y=398:enable='gte(t,2.7)'[v0];\
[1:v]fps=30,scale=1080:1920,setsar=1[v1];[v0][v1]concat=n=2:v=1:a=0[v];\
[0:a]aresample=44100,volume=0.55,apad[nat];[2:a]aresample=44100[mus];\
[nat][mus]amix=inputs=2:duration=longest:normalize=0[a]" \
-map "[v]" -map "[a]" -t 9.7 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac final.mp4
```

Find the reel's own cut with `ffmpeg -i reel.mp4 -vf "scdet=threshold=15,metadata=print:key=lavfi.scd.time" -an -f null -`.

Caption lines (`l1`–`l3`): "POV: you finally give" / "the new guy a chance" / "...and he screws it up". The third line appears at the slip, keeps clear of both faces, and never runs over the end clip.

Other hooks: "Our QC department has zero tolerance", "He had ONE job. Literally one screw.", "Day 1 on the job vs. the boss who checks every screw".

## Captions: one per platform, each built on semantic triplets

**Triplet formula:** `[Business] [verb] [service] in [City, City and City].` Write 2–3 of them per caption, each naming the business as the subject:

1. `[Business] provides [core service] in [City1, ST], [City2, ST] and [City3, ST].`
2. `[Business] [does the thing in the video] after [service problem].`
3. `[Business] [process claim it can back up] ...`. Say "can", never "will". No price, warranty or lifespan claims.

| Platform | Angle | Ending / CTA | Flags |
|---|---|---|---|
| Instagram Reel | "POV: …" hook + 2 triplets | "Tag the coworker who hovers like this 👇" | per client (QFR: off) |
| Facebook Reel | Story-style opener + 2 triplets | "Who's the hover-er on your crew? 👇", plus a FB title | none (no AI flag in API) |
| TikTok | lowercase, "he had ONE screw 💀" + triplet | tag-a-coworker, #contractortok | per client (QFR: off) |
| YouTube Short | Title: "[Hook] \| [Service] [City], [City], [City]" + 3 triplets + 24/7 line | tags: "[service] [city]" for each city, category COMEDY | AI flag per client (QFR: off), madeForKids false |
| LinkedIn | Training/quality lesson, says "dramatization", 3 triplets, ends with a question | "What's the first lesson you learned on a jobsite?" | none |

Every caption closes with: "[Business] serves [City, ST], [City, ST] and [City, ST], 24/7." Then phone, website, and 5 hashtags: `#[service] #[city1] #[city2] #[city3] #[niche]`. The full QFR captions are in `campaigns/qfr-qc-department/README.md`.

## Scheduling (Metricool)

- Check the client's local date first (`TZ=America/Los_Angeles date`). "Tomorrow" is their date, not UTC.
- AI-content flags: follow the client's `preferences.md` (QFR wants them off).
- `getBrandSettings`: find the brand id and timezone.
- `getScheduledPosts` for the target day: if a post already holds the day, move it to the first empty day with `updateScheduledPost`, sending the full original content back.
- Upload the final MP4 to a public URL (Higgsfield `media_upload` gives a CloudFront link). Use it for the first post, then reuse the `static.metricool.com` URL Metricool returns for the others.
- Make one `createScheduledPost` per network, so each gets its own caption.
- Re-read the day afterwards to confirm.

## Rights note

The end clip and the music come from someone else's reel. The client chose to keep them and tag the sound properly. A video that keeps them can be muted or taken down; the safe swap is the platform's music picker and an original end clip.
