"""POST /api/voice  {text, voice, rate}  ->  {audio: base64 mp3, subs: [{start, end, text}] | null, rateApplied}

voice: an edge-tts voice name, or "fish:<reference_id>" for a Fish Audio voice (needs FISH_API_KEY).
Fish Audio returns no word timings, so subs is null and the browser estimates caption timing."""
import asyncio, base64, json, os, re, urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler
import edge_tts

VOICES = {"ta-IN-ValluvarNeural", "ta-IN-PallaviNeural"}
FISH_MODEL = os.environ.get("FISH_MODEL", "").strip() or "s2.1-pro-free"
FISH_SPEED = not FISH_MODEL.endswith("-free")  # free models reject prosody.speed with a 400


def fish_tts(text, reference_id, rate_pct):
    key = os.environ.get("FISH_API_KEY", "").strip()
    if not key:
        raise ValueError("Fish Audio is not set up: add FISH_API_KEY in Vercel environment variables")
    payload = {"text": text, "reference_id": reference_id, "format": "mp3", "normalize": True}
    if FISH_SPEED:
        payload["prosody"] = {"speed": round(1 + rate_pct / 100, 2)}
    body = json.dumps(payload).encode()
    req = urllib.request.Request("https://api.fish.audio/v1/tts", data=body, method="POST", headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json", "model": FISH_MODEL})
    try:
        with urllib.request.urlopen(req, timeout=55) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:300]
        if e.code == 402:
            raise ValueError("Fish Audio: not enough API credit for this model. Use FISH_MODEL=s2.1-pro-free or add credit.")
        if e.code == 429:
            raise ValueError("Fish Audio: rate limit reached, wait a minute and try again.")
        raise ValueError(f"Fish Audio error {e.code}: {detail}")


async def synth(text, voice, rate):
    com = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    audio, words = bytearray(), []
    async for ch in com.stream():
        if ch["type"] == "audio":
            audio += ch["data"]
        elif ch["type"] in ("WordBoundary", "SentenceBoundary"):
            s = ch["offset"] / 1e7
            words.append({"start": s, "end": s + ch["duration"] / 1e7, "text": ch["text"]})
    return bytes(audio), group(words)


def group(words, max_words=4):
    """Group words into 3-4 word caption lines (Shorts style)."""
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= max_words or w["text"].rstrip().endswith(("?", "!", ".", "!")):
            out.append({"start": cur[0]["start"], "end": cur[-1]["end"], "text": " ".join(x["text"] for x in cur)})
            cur = []
    if cur:
        out.append({"start": cur[0]["start"], "end": cur[-1]["end"], "text": " ".join(x["text"] for x in cur)})
    return out


class handler(BaseHTTPRequestHandler):
    def _send(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        try:
            n = int(self.headers.get("Content-Length", 0))
            req = json.loads(self.rfile.read(n) or b"{}")
            text = (req.get("text") or "").strip()[:3000]
            voice = req.get("voice") or ""
            rate_pct = max(-50, min(50, int(req.get("rate", 8))))
            if not text:
                return self._send(400, {"error": "Script is empty"})
            rate_applied = True
            if voice.startswith("fish:"):
                ref = voice[5:]
                if not re.fullmatch(r"[0-9a-f]{32}", ref):
                    return self._send(400, {"error": "Fish Audio voice ID must be 32 letters/numbers (0-9, a-f)"})
                audio, subs = fish_tts(text, ref, rate_pct), None
                rate_applied = FISH_SPEED
            else:
                voice = voice if voice in VOICES else "ta-IN-ValluvarNeural"
                audio, subs = asyncio.run(synth(text, voice, f"{rate_pct:+d}%"))
            if not audio:
                return self._send(502, {"error": "Could not create the voice, please try again"})
            self._send(200, {"audio": base64.b64encode(audio).decode(), "subs": subs, "rateApplied": rate_applied})
        except ValueError as e:
            self._send(400, {"error": str(e)})
        except Exception as e:
            self._send(500, {"error": f"Voice error: {e}"})
