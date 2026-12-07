"""GET /jobs?city=Pune&q=analyst -> JSON list, newest first. Stdlib only: python app.py"""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs
from jobfeed.feed import load, search

JOBS = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "jobs.json"))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path.rstrip("/") != "/jobs":
            return self.send_json(404, {"error": "not found, try /jobs?city=Pune&q=analyst"})
        qs = parse_qs(url.query)
        arg = lambda k: qs.get(k, [None])[0]
        fresher_only = (arg("fresher_only") or "true").lower() not in ("0", "false", "no")
        self.send_json(200, search(JOBS, city=arg("city"), role_contains=arg("q"), fresher_only=fresher_only))

    def send_json(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"listening on :{port}")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
