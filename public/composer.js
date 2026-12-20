// 9:16 Short composer: renders the video in the browser with canvas + MediaRecorder (no ffmpeg needed)
// source: an <img> (photo mode) or [{url, start}] avatar clips. The voice audio is the master clock.
export async function composeShort({ source, audioUrl, title, subs, captions = true, onProgress, onStatus = () => {}, audioContext }) {
  const W = 1080, H = 1920, FPS = 30;
  await document.fonts.load('700 64px "Noto Sans Tamil"');
  const canvas = document.createElement('canvas'); canvas.width = W; canvas.height = H;
  const ctx = canvas.getContext('2d');

  await waitVisible(onStatus);
  const audio = new Audio(audioUrl); audio.preload = 'auto';
  await withTimeout(new Promise((ok, err) => { if (audio.readyState >= 1) ok(); audio.onloadedmetadata = ok;
    audio.onerror = () => err(new Error('Could not load the voice')); }), 15000, 'Voice did not load');
  const dur = audio.duration;

  const clips = Array.isArray(source) ? await Promise.all(source.map(async c => {
    const v = document.createElement('video'); v.muted = true; v.playsInline = true; v.preload = 'auto'; v.src = c.url; v.load();
    await withTimeout(new Promise((ok, err) => { if (v.readyState >= 2) ok(); v.onloadeddata = ok; v.oncanplay = ok;
      v.onerror = () => err(new Error('Could not load the avatar video')); }), 20000, 'Avatar video did not load');
    return { v, start: c.start };
  })) : null;
  let active = null;
  const frameSource = t => {
    if (!clips) return source;
    let c = clips[0]; for (const x of clips) if (t >= x.start) c = x;
    if (c !== active) { active?.v.pause(); active = c; c.v.currentTime = Math.max(0, t - c.start); c.v.play().catch(() => {}); }
    return c.v;
  };

  const ac = audioContext || new AudioContext();
  if (ac.state !== 'running') await ac.resume().catch(() => {});
  const dest = ac.createMediaStreamDestination();
  ac.createMediaElementSource(audio).connect(dest);
  const stream = new MediaStream([...canvas.captureStream(FPS).getVideoTracks(), ...dest.stream.getAudioTracks()]);
  const mime = ['video/mp4;codecs=avc1,mp4a', 'video/mp4', 'video/webm;codecs=vp9,opus', 'video/webm']
    .find(m => MediaRecorder.isTypeSupported(m));
  const rec = new MediaRecorder(stream, { mimeType: mime, videoBitsPerSecond: 6e6 });
  const chunks = []; rec.ondataavailable = e => e.data.size && chunks.push(e.data);

  const draw = () => {
    const t = audio.currentTime;
    const src = frameSource(t), isVideo = !!clips;
    const sw = isVideo ? src.videoWidth : src.naturalWidth;
    const sh = isVideo ? src.videoHeight : src.naturalHeight;
    // blurred background
    ctx.save(); ctx.filter = 'blur(40px) brightness(0.7)';
    const bs = Math.max(W / sw, H / sh) * 1.1;
    ctx.drawImage(src, (W - sw * bs) / 2, (H - sh * bs) / 2, sw * bs, sh * bs); ctx.restore();
    // main face, centered (slow zoom in photo mode)
    const zoom = isVideo ? 1 : 1 + 0.06 * (t / dur);
    const fw = W * zoom, fh = sh * (W / sw) * zoom;
    ctx.drawImage(src, (W - fw) / 2, (H - fh) / 2, fw, fh);
    // title
    if (title) {
      ctx.font = '800 76px "Noto Sans Tamil", sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      const tw = Math.min(ctx.measureText(title).width + 60, W - 40);
      ctx.fillStyle = 'rgba(0,0,0,.65)'; roundRect(ctx, (W - tw) / 2, 170, tw, 120, 24); ctx.fill();
      ctx.fillStyle = '#ffd400'; ctx.fillText(title, W / 2, 232, W - 80);
    }
    // captions
    const cap = captions && subs.find(s => t >= s.start && t <= s.end + 0.15);
    if (cap) {
      ctx.font = '800 66px "Noto Sans Tamil", sans-serif'; ctx.textAlign = 'center'; ctx.lineJoin = 'round';
      wrap(ctx, cap.text, W - 140).forEach((line, i, arr) => {
        const y = H - 430 + (i - (arr.length - 1) / 2) * 86;
        ctx.lineWidth = 14; ctx.strokeStyle = '#000'; ctx.strokeText(line, W / 2, y);
        ctx.fillStyle = '#fff'; ctx.fillText(line, W / 2, y);
      });
    }
    onProgress?.(Math.min(1, t / dur));
  };

  return new Promise((resolve, reject) => {
    let raf;
    const loop = () => { draw(); raf = requestAnimationFrame(loop); };
    let lastT = -1, stuckSince = Date.now();
    const watchdog = setInterval(() => {
      if (document.hidden) { stuckSince = Date.now(); return; } // paused while hidden, not stuck
      if (audio.currentTime !== lastT) { lastT = audio.currentTime; stuckSince = Date.now(); return; }
      ac.resume().catch(() => {}); audio.play().catch(() => {});
      if (Date.now() - stuckSince > 15000) { clearInterval(watchdog); try { rec.stop(); } catch {}
        reject(new Error('Rendering got stuck (browser paused the audio). Click Generate again and keep this tab open.')); }
    }, 1000);
    const onVis = () => { if (document.hidden) { audio.pause(); clips?.forEach(c => c.v.pause()); rec.state === 'recording' && rec.pause();
        onStatus('⏸️ Paused: come back to this tab to continue rendering'); }
      else { rec.state === 'paused' && rec.resume(); audio.play().catch(() => {}); active?.v.play().catch(() => {});
        onStatus('🎬 Rendering Short... (keep this tab open)'); } };
    document.addEventListener('visibilitychange', onVis);
    rec.onstop = () => { clearInterval(watchdog); document.removeEventListener('visibilitychange', onVis);
      cancelAnimationFrame(raf); if (!audioContext) ac.close(); clips?.forEach(c => c.v.pause());
      resolve({ blob: new Blob(chunks, { type: mime.split(';')[0] }), ext: mime.includes('mp4') ? 'mp4' : 'webm' }); };
    audio.onended = () => setTimeout(() => rec.state !== 'inactive' && rec.stop(), 300);
    draw(); rec.start(500); loop();
    audio.play().catch(reject);
  });
}

function roundRect(c, x, y, w, h, r) { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r);
  c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
function wrap(c, text, max) {
  const lines = []; let cur = '';
  for (const w of text.split(/\s+/)) { const t = cur ? cur + ' ' + w : w;
    if (c.measureText(t).width > max && cur) { lines.push(cur); cur = w; } else cur = t; }
  if (cur) lines.push(cur); return lines.slice(0, 3);
}

function withTimeout(p, ms, msg) {
  return Promise.race([p, new Promise((_, err) => setTimeout(() => err(new Error(`${msg}. Click Generate again.`)), ms))]);
}
function waitVisible(onStatus) {
  if (!document.hidden) return Promise.resolve();
  onStatus('⏸️ Come back to this tab to start rendering');
  return new Promise(ok => document.addEventListener('visibilitychange', function f() {
    if (!document.hidden) { document.removeEventListener('visibilitychange', f); ok(); } }));
}
