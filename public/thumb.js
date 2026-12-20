// 9:16 Shorts thumbnail: photo on top, big "DAY N" and the topic title below. Returns a JPEG Blob (< 2 MB for YouTube).
const W = 1080, H = 1920, FONT = "'Noto Sans Tamil', system-ui, sans-serif";

export async function makeThumb({ photo, day, title }) {
  await Promise.all([document.fonts.load(`800 100px ${FONT}`), document.fonts.load(`700 40px ${FONT}`)]).catch(() => {});
  const c = Object.assign(document.createElement('canvas'), { width: W, height: H }), x = c.getContext('2d');
  x.fillStyle = '#0d0f1a'; x.fillRect(0, 0, W, H);

  // photo, cover-fit into the top part, faded into the background
  const PH = 1260;
  if (photo) {
    const img = await createImageBitmap(photo);
    const s = Math.max(W / img.width, PH / img.height), w = img.width * s, h = img.height * s;
    x.drawImage(img, (W - w) / 2, Math.min(0, (PH - h) * 0.3), w, h);
  }
  const g = x.createLinearGradient(0, PH - 420, 0, PH);
  g.addColorStop(0, 'rgba(13,15,26,0)'); g.addColorStop(1, '#0d0f1a');
  x.fillStyle = g; x.fillRect(0, PH - 420, W, 420);

  // series badge
  x.font = `800 44px ${FONT}`; const badge = '100 DAYS OF AI & ML';
  const bw = x.measureText(badge).width + 64;
  x.fillStyle = '#7c5cff'; round(x, (W - bw) / 2, 70, bw, 84, 42); x.fill();
  x.fillStyle = '#fff'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(badge, W / 2, 114);

  // DAY N
  x.font = `800 230px ${FONT}`; x.lineJoin = 'round';
  x.lineWidth = 22; x.strokeStyle = '#000'; x.strokeText(`DAY ${day}`, W / 2, 1300, W - 60);
  x.fillStyle = '#ffd400'; x.fillText(`DAY ${day}`, W / 2, 1300, W - 60);

  // title, wrapped to at most 3 lines, shrinking if needed
  let size = 120, lines;
  for (; size >= 72; size -= 8) { x.font = `800 ${size}px ${FONT}`; lines = wrap(x, title.toUpperCase(), W - 120); if (lines.length <= 3) break; }
  x.fillStyle = '#fff'; x.lineWidth = 12; x.strokeStyle = '#000';
  lines.slice(0, 3).forEach((l, i) => { const y = 1500 + i * size * 1.12; x.strokeText(l, W / 2, y); x.fillText(l, W / 2, y); });

  x.font = `700 48px ${FONT}`; x.fillStyle = '#c8bfff'; x.fillText('AI & ML in Tamil', W / 2, H - 110);
  return new Promise(r => c.toBlob(r, 'image/jpeg', 0.9));
}

function wrap(x, text, max) {
  const out = []; let cur = '';
  for (const w of text.split(/\s+/)) { const t = cur ? `${cur} ${w}` : w; if (x.measureText(t).width > max && cur) { out.push(cur); cur = w; } else cur = t; }
  if (cur) out.push(cur); return out;
}
function round(x, l, t, w, h, r) { x.beginPath(); x.roundRect ? x.roundRect(l, t, w, h, r) : x.rect(l, t, w, h); }
