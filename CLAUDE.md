# instagram-maker

Short vertical videos (9:16, Reels/TikTok/Shorts) for Bowtie Effect's clients. Each month, each client approves the videos on a review page, and their feedback shapes the next month's videos.

## Layout

```
clients/<client-slug>/
  profile.md          who they are, brand, contact, license, compliance rules
  preferences.md      what they approved, rejected and asked for (append-only log, newest first)
  brand/              brand.json (colours, font file) + fonts/, used by post-kit
  cast/<name>/        reusable on-camera character: identity block, character sheet, voice-ref.mp3, Higgsfield IDs
    words/            word bank: the person's real recording of words AI voices get wrong
  locations/<place>/  reusable location: plate image + description block
templates/<format>/   reusable skit formats (beats, slots, workflow) for Seedance videos
campaigns/<campaign>/
  spec.json           voice, brand, videos -> scenes (see tools/render.js)
  post.json           post-production for a Seedance clip (see post-kit/build.py)
  post/               generated HyperFrames project (gitignored)
  assets/             photos, clips (Higgsfield), music, brand logo
  out/<id>.mp4 .srt   final renders (committed)
  review.json         review page config for this month
  review-dist/        built review page (gitignored, publish this)
  README.md           brief: scripts, ad copy, compliance review, sign-off list
tools/                voiceover.py, template.html (compositor), render.js
review-kit/           template.html + build.py: the reusable client review page
post-kit/             template.html + build.py: HyperFrames post-production (hook text, labels, word fixes)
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
- On-camera characters: use the client's element in the Higgsfield library (`clients/<slug>/cast/<name>/`, or search with `elements_search`). It is the source of truth. Don't generate a replacement sheet; if a still doesn't look right, say so and ask.
- Watch every render for a voiceover line that doesn't match its picture. Use `clipStart` to choose which part of a clip plays.
- **Post-production for a finished Seedance clip** (hook text, word fixes) runs in HyperFrames through `post-kit/`. Don't regenerate the video for any of these.
  1. Write `campaigns/<campaign>/post.json`:
     - `client_slug`, `source` (the raw clip in `out/`), `output`, `fps` (24 for Seedance), `crf` (18).
     - `hook {lines[], end, bottom, size}`: one string per line, so the line breaks are yours. Keep about 17 characters per line at size 74. It shows from frame 0 and fades out just before `end`. `bottom` is the y of its lower edge, at most 1248.
     - `end_line {lines[], start, bottom, size}`: smaller pills from `start` to the end, for the company name, license number and phone where the state requires the license in ads (California: CSLB number). Put it where nothing happens in the last beat (often the top band, `bottom` about 430). Start it at least 2.5s before the end: `hyperframes check` warns when a closing line is on screen under 2s. Default size 40; lines of up to about 30 characters fit.
     - `word_fixes[{word, why, clip, at, mute[4], volume, eq, gain_db}]`: `clip` comes from the cast word bank. `mute` is `[full until, silent from, silent until, full again]` on the source audio. `gain_db` is a number or `[[t, dB], ...]`. `eq` is `indoor-to-outdoor` or `none`.
  2. Run `python3 post-kit/build.py campaigns/<campaign> --preview`. Look at `post/snapshots/contact-sheet.jpg`: the text must not cover a face or the gag. Pick the hook band by watching where heads go over the whole clip.
  3. Run `python3 post-kit/build.py campaigns/<campaign>` to render. The script runs `hyperframes check` first and stops on errors. The TikTok right-edge warning is fine for lines that end before x 900.
  4. Check a word fix by ear and on a spectrogram. Speech-to-text doesn't catch mispronunciations.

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
- Never put a "Dramatization" label on screen (Bowtie, 2026-12-08). Label animations "Illustration". Label before/after shots for what they really show.
- Put the contractor license on every end card where the state requires it (Nevada: NV license number).
- No warranty, lifespan or price claims unless the client has written terms.
- Turn on the platform's AI-content label for any video with AI footage.
- Each client's own rules are in `clients/<slug>/profile.md`. Read them before scripting.

## Git

Commit `spec.json`, `review.json`, `out/`, and the client files. `build/` and `review-dist/` are generated.
