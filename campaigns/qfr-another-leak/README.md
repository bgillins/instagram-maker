# Quality First Restoration: "Another leak" (meme Reel)

9:16, 9.9s. Built in [HyperFrames](https://hyperframes.heygen.com) (`index.html`), not `tools/render.js`. Ends on the explosion, with no end card.

- Final: `out/another-leak.mp4`
- Re-render: `npx hyperframes@0.10.15 check && npx hyperframes@0.10.15 render -o out/another-leak.mp4`
- Text: plain white Inter bold with a black outline.

## Beats

| Time | Picture | On screen / sound |
|---|---|---|
| 0:00–0:05.9 | Real job, speed-ramped (`assets/leak-ramp.mp4`, made from `library/clips/qfr-shower-leak-copper-fitting.mp4` source 0–8.6s). Tile comes off at 1x, ramps smoothly up to 4x through the pull and the pan into the cavity, then eases back to 1x as it lands on the corroded copper tee at 0:02.2. | Music bed. From 0:02.9: "That feeling you get when you find another leak in your house" |
| 0:05.9–0:09.9 | House explodes, with a water geyser (`assets/house-explosion.mp4`, from 1.0s). AI-generated in Higgsfield (Seedance 2.5), job `7a306d1a-dc3f-4b65-8a0e-e47e768cf851`. Blast at 0:06.6, with a camera shake. | Caption stays up. Boom SFX (`assets/boom.mp3`, ElevenLabs) at 0:06.6; the music cuts under it. |

Speed curve (source-time speed): 1x for 0–0.7s, smoothstep to 4x by 1.4s, hold to 4.0s, smoothstep back to 1x by 4.9s, then 1x to 8.6s.

## Compliance check

- [x] No competitor names, claims, prices or warranties.
- [x] No "Dramatization" label: the client's call, since the explosion is obvious hyperbole.
- [ ] Turn on the platform's AI-content label when posting. Instagram, TikTok and YouTube require it for realistic AI footage, whatever is on screen.
- [ ] License: if Quality First's state requires the license number in ads, it needs to go on screen. It isn't on file yet (see `clients/quality-first-restoration/profile.md`).
- [ ] Confirm the customer is fine with their shower being shown.
