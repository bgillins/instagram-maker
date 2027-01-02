// Draws the white labels of this reel as transparent 1080x1920 PNGs and joins them into labels.mov
// (one transparent video, so that the second label comes in exactly on the cut).
// Run from the repo root: node campaigns/nobody-will-notice-the-chip/tools/draw-labels.js
// Font: Barlow Condensed Medium (SIL Open Font Licence), file in assets/labels.
const { chromium } = require('playwright'), fs = require('fs'), { execFileSync } = require('child_process'), D = __dirname + '/../assets/labels/';
const FONT = fs.readFileSync(D + 'barlow-condensed-latin-500-normal.woff2').toString('base64');
const SIZE = 72, PAD = 28, RAD = 24;
// cx: centre of the label. rows: text, baseline, bottom of its box. frames: how long it stays (30 fps)
const LABELS = [
  { name: 'nobody-will-notice', frames: 123, cx: 547, top: 840, rows: [['\u{1F464}:', 924, 940], ['Nah, nobody will even notice', 1016, 1040], ['that chip', 1100, 1140]] },
  { name: 'me', frames: 172, cx: 520, top: 334, rows: [['Me:', 435, 483]] },
];
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const L of LABELS) {
    await p.setContent(`<style>@font-face{font-family:B;src:url(data:font/woff2;base64,${FONT})}body{margin:0}
      svg{position:absolute;left:0;top:0}text{font-family:B,'Noto Color Emoji';font-size:${SIZE}px;text-anchor:middle;white-space:pre}</style>
      <svg width="1080" height="1920"><path id="p" fill="#fff"/><g id="g" fill="#000"></g></svg>`);
    await p.evaluate(async ({ L, SIZE, PAD, RAD }) => {
      await document.fonts.load(`${SIZE}px B`); await document.fonts.ready;
      const g = document.getElementById('g'), boxes = []; let y = L.top;
      for (const [t, base, bottom] of L.rows) {
        const e = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        e.textContent = t; e.setAttribute('x', L.cx); e.setAttribute('y', base); g.appendChild(e);
        boxes.push([e.getBBox().width / 2 + PAD, y, bottom]); y = bottom;
      }
      // outline: down the right side, up the left side, every corner rounded (the inner ones too)
      const pts = []; boxes.forEach(([w, a, c]) => pts.push([L.cx + w, a], [L.cx + w, c]));
      [...boxes].reverse().forEach(([w, a, c]) => pts.push([L.cx - w, c], [L.cx - w, a]));
      const n = pts.length, d = [];
      for (let i = 0; i < n; i++) {
        const A = pts[(i + n - 1) % n], V = pts[i], Z = pts[(i + 1) % n];
        const l1 = Math.hypot(V[0] - A[0], V[1] - A[1]), l2 = Math.hypot(Z[0] - V[0], Z[1] - V[1]), r = Math.min(RAD, l1 / 2, l2 / 2);
        const a = [V[0] + (A[0] - V[0]) * r / l1, V[1] + (A[1] - V[1]) * r / l1], z = [V[0] + (Z[0] - V[0]) * r / l2, V[1] + (Z[1] - V[1]) * r / l2];
        const turn = (V[0] - A[0]) * (Z[1] - V[1]) - (V[1] - A[1]) * (Z[0] - V[0]) > 0 ? 1 : 0;
        d.push(`${i ? 'L' : 'M'}${a} A${r},${r} 0 0 ${turn} ${z}`);
      }
      document.getElementById('p').setAttribute('d', d.join(' ') + 'Z');
    }, { L, SIZE, PAD, RAD });
    await p.screenshot({ path: D + L.name + '.png', omitBackground: true });
  }
  await b.close();
  const inp = LABELS.flatMap(L => ['-loop', '1', '-framerate', '30', '-t', String(L.frames / 30 + .5), '-i', D + L.name + '.png']);
  const f = LABELS.map((L, i) => `[${i}:v]format=argb,trim=end_frame=${L.frames},setpts=N/30/TB[v${i}]`).join(';') + ';' + LABELS.map((_, i) => `[v${i}]`).join('') + `concat=n=${LABELS.length}:v=1[v]`;
  execFileSync('ffmpeg', ['-v', 'error', '-y', ...inp, '-filter_complex', f, '-map', '[v]', '-r', '30', '-c:v', 'qtrle', '-pix_fmt', 'argb', '-threads', '2', D + 'labels.mov'], { stdio: 'inherit' });
})();
