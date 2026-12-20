"""POST /api/voice  {text, voice, rate}  ->  {audio: base64 mp3, subs: [{start, end, text}]}"""
import asyncio, base64, json
from http.server import BaseHTTPRequestHandler
import edge_tts

VOICES = {"ta-IN-ValluvarNeural", "ta-IN-PallaviNeural"}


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
            voice = req.get("voice") if req.get("voice") in VOICES else "ta-IN-ValluvarNeural"
            rate = int(req.get("rate", 8))
            rate = f"{max(-50, min(50, rate)):+d}%"
            if not text:
                return self._send(400, {"error": "Script is empty"})
            audio, subs = asyncio.run(synth(text, voice, rate))
            if not audio:
                return self._send(502, {"error": "Could not create the voice, please try again"})
            self._send(200, {"audio": base64.b64encode(audio).decode(), "subs": subs})
        except Exception as e:
            self._send(500, {"error": f"Voice error: {e}"})
