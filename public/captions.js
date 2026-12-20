// Caption timing for voices that give no word timings (Fish Audio).
// Finds pauses in the audio, then spreads the words over the speaking time by length.
export async function estimateSubs(blob, text, maxWords = 4) {
  const SR = 16000;
  const buf = await new OfflineAudioContext(1, SR, SR).decodeAudioData(await blob.arrayBuffer());
  const x = buf.getChannelData(0), win = SR / 50; // 20 ms frames
  const rms = [];
  for (let i = 0; i + win <= x.length; i += win) { let s = 0; for (let j = i; j < i + win; j++) s += x[j] * x[j]; rms.push(Math.sqrt(s / win)); }
  const loud = [...rms].sort((a, b) => a - b)[Math.floor(rms.length * 0.95)] || 0;
  const speech = rms.map(v => v > loud * 0.08);
  // speech segments, ignoring pauses shorter than 200 ms
  const segs = []; let start = null, quiet = 0;
  speech.forEach((on, i) => {
    if (on) { if (start === null) start = i; quiet = 0; }
    else if (start !== null && ++quiet >= 10) { segs.push([start, i - quiet + 1]); start = null; quiet = 0; }
  });
  if (start !== null) segs.push([start, speech.length]);
  if (!segs.length) segs.push([0, speech.length]);
  const total = segs.reduce((a, [s, e]) => a + e - s, 0);
  const at = frac => { // fraction of speaking time -> seconds
    let left = frac * total;
    for (const [s, e] of segs) { if (left <= e - s) return (s + left) / 50; left -= e - s; }
    return segs.at(-1)[1] / 50;
  };
  const words = text.replace(/\s+/g, ' ').trim().split(' ');
  const weight = w => w.replace(/[^\p{L}\p{N}]/gu, '').length + 1;
  const sum = words.reduce((a, w) => a + weight(w), 0);
  let acc = 0;
  const timed = words.map(w => { const s = at(acc / sum); acc += weight(w); return { text: w, start: s, end: at(acc / sum) }; });
  const out = []; let cur = [];
  for (const w of timed) {
    cur.push(w);
    if (cur.length >= maxWords || /[.!?।]$/.test(w.text)) { out.push(group(cur)); cur = []; }
  }
  if (cur.length) out.push(group(cur));
  return out;
}
const group = ws => ({ start: ws[0].start, end: ws.at(-1).end, text: ws.map(w => w.text).join(' ') });
