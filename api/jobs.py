"""Vercel entry for GET /jobs?city=Pune&q=analyst (see vercel.json rewrite)."""
import json, os, sys
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from jobfeed.feed import load, search

JOBS = load(os.path.join(ROOT, "data", "jobs.json"))

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        a = parse_qs(urlparse(self.path).query)
        g = lambda k: (a.get(k) or [None])[0]
        fresher = (g("fresher_only") or "true").lower() not in ("false", "0", "no")
        res = search(JOBS, city=g("city"), role_contains=g("q"), fresher_only=fresher)
        b = json.dumps({"count": len(res), "jobs": res}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(b)
