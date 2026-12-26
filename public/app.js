import { composeShort } from './composer.js';
import { makeAvatar, AVATAR_READY } from './avatar.js';
import { estimateSubs } from './captions.js';
import { makeThumb } from './thumb.js';
import { initYouTube, uploadShort } from './youtube.js';
const $ = id => document.getElementById(id);
let photoFile = null, scripts = [], lastVoice = null, lastShort = null, ytOn = false;

const status = (msg, cls = '') => { $('status').textContent = msg; $('status').className = cls; };
const progress = p => $('bar').style.width = `${Math.round(p * 100)}%`;

// photo – the channel's fixed face is public/face.jpg (add it to the repo).
// Until that file exists, the last uploaded photo is remembered in this browser.
const DEFAULT_PHOTO = 'face.jpg', PHOTO_KEY = 'facePhoto';
let hasDefault = false;
const showPhoto = (file, kind) => { photoFile = file; $('prev').src = URL.createObjectURL(file); $('prev').hidden = false;
  $('dropTxt').innerHTML = { channel: '✅ Channel photo<br><small>Click to use a different one for this video</small>',
    saved: '✅ Your saved photo<br><small>Click to change</small>',
    custom: hasDefault ? '✅ Custom photo (this video only)<br><small>Click to change</small>'
      : '✅ Photo ready (saved for next time)<br><small>Click to change</small>' }[kind];
  $('forget').textContent = hasDefault ? 'Back to channel photo' : 'Forget saved photo';
  $('forget').hidden = kind === 'channel'; refreshThumb(); };
async function savePhoto(file, max = 1024) {
  const img = await createImageBitmap(file), s = Math.min(1, max / Math.max(img.width, img.height));
  const c = Object.assign(document.createElement('canvas'), { width: Math.round(img.width * s), height: Math.round(img.height * s) });
  c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
  try { localStorage.setItem(PHOTO_KEY, c.toDataURL('image/jpeg', 0.9)); } catch { /* storage full: just don't remember */ }
}
const asFile = b => new File([b], 'face.jpg', { type: 'image/jpeg' });
async function loadPhoto() {
  const r = await fetch(DEFAULT_PHOTO).catch(() => null);
  if (r && r.ok && (r.headers.get('content-type') || '').startsWith('image/')) { hasDefault = true; return showPhoto(asFile(await r.blob()), 'channel'); }
  const saved = localStorage.getItem(PHOTO_KEY);
  if (saved) return showPhoto(asFile(await (await fetch(saved)).blob()), 'saved');
  photoFile = null; $('prev').hidden = true; $('forget').hidden = true; $('dropTxt').innerHTML = '📷 Click to upload a photo';
}
$('drop').onclick = () => $('photo').click();
$('photo').onchange = async e => { const f = e.target.files[0]; if (!f) return; showPhoto(f, 'custom'); if (!hasDefault) await savePhoto(f); };
$('forget').onclick = e => { e.preventDefault(); $('photo').value = ''; if (!hasDefault) localStorage.removeItem(PHOTO_KEY); loadPhoto(); };
loadPhoto();

// scripts: 100 days of AI & ML. Days you made a Short for get a ✅ (saved in this browser).
const DONE_KEY = 'doneDays';
const doneDays = () => new Set(JSON.parse(localStorage.getItem(DONE_KEY) || '[]'));
let picked = null;
function fillPicker() {
  const done = doneDays(), sel = $('pick'), keep = sel.value;
  sel.length = 1;
  scripts.forEach((s, i) => sel.add(new Option(`${done.has(s.id) ? '✅ ' : ''}${s.name}`, i)));
  sel.value = keep;
  $('dayInfo').textContent = `${done.size}/${scripts.length} days done`;
}
fetch('scripts.json').then(r => r.json()).then(list => {
  scripts = list; fillPicker();
  // preselect the first day not done yet (script box only if it is empty)
  const done = doneDays(), next = list.findIndex(s => !done.has(s.id));
  if (next >= 0 && !$('script').value.trim()) { $('pick').value = next; $('pick').onchange({ target: $('pick') }); }
});
$('pick').onchange = e => { const s = scripts[e.target.value]; picked = s || null;
  if (s) { $('script').value = s.tamil; $('title').value = s.title; lastVoice = null; }
  $('ytTitle').value = s ? s.yt : ''; $('ytDesc').value = s ? s.desc : '';
  lastShort = null; syncUpload(); refreshThumb(); };
$('script').oninput = () => lastVoice = null;
const showRate = () => { const v = $('rate').value; $('rateV').textContent = `${v >= 0 ? '+' : ''}${v}%`; };
$('rate').oninput = () => { showRate(); lastVoice = null; };
// voice choice + cloned Fish voice ID are remembered in this browser
const voiceId = () => $('voice').value === 'fish:custom' ? `fish:${$('fishId').value.trim().toLowerCase()}` : $('voice').value;
$('voice').value = localStorage.getItem('voice') || $('voice').value;
$('fishId').value = localStorage.getItem('fishId') || '';
const syncFish = () => { $('fishBox').hidden = $('voice').value !== 'fish:custom'; };
syncFish();
$('voice').onchange = () => { lastVoice = null; showRate(); localStorage.setItem('voice', $('voice').value); syncFish(); };
$('fishId').oninput = () => { lastVoice = null; localStorage.setItem('fishId', $('fishId').value.trim()); };

// mode
$('hf').value = localStorage.getItem('hf') || '';
$('hf').onchange = e => localStorage.setItem('hf', e.target.value.trim());
document.querySelectorAll('input[name=mode]').forEach(r => r.onchange = () => $('hfBox').hidden = !$('mAvatar').checked);
if (!AVATAR_READY) { $('mAvatar').disabled = true; $('mAvatar').parentElement.title = 'Avatar service is not ready yet'; }

async function getVoice() {
  if (lastVoice) return lastVoice;
  const text = $('script').value.trim();
  if (!text) throw new Error('Script is empty. Paste a Tamil script.');
  const r = await fetch('/api/voice', { method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text, voice: voiceId(), rate: +$('rate').value }) });
  const d = await r.json().catch(() => ({ error: `Server error ${r.status}` }));
  if (!r.ok || d.error) throw new Error(d.error || `Server error ${r.status}`);
  if (d.rateApplied === false) $('rateV').textContent = 'normal (free Fish voice has no speed control)';
  const blob = await (await fetch(`data:audio/mpeg;base64,${d.audio}`)).blob();
  const subs = d.subs || await estimateSubs(blob, text);
  lastVoice = { blob, url: URL.createObjectURL(blob), subs };
  return lastVoice;
}

const busy = b => { $('bVoice').disabled = $('bGo').disabled = b; };

$('bVoice').onclick = async () => {
  busy(true); status('🎙️ Creating voice...'); progress(0.3);
  try { const v = await getVoice(); $('aud').src = v.url; $('aud').hidden = false; $('aud').play();
    status('✅ Voice ready. Listen, then click Generate if you like it.', 'ok'); progress(1);
  } catch (e) { status(`❌ ${e.message}`, 'bad'); progress(0); }
  busy(false);
};

$('bGo').onclick = async () => {
  if (!photoFile) return status('❌ Please upload your face photo', 'bad');
  busy(true); $('dl').hidden = true; progress(0.05);
  try {
    status('🎙️ Creating voice...');
    const v = await getVoice(); $('aud').src = v.url; $('aud').hidden = false; progress(0.15);
    let source;
    if ($('mAvatar').checked) {
      source = await makeAvatar(photoFile, v.blob, $('hf').value.trim(), msg => status(msg));
    } else {
      source = new Image(); source.src = URL.createObjectURL(photoFile); await source.decode();
    }
    status('🎬 Rendering Short...');
    const { blob, ext } = await composeShort({ source, audioUrl: v.url, title: $('title').value.trim(),
      subs: v.subs, captions: $('cap').checked, onProgress: p => progress(0.2 + p * 0.8),
      onStatus: msg => status(msg) });
    const url = URL.createObjectURL(blob);
    $('phone').innerHTML = ''; const pv = document.createElement('video'); pv.src = url; pv.controls = true; $('phone').append(pv);
    Object.assign($('dl'), { href: url, download: `short_${Date.now()}.${ext}`, hidden: false });
    if (picked) {
      $('dl').download = `day${picked.id.padStart(3, '0')}_short.${ext}`;
      const done = doneDays(); done.add(picked.id); localStorage.setItem(DONE_KEY, JSON.stringify([...done])); fillPicker();
    }
    if (!$('ytTitle').value.trim()) $('ytTitle').value = `${$('title').value.trim()} #shorts`;
    lastShort = { blob, ext }; syncUpload();
    status(`✅ Short ready! (${ext.toUpperCase()}) Download it and upload to YouTube 🚀`, 'ok'); progress(1);
  } catch (e) { console.error(e); status(`❌ ${e.message}`, 'bad'); progress(0); }
  busy(false);
};

// copy buttons: <button data-copy="inputId">
document.querySelectorAll('[data-copy]').forEach(b => b.onclick = () => {
  navigator.clipboard.writeText($(b.dataset.copy).value); b.textContent = '✅ Copied'; setTimeout(() => b.textContent = 'Copy', 1500); });

// thumbnail: channel photo by default, or a separate thumbnail photo remembered in this browser
const THUMB_KEY = 'thumbPhoto';
let thumbBlob = null, thumbJob = 0;
const thumbPhoto = async () => { const d = localStorage.getItem(THUMB_KEY); return d ? (await fetch(d)).blob() : photoFile; };
async function refreshThumb() {
  const job = ++thumbJob, day = picked ? picked.id : '', title = picked ? picked.title : $('title').value.trim();
  const photo = await thumbPhoto();
  if (!title || !photo) { $('thumbImg').hidden = true; $('thumbDl').hidden = true; thumbBlob = null; return; }
  const b = await makeThumb({ photo, day: day || '?', title });
  if (job !== thumbJob) return;
  thumbBlob = b; const url = URL.createObjectURL(b);
  $('thumbImg').src = url; $('thumbImg').hidden = false;
  Object.assign($('thumbDl'), { href: url, download: `day${String(day).padStart(3, '0')}_thumbnail.jpg`, hidden: false });
  $('thumbReset').hidden = !localStorage.getItem(THUMB_KEY);
}
$('title').onchange = () => { if (!picked) refreshThumb(); };
$('thumbPick').onclick = e => { e.preventDefault(); $('thumbFile').click(); };
$('thumbFile').onchange = async e => {
  const f = e.target.files[0]; if (!f) return;
  const img = await createImageBitmap(f), k = Math.min(1, 1600 / Math.max(img.width, img.height));
  const c = Object.assign(document.createElement('canvas'), { width: Math.round(img.width * k), height: Math.round(img.height * k) });
  c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
  try { localStorage.setItem(THUMB_KEY, c.toDataURL('image/jpeg', 0.88)); } catch { status('❌ Photo too big to remember, try a smaller one', 'bad'); }
  e.target.value = ''; refreshThumb(); };
$('thumbReset').onclick = e => { e.preventDefault(); localStorage.removeItem(THUMB_KEY); refreshThumb(); };

// YouTube upload (needs GOOGLE_CLIENT_ID on Vercel)
function syncUpload() {
  $('bUpload').disabled = !(ytOn && lastShort);
  $('ytHint').textContent = !ytOn ? 'Direct upload is off: add GOOGLE_CLIENT_ID in Vercel (see README). You can still download and upload by hand.'
    : lastShort ? 'Uploads from new apps stay Private until Google reviews the app: open YouTube Studio and switch the video to Public.'
    : 'Generate a Short first, then upload it here.';
}
initYouTube().then(on => { ytOn = on; syncUpload(); });
$('ytPrivacy').value = localStorage.getItem('ytPrivacy') || 'public';
$('ytPrivacy').onchange = e => localStorage.setItem('ytPrivacy', e.target.value);
$('bUpload').onclick = async () => {
  if (!lastShort) return;
  const title = $('ytTitle').value.trim();
  if (!title) return status('❌ YouTube title is empty', 'bad');
  $('bUpload').disabled = true; busy(true); progress(0);
  try {
    const r = await uploadShort({ video: lastShort.blob, thumb: thumbBlob, title, description: $('ytDesc').value,
      tags: ['AI', 'Machine Learning', 'Tamil', 'AI in Tamil', '100 Days of AI', ...(picked ? [picked.title] : [])],
      privacy: $('ytPrivacy').value, onStatus: m => status(m), onProgress: p => progress(p) });
    progress(1);
    const note = r.privacy && r.privacy !== $('ytPrivacy').value ? ` It is ${r.privacy} for now: switch it to ${$('ytPrivacy').value} in YouTube Studio.` : '';
    status(`✅ Uploaded! ${r.url}.${note}${r.thumbError ? ` Thumbnail not set (${r.thumbError}); verify your channel or add it in Studio.` : ''}`, 'ok');
    $('ytLink').href = r.url; $('ytLink').hidden = false;
  } catch (e) { console.error(e); status(`❌ ${e.message}`, 'bad'); progress(0); }
  busy(false); syncUpload();
};
