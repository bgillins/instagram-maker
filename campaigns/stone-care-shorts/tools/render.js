#!/usr/bin/env node
/**
 * Render short "text hook over footage" videos: node tools/render.js [video_id ...] [--preview]
 *   --preview  writes still frames to build/preview/<id>/ instead of a video (fast check)
 * Scenes are timed by "dur" (seconds). A scene with a "vo" line lasts at least as long as the line.
 * Needs: clip frames in build/frames/<clip>/ (tools/frames.sh) and, for "vo" lines, python3 tools/voiceover.py.
 */
const fs = require('fs'), path = require('path'), crypto = require('crypto'), { spawn, execFileSync } = require('child_process');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const SPEC = JSON.parse(fs.readFileSync(path.join(ROOT, 'spec.json'), 'utf8'));
const FPS = 30, VO_LEAD = 0.25, VO_TAIL = 0.35, END_DUR = 2.8;
const args = process.argv.slice(2), preview = args.includes('--preview');
const only = args.filter(a => !a.startsWith('--'));
const OUT = path.join(ROOT, 'out');
fs.mkdirSync(OUT, { recursive: true });

const voHash = (text) => crypto.createHash('sha1').update(SPEC.voice.id + SPEC.voice.model + text).digest('hex').slice(0, 12);

function timeline(v) {
  let t = 0;
  const scenes = v.scenes.map((sc) => {
    let dur = sc.dur || (sc.type === 'end' ? END_DUR : 3), vo = null;
    if (sc.vo) {
      const h = voHash(sc.vo), meta = JSON.parse(fs.readFileSync(path.join(ROOT, 'build/vo', h + '.json'), 'utf8'));
      vo = { mp3: path.join(ROOT, 'build/vo', h + '.mp3'), start: t + VO_LEAD, end: t + VO_LEAD + meta.duration, text: sc.vo };
      dur = Math.max(dur, VO_LEAD + meta.duration + VO_TAIL + (sc.type === 'end' ? 1.4 : 0));
    }
    const s = { ...sc, start: t, dur, voice: vo };
    if (sc.type === 'clip') s.frames = fs.readdirSync(path.join(ROOT, 'build/frames', sc.clip)).length;
    t += dur;
    return s;
  });
  const disclosures = [];
  if (v.scenes.some(s => s.type === 'clip')) disclosures.push('Scenes marked “Dramatization” are AI-generated illustrations, not footage of actual jobs.');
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
    for (const sc of T.scenes) {
      // one still just before each text change, plus the end of the scene
      const marks = [...(sc.texts || []).map(x => x.at).filter(a => a > 0).map(a => a - 0.05), sc.dur - 0.05];
      for (const m of marks) {
        await page.evaluate(t => window.renderFrame(t), sc.start + m);
        await page.screenshot({ path: path.join(dir, `${String(k++).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 80 });
      }
    }
    await page.close(); return;
  }

  const silent = path.join(ROOT, 'build', v.id + '.video.mp4');
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', silent], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => ff.on('close', c => c ? rej(new Error('ffmpeg ' + c)) : res()));
  for (let i = 0; i < nFrames; i++) {
    await page.evaluate(t => window.renderFrame(t), i / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await done; await page.close();

  // Audio: music bed; voice lines (if any) at their offsets with the music ducked underneath.
  const music = path.join(ROOT, 'assets/music', (v.music || 'bed1') + '.mp3');
  const voices = T.scenes.filter(s => s.voice).map(s => s.voice);
  const inputs = ['-stream_loop', '-1', '-i', music], filters = [];
  const fadeOut = `afade=t=out:st=${(T.total - 1.2).toFixed(2)}:d=1.2`;
  let final;
  if (voices.length) {
    voices.forEach((vo, i) => { inputs.push('-i', vo.mp3); const ms = Math.round(vo.start * 1000); filters.push(`[${i + 2}:a]adelay=${ms}|${ms},aresample=48000[v${i}]`); });
    filters.push(voices.map((_, i) => `[v${i}]`).join('') + `amix=inputs=${voices.length}:normalize=0:dropout_transition=0,asplit[vo1][vo2]`);
    filters.push(`[1:a]atrim=0:${T.total.toFixed(2)},volume=0.30,afade=t=in:d=0.4,${fadeOut},aresample=48000[mb]`);
    filters.push(`[mb][vo2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[mbd];[vo1][mbd]amix=inputs=2:normalize=0[mx]`);
    final = '[mx]';
  } else {
    filters.push(`[1:a]atrim=0:${T.total.toFixed(2)},afade=t=in:d=0.3,${fadeOut},aresample=48000[mx]`);
    final = '[mx]';
  }
  const outFile = path.join(OUT, `${v.id}.mp4`);
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', silent, ...inputs, '-filter_complex', filters.join(';') + `;${final}loudnorm=I=-15:TP=-1.5:LRA=11[a]`,
    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', T.total.toFixed(2), '-movflags', '+faststart', outFile]);

  // SRT: the on-screen text (and the voice line where there is one), for platforms that take a caption file
  const fmt = s => new Date(s * 1000).toISOString().substr(11, 12).replace('.', ',');
  const cues = [];
  T.scenes.forEach(s => {
    if (s.voice) cues.push([s.voice.start, s.voice.end + 0.2, s.voice.text]);
    else (s.texts || []).forEach((x, i, all) => cues.push([s.start + x.at, s.start + (all[i + 1] ? all[i + 1].at : s.dur), x.text.replace(/\n/g, ' ')]));
  });
  fs.writeFileSync(path.join(OUT, `${v.id}.srt`), cues.map((c, i) => `${i + 1}\n${fmt(c[0])} --> ${fmt(c[1])}\n${c[2]}\n`).join('\n'));
  console.log('  wrote', path.relative(ROOT, outFile));
}

(async () => {
  const browser = await chromium.launch();
  const vids = SPEC.videos.filter(v => !only.length || only.includes(v.id));
  const conc = preview ? 6 : 3;
  for (let i = 0; i < vids.length; i += conc) await Promise.all(vids.slice(i, i + conc).map(v => renderVideo(browser, v)));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
