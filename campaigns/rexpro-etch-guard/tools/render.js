#!/usr/bin/env node
/**
 * Render campaign videos: node tools/render.js [video_id ...] [--preview]
 *   --preview  only writes a few still frames per scene to build/preview/<id>/ (fast check)
 * Needs: voiceover generated first (python3 tools/voiceover.py), clip frames in build/frames/.
 */
const fs = require('fs'), path = require('path'), crypto = require('crypto'), { spawn, execFileSync } = require('child_process');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const SPEC = JSON.parse(fs.readFileSync(path.join(ROOT, 'spec.json'), 'utf8'));
const FPS = 30, LEAD = 0.35, TAIL = 0.3, END_HOLD = 2.2;
const args = process.argv.slice(2), preview = args.includes('--preview');
const only = args.filter(a => !a.startsWith('--'));
const OUT = path.join(ROOT, 'out');
fs.mkdirSync(OUT, { recursive: true });

const voHash = (text) => crypto.createHash('sha1').update(SPEC.voice.id + SPEC.voice.model + text).digest('hex').slice(0, 12);

function timeline(v) {
  let t = 0;
  const scenes = v.scenes.map((sc, i) => {
    const h = voHash(sc.vo), vo = JSON.parse(fs.readFileSync(path.join(ROOT, 'build/vo', h + '.json'), 'utf8'));
    const lead = i === 0 ? 0.2 : LEAD;
    const dur = lead + vo.duration + TAIL + (sc.type === 'end' ? END_HOLD : 0);
    const s = { ...sc, start: t, dur, voStart: t + lead, mp3: path.join(ROOT, 'build/vo', h + '.mp3'),
      words: vo.words.map(w => ({ w: w.w, s: w.s + t + lead, e: w.e + t + lead })) };
    t += dur;
    return s;
  });
  const types = new Set(v.scenes.map(s => s.type)), badges = v.scenes.map(s => s.badge || '').join(' ');
  const disclosures = [];
  if (types.has('clip')) disclosures.push('Scenes marked “Dramatization” are AI-generated and are not actual product test footage.');
  if (types.has('diagram') || types.has('etch')) disclosures.push('Diagrams are simplified illustrations.');
  if (/Restoration result/.test(badges)) disclosures.push('Before/after photos show restoration work (honing & polishing), not RexPro Etch Guard performance.');
  return { scenes, total: t, disclosures };
}

async function renderVideo(browser, v) {
  const T = timeline(v);
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.addInitScript(([tl, brand]) => { window.TIMELINE = tl; window.BRAND = brand; }, [T, SPEC.brand]);
  await page.goto('file://' + path.join(__dirname, 'template.html'));
  await page.evaluate(() => window.READY);
  const nFrames = Math.ceil(T.total * FPS);
  console.log(`${v.id}: ${T.total.toFixed(1)}s, ${nFrames} frames`);

  if (preview) {
    const dir = path.join(ROOT, 'build/preview', v.id); fs.mkdirSync(dir, { recursive: true });
    let k = 0;
    for (const sc of T.scenes) for (const f of [0.55, 0.92]) {
      await page.evaluate(t => window.renderFrame(t), sc.start + sc.dur * f);
      await page.screenshot({ path: path.join(dir, `${String(k++).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 80 });
    }
    await page.close(); return;
  }

  const silent = path.join(ROOT, 'build', v.id + '.video.mp4');
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', silent], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => ff.on('close', c => c ? rej(new Error('ffmpeg ' + c)) : res()));
  for (let i = 0; i < nFrames; i++) {
    await page.evaluate(t => window.renderFrame(t), i / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 150 === 0) process.stdout.write(`  ${v.id} ${i}/${nFrames}\n`);
  }
  ff.stdin.end(); await done; await page.close();

  // Audio: each VO line at its offset, optional music bed ducked underneath.
  const music = path.join(ROOT, 'assets/music/bed.mp3');
  const inputs = [], filters = [];
  T.scenes.forEach((s, i) => { inputs.push('-i', s.mp3); filters.push(`[${i + 1}:a]adelay=${Math.round(s.voStart * 1000)}|${Math.round(s.voStart * 1000)},aresample=48000[v${i}]`); });
  let mix = T.scenes.map((_, i) => `[v${i}]`).join('') + `amix=inputs=${T.scenes.length}:normalize=0:dropout_transition=0[vo]`;
  let final = '[vo]';
  if (fs.existsSync(music)) {
    const mi = T.scenes.length + 1; inputs.push('-stream_loop', '-1', '-i', music);
    filters.push(`[${mi}:a]atrim=0:${T.total.toFixed(2)},volume=0.16,afade=t=in:d=0.8,afade=t=out:st=${(T.total - 1.5).toFixed(2)}:d=1.5,aresample=48000[mb]`);
    mix += `;[vo]asplit[vo1][vo2];[mb][vo2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[mbd];[vo1][mbd]amix=inputs=2:normalize=0[mx]`;
    final = '[mx]';
  }
  filters.push(mix);
  const outFile = path.join(OUT, `${v.id}.mp4`);
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', silent, ...inputs, '-filter_complex', filters.join(';') + `;${final}loudnorm=I=-14:TP=-1.5:LRA=11[a]`,
    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', T.total.toFixed(2), '-movflags', '+faststart', outFile]);
  // SRT captions for platforms that take a caption file
  const srt = [], fmt = s => new Date(s * 1000).toISOString().substr(11, 12).replace('.', ',');
  T.scenes.forEach((s, i) => srt.push(`${i + 1}\n${fmt(s.voStart)} --> ${fmt(s.words[s.words.length - 1].e + 0.2)}\n${s.vo}\n`));
  fs.writeFileSync(path.join(OUT, `${v.id}.srt`), srt.join('\n'));
  console.log('  wrote', path.relative(ROOT, outFile));
}

(async () => {
  const browser = await chromium.launch();
  const vids = SPEC.videos.filter(v => !only.length || only.includes(v.id));
  const conc = preview ? 5 : 3;
  for (let i = 0; i < vids.length; i += conc) await Promise.all(vids.slice(i, i + conc).map(v => renderVideo(browser, v)));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
