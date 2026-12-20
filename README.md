# 🎬 AI Shorts Maker

Turn your face photo and a Tamil script into a 60-second AI/ML YouTube Short. Runs free on Vercel.

| Step | Where it runs | Cost |
|---|---|---|
| Tamil voice + caption timing | `/api/voice` (Vercel, edge-tts) | Free |
| Talking avatar (your face speaks) | `/api/avatar` → Hugging Face **LeapTalk** Space (ZeroGPU) | Free (HF daily GPU quota) |
| 9:16 video with title + captions | In the browser, frame by frame with WebCodecs (exact lip sync) | Free |

A 60-second Short uses about 30 seconds of Hugging Face GPU time.

## Deploy on Vercel
1. Vercel → **Add New → Project** → import this repo. Framework preset: **Other**. Leave build settings empty.
2. Under **Environment Variables**, add `HF_TOKEN` = your Hugging Face token (huggingface.co/settings/tokens, a *Read* token).
3. Click **Deploy** and open `https://<project>.vercel.app`.

> ⚠️ With `HF_TOKEN` set, everyone who uses your site spends your Hugging Face GPU quota. Keep the link private.

## Usage
1. Upload a face photo (front facing, good light, plain background).
2. Pick a ready script or paste your own Tamil script.
3. Choose **🗣️ Talking avatar** (or the faster **🖼️ Photo mode**) and click **🚀 Generate Short**.
4. Download the video and upload it to YouTube Shorts.

Write the voice script in Tamil letters; romanised Tamil is pronounced badly by the voice.

## Project layout
- `public/` – UI (`index.html`, `app.js`, `composer.js`, `avatar.js`, `scripts.json`); `public/vendor/` – bundled mp4-muxer and mp4box.js (MIT / BSD licenses included)
- `api/voice.py` – Tamil text-to-speech with word timings
- `api/avatar.py` – talking avatar through the Hugging Face LeapTalk Space
- `scripts/` – 8 ready scripts (English meaning + Tamil voiceover text)

## Limits
- Needs a recent Chrome or Edge (WebCodecs). Safari/Firefox may not render.
- Hugging Face free GPU quota is limited per day. When it runs out, use Photo mode or try again later.
- The avatar Space is a public community Space; if it goes down, avatar mode stops working until it is back.
- Mention "AI avatar" in your YouTube description (YouTube asks creators to disclose synthetic content).
