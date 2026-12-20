// 9:16 Short composer: renders frame by frame with WebCodecs (no real-time recording), so the
// avatar's lips, the voice and the captions sit on one exact timeline.
import { Muxer, ArrayBufferTarget } from './vendor/mp4-muxer.js';
import { createFile, DataStream } from './vendor/mp4box.js';

const W = 1080, H = 1920, FPS = 30, SR = 48000;

// source: an <img> (photo mode) or [{url, start}] avatar clips. The voice file is always the audio track.
export async function composeShort({ source, audioUrl, title, subs, captions = true, onProgress, onStatus = () => {} }) {
  if (!('VideoEncoder' in window)) throw new Error('This browser cannot render video. Use the latest Chrome or Edge.');
  await document.fonts.load('700 64px "Noto Sans Tamil"');

  onStatus('🎬 Preparing...');
  const voice = await decodeVoice(audioUrl);
  const total = voice.duration;
  const clips = Array.isArray(source) ? await Promise.all(source.map(loadClip)) : null;

  const vCodec = await pick(['avc1.640028', 'avc1.4d0028', 'vp09.00.40.08'], c =>
    VideoEncoder.isConfigSupported({ codec: c, width: W, height: H, bitrate: 6e6, framerate: FPS }));
  const aCodec = await pick(['mp4a.40.2', 'opus'], c =>
    AudioEncoder.isConfigSupported({ codec: c, sampleRate: SR, numberOfChannels: 1, bitrate: 128000 }));
  if (!vCodec || !aCodec) throw new Error('This browser cannot encode video. Use the latest Chrome or Edge.');

  const muxer = new Muxer({
    target: new ArrayBufferTarget(), fastStart: 'in-memory', firstTimestampBehavior: 'offset',
    video: { codec: vCodec.startsWith('avc1') ? 'avc' : 'vp9', width: W, height: H, frameRate: FPS },
    audio: { codec: aCodec === 'opus' ? 'opus' : 'aac', sampleRate: SR, numberOfChannels: 1 },
  });
  let encErr = null;
  const venc = new VideoEncoder({ output: (c, m) => muxer.addVideoChunk(c, m), error: e => encErr = e });
  venc.configure({ codec: vCodec, width: W, height: H, bitrate: 6e6, framerate: FPS, ...(vCodec.startsWith('avc1') ? { avc: { format: 'avc' } } : {}) });
  const aenc = new AudioEncoder({ output: (c, m) => muxer.addAudioChunk(c, m), error: e => encErr = e });
  aenc.configure({ codec: aCodec, sampleRate: SR, numberOfChannels: 1, bitrate: 128000 });

  // audio track: the full-quality voice
  const pcm = voice.getChannelData(0);
  for (let i = 0; i < pcm.length; i += 4800) {
    const part = pcm.slice(i, i + 4800);
    const ad = new AudioData({ format: 'f32-planar', sampleRate: SR, numberOfFrames: part.length, numberOfChannels: 1,
      timestamp: Math.round(i / SR * 1e6), data: part });
    aenc.encode(ad); ad.close();
  }

  // video track: one frame at a time
  const canvas = new OffscreenCanvas(W, H), ctx = canvas.getContext('2d');
  const frames = Math.ceil(total * FPS);
  onStatus('🎬 Rendering Short...');
  for (let i = 0; i < frames; i++) {
    if (encErr) throw encErr;
    const t = i / FPS;
    let src = source;
    if (clips) {
      let c = clips[0]; for (const x of clips) if (t >= x.start) c = x;
      for (const x of clips) if (x !== c && x.start < c.start) x.close(); // free finished parts
      src = await c.frameAt(t - c.start);
    }
    draw(ctx, src, t, total, title, captions && subs);
    const vf = new VideoFrame(canvas, { timestamp: Math.round(t * 1e6), duration: Math.round(1e6 / FPS) });
    venc.encode(vf, { keyFrame: i % (FPS * 2) === 0 }); vf.close();
    while (venc.encodeQueueSize > 8) await new Promise(r => setTimeout(r, 5));
    if (i % 15 === 0) { onProgress?.(i / frames); await new Promise(r => setTimeout(r, 0)); }
  }
  clips?.forEach(c => c.close());
  await venc.flush(); await aenc.flush();
  if (encErr) throw encErr;
  muxer.finalize();
  onProgress?.(1);
  return { blob: new Blob([muxer.target.buffer], { type: 'video/mp4' }), ext: 'mp4' };
}

async function decodeVoice(url) {
  const buf = await (await fetch(url)).arrayBuffer();
  const tmp = new OfflineAudioContext(1, SR, SR);
  const decoded = await tmp.decodeAudioData(buf);
  if (decoded.sampleRate === SR && decoded.numberOfChannels === 1) return decoded;
  const off = new OfflineAudioContext(1, Math.ceil(decoded.duration * SR), SR);
  const s = off.createBufferSource(); s.buffer = decoded; s.connect(off.destination); s.start();
  return off.startRendering();
}

// Decode an avatar clip with WebCodecs and hand out frames in time order (no <video> seeking).
async function loadClip(c) {
  const buf = await (await fetch(c.url)).arrayBuffer();
  const { config, samples } = await demux(buf);
  // B-frames shift composition times (the first frame isn't at 0); make the first shown frame t=0.
  const t0 = Math.min(...samples.map(x => x.cts / x.timescale));
  const queue = []; let decErr = null, fed = 0, last = null, done = false;
  const dec = new VideoDecoder({ output: f => queue.push(f), error: e => decErr = e });
  dec.configure(config);
  const feed = () => {
    while (fed < samples.length && dec.decodeQueueSize < 6 && queue.length < 8) {
      const s = samples[fed++];
      dec.decode(new EncodedVideoChunk({ type: s.is_sync ? 'key' : 'delta', timestamp: Math.round((s.cts / s.timescale - t0) * 1e6),
        duration: Math.round(s.duration * 1e6 / s.timescale), data: s.data }));
    }
    if (fed >= samples.length && !done) { done = true; dec.flush().catch(e => decErr = e); }
  };
  return {
    start: c.start,
    async frameAt(t) {
      const us = t * 1e6;
      for (;;) {
        if (decErr) throw new Error('Could not decode the avatar video');
        while (queue.length && queue[0].timestamp <= us) { last?.close(); last = queue.shift(); }
        if (queue.length || (done && dec.decodeQueueSize === 0 && fed >= samples.length)) break; // next frame is in the future, or clip ended
        feed(); await new Promise(r => setTimeout(r, 1));
      }
      if (!last) { last = queue.shift(); }
      if (!last) throw new Error('Avatar video has no frames');
      return last;
    },
    close() { last?.close(); last = null; queue.splice(0).forEach(f => f.close()); if (dec.state !== 'closed') dec.close(); },
  };
}

function demux(buf) {
  return new Promise((ok, err) => {
    const file = createFile(); let track;
    file.onError = e => err(new Error(`Could not read the avatar video: ${e}`));
    file.onReady = info => {
      track = info.videoTracks[0];
      if (!track) return err(new Error('Avatar video has no video track'));
      file.setExtractionOptions(track.id, null, { nbSamples: Infinity }); file.start();
    };
    file.onSamples = (_id, _u, samples) => {
      const trak = file.getTrackById(track.id);
      let description;
      for (const e of trak.mdia.minf.stbl.stsd.entries) {
        const box = e.avcC || e.hvcC || e.vpcC || e.av1C;
        if (box) { const ds = new DataStream(undefined, 0, DataStream.BIG_ENDIAN); box.write(ds); description = new Uint8Array(ds.buffer, 8); break; }
      }
      ok({ config: { codec: track.codec, codedWidth: track.video.width, codedHeight: track.video.height, description }, samples });
    };
    buf.fileStart = 0; file.appendBuffer(buf); file.flush();
  });
}

function draw(ctx, src, t, total, title, subs) {
  const isVideo = typeof VideoFrame !== 'undefined' && src instanceof VideoFrame;
  const sw = isVideo ? src.displayWidth : src.naturalWidth, sh = isVideo ? src.displayHeight : src.naturalHeight;
  // blurred background
  ctx.save(); ctx.filter = 'blur(40px) brightness(0.7)';
  const bs = Math.max(W / sw, H / sh) * 1.1;
  ctx.drawImage(src, (W - sw * bs) / 2, (H - sh * bs) / 2, sw * bs, sh * bs); ctx.restore();
  // main face, centered (slow zoom in photo mode)
  const zoom = isVideo ? 1 : 1 + 0.06 * (t / total);
  const fw = W * zoom, fh = sh * (W / sw) * zoom;
  ctx.drawImage(src, (W - fw) / 2, (H - fh) / 2, fw, fh);
  if (title) {
    ctx.font = '800 76px "Noto Sans Tamil", sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    const tw = Math.min(ctx.measureText(title).width + 60, W - 40);
    ctx.fillStyle = 'rgba(0,0,0,.65)'; roundRect(ctx, (W - tw) / 2, 170, tw, 120, 24); ctx.fill();
    ctx.fillStyle = '#ffd400'; ctx.fillText(title, W / 2, 232, W - 80);
  }
  const cap = subs && subs.find(s => t >= s.start && t <= s.end + 0.15);
  if (cap) {
    ctx.font = '800 66px "Noto Sans Tamil", sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
    wrap(ctx, cap.text, W - 140).forEach((line, i, arr) => {
      const y = H - 430 + (i - (arr.length - 1) / 2) * 86;
      ctx.lineWidth = 14; ctx.strokeStyle = '#000'; ctx.strokeText(line, W / 2, y);
      ctx.fillStyle = '#fff'; ctx.fillText(line, W / 2, y);
    });
  }
}

async function pick(list, test) {
  for (const c of list) { try { if ((await test(c)).supported) return c; } catch { /* not supported */ } }
  return null;
}
function withTimeout(p, ms, msg) {
  return Promise.race([p, new Promise((_, err) => setTimeout(() => err(new Error(`${msg}. Click Generate again.`)), ms))]);
}
function roundRect(c, x, y, w, h, r) { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r);
  c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
function wrap(c, text, max) {
  const lines = []; let cur = '';
  for (const w of text.split(/\s+/)) { const t = cur ? cur + ' ' + w : w;
    if (c.measureText(t).width > max && cur) { lines.push(cur); cur = w; } else cur = t; }
  if (cur) lines.push(cur); return lines.slice(0, 3);
}
