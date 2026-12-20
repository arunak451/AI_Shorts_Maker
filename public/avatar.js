// Talking avatar: calls Hugging Face free GPU (LeapTalk) through our /api/avatar (Vercel) function.
// Each call handles at most 20 seconds, so the audio is split into 20-second parts.
export const AVATAR_READY = true;
const CHUNK = 20; // seconds

export async function makeAvatar(photoFile, audioBlob, hfToken, onStatus = () => {}) {
  if (hfToken && !hfToken.startsWith('hf_')) throw new Error('HF token must start with "hf_"');
  const photo = await shrinkPhoto(photoFile);
  const parts = await splitAudio(audioBlob, CHUNK);
  const clips = [];
  for (let i = 0; i < parts.length; i++) {
    onStatus(`🗣️ Creating avatar part ${i + 1}/${parts.length}... (may wait in queue)`);
    const r = await fetch('/api/avatar', { method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ photo, audio: await b64(parts[i].blob), seconds: Math.min(CHUNK, Math.ceil(parts[i].dur + 0.5)), token: hfToken || undefined }) });
    const d = await r.json().catch(() => ({ error: `Server error ${r.status}` }));
    if (!r.ok || d.error) throw new Error(d.error || `Server error ${r.status}`);
    const blob = await (await fetch(`data:video/mp4;base64,${d.video}`)).blob();
    clips.push({ url: URL.createObjectURL(blob), start: parts[i].start });
  }
  return clips;
}

// Square crop around the likely face position (center; upper part for portrait photos), then resize.
// LeapTalk squeezes the whole image into 512x512, so a wide photo makes the face tiny.
async function shrinkPhoto(file, max = 768) {
  const img = await createImageBitmap(file);
  const landscape = img.width > img.height * 1.2;
  const side = Math.round(Math.min(img.width, img.height) * (landscape ? 0.8 : 1)); // tighter crop for wide photos
  const sx = (img.width - side) / 2;
  const sy = (img.height - side) * (landscape ? 0.3 : 0.2);
  const out = Math.min(max, side);
  const c = Object.assign(document.createElement('canvas'), { width: out, height: out });
  c.getContext('2d').drawImage(img, sx, sy, side, side, 0, 0, out, out);
  return (await new Promise(r => c.toBlob(b => r(b64(b)), 'image/jpeg', 0.9)));
}
function b64(blob) {
  return new Promise(r => { const fr = new FileReader(); fr.onload = () => r(fr.result.split(',')[1]); fr.readAsDataURL(blob); });
}

// mp3 → 16 kHz mono WAV parts
export async function splitAudio(blob, seconds) {
  const ac = new OfflineAudioContext(1, 16000, 16000);
  const buf = await ac.decodeAudioData(await blob.arrayBuffer());
  const sr = buf.sampleRate, data = mix(buf), step = seconds * sr, parts = [];
  for (let s = 0; s < data.length; s += step) {
    const slice = data.subarray(s, Math.min(data.length, s + step));
    if (slice.length < sr * 0.3 && parts.length) break; // skip a very short tail
    parts.push({ blob: wav(slice, sr), start: s / sr, dur: slice.length / sr });
  }
  return parts;
}
function mix(buf) {
  if (buf.numberOfChannels === 1) return buf.getChannelData(0);
  const out = new Float32Array(buf.length);
  for (let c = 0; c < buf.numberOfChannels; c++) buf.getChannelData(c).forEach((v, i) => out[i] += v / buf.numberOfChannels);
  return out;
}
function wav(samples, sr) {
  const b = new ArrayBuffer(44 + samples.length * 2), v = new DataView(b);
  const w = (o, s) => [...s].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0)));
  w(0, 'RIFF'); v.setUint32(4, 36 + samples.length * 2, true); w(8, 'WAVEfmt ');
  v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, sr, true);
  v.setUint32(28, sr * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); w(36, 'data');
  v.setUint32(40, samples.length * 2, true);
  samples.forEach((s, i) => v.setInt16(44 + i * 2, Math.max(-1, Math.min(1, s)) * 0x7fff, true));
  return new Blob([b], { type: 'audio/wav' });
}
