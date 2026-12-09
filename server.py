"""GET /jobs?city=Pune&q=analyst[&fresher_only=false] -> JSON, newest first. Run: python3 server.py"""
import json, os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
from jobfeed.feed import load, search

JOBS = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "jobs.json"))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u = urlparse(self.path)
        if u.path != "/jobs":
            return self._send(404, {"error": "not found"})
        a = parse_qs(u.query)
        g = lambda k: (a.get(k) or [None])[0]
        fresher = (g("fresher_only") or "true").lower() not in ("false", "0", "no")
        res = search(JOBS, city=g("city"), role_contains=g("q"), fresher_only=fresher)
        self._send(200, {"count": len(res), "jobs": res})

    def _send(self, code, body):
        b = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

if __name__ == "__main__":
    HTTPServer(("", int(os.environ.get("PORT", 8000))), Handler).serve_forever()
