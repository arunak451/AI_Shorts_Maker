// Upload a Short to the signed-in user's YouTube channel (YouTube Data API v3, OAuth in the browser).
// Needs a Google OAuth "Web application" client ID (GOOGLE_CLIENT_ID on Vercel). No secret is used.
const SCOPE = 'https://www.googleapis.com/auth/youtube.upload';
let clientId = '', token = null, tokenExp = 0, gisLoading = null;

export async function initYouTube() {
  try { clientId = (await (await fetch('/api/config')).json()).googleClientId || ''; } catch { clientId = ''; }
  if (clientId) loadGis().catch(() => {}); // preload so the sign-in popup opens straight from the click
  return !!clientId;
}

function loadGis() {
  if (window.google?.accounts?.oauth2) return Promise.resolve();
  return gisLoading ||= new Promise((res, rej) => {
    const s = Object.assign(document.createElement('script'), { src: 'https://accounts.google.com/gsi/client', async: true, onload: res,
      onerror: () => { gisLoading = null; rej(new Error('Could not load Google sign-in')); } });
    document.head.append(s);
  });
}

async function getToken() {
  if (token && Date.now() < tokenExp - 60000) return token;
  await loadGis();
  return new Promise((res, rej) => {
    const c = google.accounts.oauth2.initTokenClient({ client_id: clientId, scope: SCOPE,
      callback: r => { if (r.error) return rej(new Error(`Google sign-in failed: ${r.error_description || r.error}`));
        token = r.access_token; tokenExp = Date.now() + (r.expires_in || 3600) * 1000; res(token); },
      error_callback: e => rej(new Error(e.type === 'popup_closed' ? 'Google sign-in was closed' : `Google sign-in failed: ${e.message || e.type}`)) });
    c.requestAccessToken();
  });
}

async function apiError(r) {
  let msg = `${r.status}`;
  try { const j = await r.json(); msg = j.error?.message || msg; } catch {}
  if (r.status === 401) token = null;
  return new Error(`YouTube: ${msg}`);
}

export async function uploadShort({ video, thumb, title, description, tags = [], privacy = 'public', onStatus = () => {}, onProgress = () => {} }) {
  if (!clientId) throw new Error('YouTube upload is not set up: add GOOGLE_CLIENT_ID in Vercel environment variables');
  onStatus('🔐 Sign in with Google...');
  const t = await getToken();
  onStatus('📤 Uploading to YouTube...');
  const meta = {
    snippet: { title: title.slice(0, 100), description: description.slice(0, 5000), tags, categoryId: '27', defaultLanguage: 'ta', defaultAudioLanguage: 'ta' },
    status: { privacyStatus: privacy, selfDeclaredMadeForKids: false, containsSyntheticMedia: true },
  };
  const init = await fetch('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', {
    method: 'POST', body: JSON.stringify(meta),
    headers: { Authorization: `Bearer ${t}`, 'Content-Type': 'application/json; charset=UTF-8',
      'X-Upload-Content-Type': video.type || 'video/mp4', 'X-Upload-Content-Length': String(video.size) } });
  if (!init.ok) throw await apiError(init);
  const url = init.headers.get('Location');
  if (!url) throw new Error('YouTube did not return an upload URL');

  const res = await new Promise((resolve, reject) => {
    const x = new XMLHttpRequest();
    x.open('PUT', url); x.setRequestHeader('Authorization', `Bearer ${t}`); x.setRequestHeader('Content-Type', video.type || 'video/mp4');
    x.upload.onprogress = e => e.lengthComputable && onProgress(e.loaded / e.total);
    x.onload = () => resolve(x); x.onerror = () => reject(new Error('Upload failed: network error'));
    x.send(video);
  });
  let v; try { v = JSON.parse(res.responseText); } catch { v = {}; }
  if (res.status >= 300 || !v.id) throw new Error(`YouTube: ${v.error?.message || res.status}`);

  let thumbError = null;
  if (thumb) {
    onStatus('🖼️ Setting thumbnail...');
    const r = await fetch(`https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId=${v.id}&uploadType=media`, {
      method: 'POST', body: thumb, headers: { Authorization: `Bearer ${t}`, 'Content-Type': thumb.type || 'image/jpeg' } });
    if (!r.ok) thumbError = (await apiError(r)).message;
  }
  return { id: v.id, url: `https://youtube.com/shorts/${v.id}`, privacy: v.status?.privacyStatus, thumbError };
}
