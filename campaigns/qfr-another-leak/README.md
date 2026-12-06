# Quality First Restoration: "Another leak" (meme Reel)

Organic social post, not a paid ad.

9:16, 9.2s. Built in [HyperFrames](https://hyperframes.heygen.com) (`index.html`), not `tools/render.js`. Ends on the explosion, with no end card.

- Final: `out/another-leak.mp4`
- Re-render: `npx hyperframes@0.10.15 check && npx hyperframes@0.10.15 render -o out/another-leak.mp4`
- Text: plain white Inter bold with a black outline, on screen from frame 1 to the end.

## Beats

| Time | Picture | On screen / sound |
|---|---|---|
| 0:00–0:05.1 | Real job, speed-ramped (`assets/leak-ramp.mp4`, made from `library/clips/qfr-shower-leak-copper-fitting.mp4` source 0–8.6s). Lands on the corroded copper tee at about 0:01.5, then plays at 1x. | Caption: "That feeling you get when you find another leak in your house". Music bed. |
| 0:05.1–0:09.2 | House explodes, with a water geyser (`assets/house-explosion.mp4`, from 1.0s). AI-generated in Higgsfield (Seedance 2.5), job `7a306d1a-dc3f-4b65-8a0e-e47e768cf851`. Blast at 0:05.8, with a camera shake. | Caption stays. Boom SFX (`assets/boom.mp3`, ElevenLabs) at 0:05.8; the music cuts under it. |

Speed ramp (source-time speed): 2x on the tile grab, smootherstep up to 5x by 1.3s, hold 5x to 3.7s through the pull and pan, then a long smootherstep down to 1x by 5.0s as it lands on the leak. The fast section uses frame blending (source frames averaged over a 180-degree shutter), so it reads as motion blur, not dropped frames.

## Compliance check

- [x] No competitor names, claims, prices or warranties.
- [x] No "Dramatization" label: the client's call, since the explosion is obvious hyperbole.
- [ ] Turn on the platform's AI-content label when posting. Instagram, TikTok and YouTube require it for realistic AI footage, whatever is on screen.
- [ ] Confirm the customer is fine with their shower being shown.
