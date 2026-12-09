#!/usr/bin/env node
/**
 * Render beat-cut videos (photos cut to a music hook, no voiceover):
 *   node tools/beat_render.js campaigns/<campaign> [video_id ...] [--preview]
 *   --preview  writes one still per shot plus the end card to build/preview/<id>/ (fast check)
 * Needs: the track built first (python3 tools/beat_track.py campaigns/<campaign>).
 *
 * spec.json, per video: { id, hook, end: {headline, fine}, parts: [...] }
 * Each part plays beats [from, to) of the hook, `repeat` times, and carries the pictures for that stretch:
 *   cuts: [beats]      where the photo changes, counted from the start of the part   (or)
 *   cutEvery: n        change photo every n beats
 *   shots: [{src, word?, tag?, pos?}]   photos in order; `word` is the big caption for that photo, `tag` a small label above it (Before / After)
 *                      a shot with `clip: true` plays the hook's own footage in sync with the music instead of a photo
 *                      (hooks.json gives the hook a `video` and `videoStart`); `notBefore` holds on that source time until the footage reaches it
 *   badge, headline, headlineBeats, flash (white flash on the first frame), endCardFrom (beats), end (all end card)
 */
const fs = require('fs'), path = require('path'), { spawn, execFileSync } = require('child_process');
const { chromium } = require('playwright');

const args = process.argv.slice(2), preview = args.includes('--preview');
const pos = args.filter(a => !a.startsWith('--'));
if (!pos.length) { console.error('usage: node tools/beat_render.js campaigns/<campaign> [video_id ...] [--preview]'); process.exit(1); }
const ROOT = path.resolve(pos[0]), only = pos.slice(1);
const SPEC = JSON.parse(fs.readFileSync(path.join(ROOT, 'spec.json'), 'utf8'));
const OUT = path.join(ROOT, 'out');
fs.mkdirSync(OUT, { recursive: true });

function timeline(v) {
  const track = JSON.parse(fs.readFileSync(path.join(ROOT, 'build', v.id + '.track.json'), 'utf8'));
  const hooksFile = path.join(ROOT, SPEC.hooks || 'assets/hooks/hooks.json');
  const hook = JSON.parse(fs.readFileSync(hooksFile, 'utf8')).hooks[v.hook];
  const beat = track.beat, shots = [];
  let endAt = null;
  v.parts.forEach((p, k) => {
    const t0 = track.parts[k].start, beats = (p.to - p.from) * (p.repeat || 1);
    const stop = p.end ? 0 : Math.min(beats, p.endCardFrom ?? beats);
    if (endAt === null && (p.end || p.endCardFrom != null)) endAt = t0 + stop * beat;
    if (!stop) return;
    const cuts = p.cuts ? [0, ...p.cuts] : Array.from({ length: Math.ceil(stop / p.cutEvery) }, (_, i) => i * p.cutEvery);
    const used = cuts.filter(c => c < stop);
    if (used.length !== p.shots.length) throw new Error(`${v.id} / ${p.name}: ${used.length} cuts but ${p.shots.length} shots`);
    used.forEach((c, i) => {
      const start = t0 + c * beat, next = t0 + (i + 1 < used.length ? used[i + 1] : stop) * beat;
      const clip = p.shots[i].clip ? footage(v, hook, hooksFile, shots.length, track.parts[k].src + c * track.beat, next - start, track.fps) : null;
      shots.push({ ...p.shots[i], ...clip, part: p.name, start, dur: next - start, badge: p.shots[i].badge ?? p.badge,
        flashAt: p.flash ? t0 : null, headline: p.headline, headlineFrom: t0,
        headlineUntil: t0 + (p.headlineBeats ?? stop) * beat });
    });
  });
  if (endAt === null) endAt = track.total;
  return { shots, endAt, total: track.total, fps: track.fps, kick: track.kick, hit: track.hit,
    brand: SPEC.brand, end: v.end, assets: 'file://' + path.join(ROOT, 'assets') + '/' };
}

// Cut the hook's footage for one shot into frames the page can step through.
function footage(v, hook, hooksFile, n, srcAt, dur, fps) {
  if (!hook.video) throw new Error(`${v.id}: hook ${v.hook} has no video in hooks.json`);
  const dir = path.join(ROOT, 'build/frames', v.id, String(n));
  fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', (srcAt - hook.videoStart).toFixed(4), '-t', (dur + 2 / fps).toFixed(4),
    '-i', path.join(path.dirname(hooksFile), hook.video),
    '-vf', `fps=${fps},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920`, '-q:v', '2', path.join(dir, '%05d.jpg')]);
  return { frames: 'file://' + dir + '/', frameCount: fs.readdirSync(dir).length, srcAt };
}

async function renderVideo(browser, v) {
  const T = timeline(v), FPS = T.fps;
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.addInitScript((tl) => { window.TIMELINE = tl; }, T);
  await page.goto('file://' + path.join(__dirname, 'beat_template.html'));
  await page.evaluate(() => window.READY);
  const nFrames = Math.ceil(T.total * FPS);
  console.log(`${v.id}: ${T.total.toFixed(1)}s, ${T.shots.length} shots, end card at ${T.endAt.toFixed(2)}s`);

  if (preview) {
    const dir = path.join(ROOT, 'build/preview', v.id);
    fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    const times = [...T.shots.map(s => s.start + Math.min(s.dur * 0.6, 0.35)), T.endAt + 1.2];
    for (let k = 0; k < times.length; k++) {
      await page.evaluate(t => window.renderFrame(t), times[k]);
      await page.screenshot({ path: path.join(dir, `${String(k).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 80 });
    }
    await page.close(); return;
  }

  const silent = path.join(ROOT, 'build', v.id + '.video.mp4');
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '22', '-maxrate', '9M', '-bufsize', '18M', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', silent], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => ff.on('close', c => c ? rej(new Error('ffmpeg ' + c)) : res()));
  for (let i = 0; i < nFrames; i++) {
    await page.evaluate(t => window.renderFrame(t), i / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 150 === 0) process.stdout.write(`  ${v.id} ${i}/${nFrames}\n`);
  }
  ff.stdin.end(); await done; await page.close();

  const outFile = path.join(OUT, `${v.id}.mp4`);
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', silent, '-i', path.join(ROOT, 'build', v.id + '.track.wav'),
    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', outFile]);
  console.log('  wrote', path.relative(process.cwd(), outFile));
}

(async () => {
  const browser = await chromium.launch();
  for (const v of SPEC.videos.filter(v => v.hook && (!only.length || only.includes(v.id)))) await renderVideo(browser, v);
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
