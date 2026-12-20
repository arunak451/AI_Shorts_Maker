"""GET /api/config  ->  {googleClientId}

GOOGLE_CLIENT_ID is a public OAuth client ID (not a secret); it lets the browser
ask the user to sign in with Google and upload to their own YouTube channel."""
import json, os
from http.server import BaseHTTPRequestHandler


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({"googleClientId": os.environ.get("GOOGLE_CLIENT_ID", "").strip()}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
