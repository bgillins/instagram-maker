# instagram-maker

Short vertical videos (9:16, Reels/TikTok/Shorts) for Bowtie Effect's clients. Each month, each client approves the videos on a review page, and their feedback shapes the next month's videos.

## Layout

```
clients/<client-slug>/
  profile.md          who they are, brand, contact, license, compliance rules
  preferences.md      what they approved, rejected and asked for (append-only log, newest first)
campaigns/<campaign>/
  spec.json           voice, brand, videos -> scenes (see tools/render.js)
  assets/             photos, clips (Higgsfield), music, brand logo
  out/<id>.mp4 .srt   final renders (committed)
  review.json         review page config for this month
  review-dist/        built review page (gitignored, publish this)
  README.md           brief: scripts, ad copy, compliance review, sign-off list
tools/                voiceover.py, template.html (compositor), render.js
                      beat_track.py, beat_render.js, beat_template.html (beat-cut videos)
review-kit/           template.html + build.py: the reusable client review page
```

## Monthly cycle (do these in order)

### 1. Before writing anything new, read last month's feedback

- Read `clients/<slug>/profile.md` and `clients/<slug>/preferences.md`.
- If the client has a live review page (its slug is in `profile.md`), pull the feedback:
  - Data: `db_query` / `db_list` on the artifact, collection `feedback`. Each doc looks like `{video, kind: 'approved'|'changes'|'note', text, at, by, month}`. `video` is a video id, or `general` for the "anything else" box. The newest `approved`/`changes` per video is that video's status. Use `db_profiles` to turn `by` ids into names.
  - Comments: `read_all_comments` on the artifact. Viewers without write access leave feedback as comments anchored to a video card.
- Add a dated entry at the top of `preferences.md`. Record what was approved, what was changed and why, the client's own words, and the rule you take from it (for example "prefers real job photos over AI scenes"). Let these rules drive the next scripts.

### 2. Make the videos

- Write the campaign in `campaigns/<campaign>/spec.json`. Generate the voiceover with `python3 tools/voiceover.py campaigns/<campaign>`. Check stills with `node tools/render.js campaigns/<campaign> --preview`, then render with `node tools/render.js campaigns/<campaign>`.
- ElevenLabs (`api.elevenlabs.io`) uses a proxy-injected key. Higgsfield clips: seedance, 1080p, 9:16, no audio.
- Watch every render for a voiceover line that doesn't match its picture. Use `clipStart` to choose which part of a clip plays.
- **Beat-cut videos** (photos cut to a music hook, no voiceover) use `tools/beat_track.py` and `tools/beat_render.js` instead. A video with a `hook` in `spec.json` is one of these.
  - Hooks live in `campaigns/<campaign>/assets/hooks/hooks.json`: a source audio file, and for each hook its `beat` length and `phase` (the time of beat 0).
  - Each part of the video plays a beat range of the hook (`from`, `to`, `repeat`) and lists the photos for that stretch. See `campaigns/esr-beat-hooks/` for a worked example.
  - Play a hook once, at its original length. Don't loop it to make a video longer unless asked: Bowtie Effect disliked hearing the music replay.
  - No "real job photo" badges and no fine print on the end card: Bowtie Effect finds them cluttered. This only works when every before/after pair is the same job; the Before / After tags and the license stay.
  - Captions must match the photo they sit on. Run before/after photos as pairs of the same job, each with its own caption and a Before / After `tag`.
  - A shot with `"clip": true` plays the hook's own footage in sync with the music instead of a photo (the hook needs `video` and `videoStart` in `hooks.json`).
  - The look comes from `brand` in `spec.json`. Without extra fields it is Expert Stone Repair's gold serif on a dark end card. Optional fields: `accent`, `accentLight`, `ctaText`, `card`, `cardText`, `cardAccent`, `display: "sans"`, `cta`, `mark`, `logoWidth`. See `campaigns/qfr-beat-hooks/` for a light end card.
  - Run `python3 tools/beat_track.py campaigns/<campaign>`, then `node tools/beat_render.js campaigns/<campaign> --preview`, then without `--preview`.
  - Give before and after photos the same treatment. Don't grade one to look worse.
  - Music we didn't make needs permission or a license before it is posted. Note the status in the campaign README.

### 3. Build and publish the review page

1. Write `campaigns/<campaign>/review.json`. Copy the last one; the fields are `client, client_slug, month (YYYY-MM), title, intro, meta[], accent, contact, videos[{id,title,length,job,audience,tags[],primary,headline,poster_at?}], compliance{doneTitle,done[],todoTitle,todo[]}, copyNote, footer`.
2. Run `python3 review-kit/build.py campaigns/<campaign>`. This writes `review-dist/` (index.html, review.json, MP4s, posters).
3. Publish it as an artifact:
   - **New client page:** `publish_files` with every file in `review-dist/`. Then `read_declaration`, then `declare_capabilities` with
     `{"db": {}, "user": {"scopes": ["profile"]}, "comments": {"composer_only": true}}`.
     The page has to declare these or its buttons can't save.
   - **Next month, same client:** one artifact per client, reused, so the link they bookmarked keeps working. `list_files`, then `publish_files` with `mode: "replace"` and the new files.
     - Old feedback stays in the db. The page keeps months apart through the `month` field, and shows only the current `month`.
     - Read last month's feedback (step 1) **before** you replace the page.
4. Write the artifact slug and URL in `clients/<slug>/profile.md`.

### 4. Share with the client (the user does this; Claude can't change sharing)

Use the artifact's Share menu and invite the owner by email:
- **Editor:** gets the Approve / Needs changes buttons and the notes boxes, all saved to the db. Use this for client owners.
- **Commenter / Viewer:** the page switches to "Comment on this video" buttons, and feedback arrives as comments.
- Neither: if someone opens the page without signing in, it tells them to text notes to `contact`.

A comment sent to Claude on the artifact wakes the session that published it.

## Compliance (every client, every video)

- No competitor names. Compare product *types*, and say "can", not "will". Don't make claims we can't back up.
- Label AI footage "Dramatization" and animations "Illustration". Label before/after shots for what they really show.
- Put the contractor license on every end card where the state requires it (Nevada: NV license number).
- No warranty, lifespan or price claims unless the client has written terms.
- Turn on the platform's AI-content label for any video with AI footage.
- Each client's own rules are in `clients/<slug>/profile.md`. Read them before scripting.

## Git

Commit `spec.json`, `review.json`, `out/`, and the client files. `build/` and `review-dist/` are generated.
