# Stain Wranglers

- Business: Stain Wranglers LLC. Owner: Justin Brevik.
- Market: San Tan Valley and the East Valley, Arizona (Mesa, Gilbert, Queen Creek, Chandler, Gold Canyon, Scottsdale).
- Phone (480) 259-8178. Email stainwranglers@gmail.com. Instagram/Facebook/YouTube: @stainwranglers.
- Services: natural stone, travertine, marble, tile and grout, pavers and pool decks. Honing, polishing, sealing, stain and etch removal, crack and chip repair, color sealing.
- Positioning: "Craftsmen, not cleaners." Arizona's luxury hard-surface restoration specialist.
- Website source: repo `bgillins/stain-wranglers` (Astro). Real job photos are in `public/assets/photos/`, real job videos in `public/assets/video/`.

## Brand

- Palette: ink `#1b1713`, gold `#c9954f`, copper `#a9612c`, paper `#f8f4ec`, rust `#7d2f21`.
- Type: Bitter (slab serif) headings, Manrope body.
- Brand kit for video post: `brand/brand.json` + `brand/fonts/manrope-latin.woff2` (OFL, from the site repo). Hook text uses Manrope 800, ink on paper.
- Logo: SW monogram, `public/assets/images/sw-monogram.png` in the site repo. A copy is at `cast/justin/sw-monogram.png`.
- Older work shirts (polos) carry a green cactus "STAIN WRANGLERS" logo. The site and current tees use the gold SW. Use the gold SW unless told otherwise.
- Never mention carpet cleaning. They no longer offer it.

## Reusable cast, locations and voice

Each video picks one character, one location and that character's voice. Write new ones in the same format.

| Kind | Name | Folder | Higgsfield |
|------|------|--------|------------|
| Character | Justin (owner, on-camera tech) | `cast/justin/` | Element `f1c4a5d2-1af6-410b-a8df-6287f81a4f35` "Justin" (image job `13fdd3a3-0ec0-41ea-aab9-595622113352`). Confirmed as Justin by Bowtie, 2026-12-08. Always attach it. |
| Voice | Justin's real voice | `cast/justin/voice-ref.mp3` | Media `15bdaad9-e9d3-4bb6-b9c2-7a237b898c58` (upload; re-upload if expired) |
| Location | Backyard travertine pool deck | `locations/backyard-pool/` | Image job `f2a2554c-4a6d-4983-885f-21618c850726` |

Formats that use them are in `templates/` (start with `templates/caught-filming/`).

## Publishing

- Metricool brand "Stain Wranglers", blogId `7096018`, timezone America/Los_Angeles (Arizona is MST, one hour ahead in winter). Connected: Instagram @stainwranglers, TikTok @stain.wranglers, Facebook page, YouTube, LinkedIn, Google Business Profile.
- Video hosting for Metricool: upload the final to Higgsfield (`media_upload`, then PUT, then `media_confirm`) and pass its CloudFront URL as `media`. Metricool copies it to its own storage.
- TikTok needs `tiktokData.title`, which is the caption. Use the same text as the post.

## Review page

- Not published yet.

## Compliance rules for this client

- The site repo says license numbers, review counts, badges and certifications must not be invented. Use one only after the owner supplies it.
- Arizona ROC: if Stain Wranglers holds an ROC license, its number has to go on every end card. **Open question for the owner.**
- No "Dramatization" label on screen, ever (Bowtie, 2026-12-08).
- Platform AI-content tag (Instagram "AI info", TikTok AI-generated, YouTube altered content): **off**, by Bowtie's decision on 2026-12-08 for the first post. This overrides the general rule in CLAUDE.md for this client. Ask again if a platform starts requiring it.
- Justin's face and voice are used in AI videos. Bowtie confirmed his OK on 2026-12-08.
