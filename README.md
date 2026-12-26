# 🎬 AI Shorts Maker

Turn your face photo and a Tamil script into a 60-second AI/ML YouTube Short. Runs free on Vercel.

| Step | Where it runs | Cost |
|---|---|---|
| Tamil voice | `/api/voice` → **Fish Audio** (natural voices, your cloned voice) or Microsoft edge-tts (backup) | Free (`s2.1-pro-free`) |
| Caption timing | edge-tts word timings; for Fish Audio, estimated in the browser from pauses in the voice | Free |
| Talking avatar (your face speaks) | `/api/avatar` → Hugging Face **LeapTalk** Space (ZeroGPU) | Free (HF daily GPU quota) |
| 9:16 video with title + captions | In the browser, frame by frame with WebCodecs (exact lip sync) | Free |

A 60-second Short uses about 30 seconds of Hugging Face GPU time.

## Deploy on Vercel
1. Vercel → **Add New → Project** → import this repo. Framework preset: **Other**. Leave build settings empty.
2. Under **Environment Variables**, add `HF_TOKEN` = your Hugging Face token (huggingface.co/settings/tokens, a *Read* token).
3. For Fish Audio voices, add `FISH_API_KEY` = your Fish Audio API key (fish.audio → Developers → API keys).
   Optional: `FISH_MODEL` (default `s2.1-pro-free`; paid models such as `s2-pro` need API credit; the Speed slider works only with paid Fish models and Microsoft voices).
4. Click **Deploy** and open `https://<project>.vercel.app`.

> ⚠️ With `HF_TOKEN` set, everyone who uses your site spends your Hugging Face GPU quota. Keep the link private.

## Usage
1. Add your channel photo as `public/face.jpg` (a square close-up works best); it then loads automatically for every video. Without it, the last photo you upload is remembered in your browser.
2. Pick a day from "100 Days of AI & ML" (days you finished get a ✅) or paste your own Tamil script.
3. Choose **🗣️ Talking avatar** (or the faster **🖼️ Photo mode**) and click **🚀 Generate Short**.
4. Download the video and upload it to YouTube Shorts.

Write the voice script in Tamil letters; romanised Tamil is pronounced badly by the voice.

### Use your own voice
1. On fish.audio, create a voice model from a 1–2 minute clear recording of your own voice speaking Tamil.
2. Copy its 32-character model ID.
3. In the app pick **Voice → My cloned voice** and paste the ID. It is remembered in your browser.

Only clone your own voice, or a voice you have permission to use.

## Project layout
- `public/` – UI (`index.html`, `app.js`, `composer.js`, `avatar.js`, `scripts.json`); `public/vendor/` – bundled mp4-muxer and mp4box.js (MIT / BSD licenses included)
- `api/voice.py` – Tamil text-to-speech (Fish Audio or edge-tts)
- `public/captions.js` – caption timing for voices without word timings
- `api/avatar.py` – talking avatar through the Hugging Face LeapTalk Space
- `scripts/100days/` – the 100 daily scripts (`b01.py` … `b10.py`); run `python3 scripts/100days/build.py` after editing to rebuild `public/scripts.json`

## Limits
- Needs a recent Chrome or Edge (WebCodecs). Safari/Firefox may not render.
- Hugging Face free GPU quota is limited per day. When it runs out, use Photo mode or try again later.
- The avatar Space is a public community Space; if it goes down, avatar mode stops working until it is back.
- Mention "AI avatar" in your YouTube description (YouTube asks creators to disclose synthetic content).

## YouTube: title, description, thumbnail, direct upload

Each day comes with a YouTube title, a description (with the channel link, hashtags and an AI-avatar note) and a 9:16 thumbnail you can download. The thumbnail uses the channel photo, or another photo you pick for thumbnails (remembered in the browser).

Direct upload needs a Google OAuth client ID (a YouTube API key cannot upload):

1. Open console.cloud.google.com and create a project.
2. APIs & Services → Library → **YouTube Data API v3** → Enable.
3. Google Auth Platform (OAuth consent screen) → External → fill in the app name and your email. Under **Audience**, add your own Google account as a **test user**.
4. **Clients** → Create client → **Web application** → Authorized JavaScript origins: your production URL, e.g. `https://your-app.vercel.app`.
5. Copy the client ID into Vercel as `GOOGLE_CLIENT_ID` and redeploy.

Notes:
- Google keeps videos uploaded by apps it has not reviewed as **Private**. After uploading, switch the video to Public in YouTube Studio (or apply for the YouTube API audit).
- Setting a custom thumbnail needs a verified channel (YouTube Studio → phone verification). If it fails, the video is still uploaded; add the thumbnail in Studio.
- The default API quota allows about 6 uploads a day.
