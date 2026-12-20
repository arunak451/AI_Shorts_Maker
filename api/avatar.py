"""POST /api/avatar  {photo: base64 jpg, audio: base64 wav, seconds, token?}  ->  {video: base64 mp4, info}
One call = one part of up to 20 seconds. The browser loops over the parts."""
import base64, json, os, tempfile
from http.server import BaseHTTPRequestHandler
from gradio_client import Client, handle_file

SPACE = "https://hugging-apps-leaptalk-talking-head.hf.space"


def run(photo_b64, audio_b64, seconds, token):
    with tempfile.TemporaryDirectory() as d:
        img, wav = os.path.join(d, "face.jpg"), os.path.join(d, "part.wav")
        open(img, "wb").write(base64.b64decode(photo_b64))
        open(wav, "wb").write(base64.b64decode(audio_b64))
        headers = {"Authorization": f"Bearer {token}"} if token else {}
        c = Client(SPACE, headers=headers, verbose=False, download_files=d)
        seconds = max(1.0, min(20.0, float(seconds)))
        video, info = c.predict(handle_file(img), handle_file(wav), seconds, 1, 1.0, 42, True,
                                api_name="/generate")
        path = video["video"] if isinstance(video, dict) else video
        return base64.b64encode(open(path, "rb").read()).decode(), info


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
            req = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            if not req.get("photo") or not req.get("audio"):
                return self._send(400, {"error": "Photo / audio missing"})
            token = (req.get("token") or os.environ.get("HF_TOKEN") or "").strip()
            secs = max(1.0, min(20.0, float(req.get("seconds", 20))))
            video, info = run(req["photo"], req["audio"], secs, token)
            self._send(200, {"video": video, "info": info})
        except Exception as e:
            msg = str(e)
            if "quota" in msg.lower() or "runs limit" in msg.lower():
                return self._send(429, {"error": "Hugging Face free GPU quota is used up. Add an HF token (or try again later). You can use Photo mode for now."})
            self._send(500, {"error": f"Avatar generation failed: {msg[:300]}"})
