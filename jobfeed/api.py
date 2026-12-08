"""A small standard-library HTTP API for searching the job feed."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from jobfeed.feed import load, search


JOBS_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


class JobsHandler(BaseHTTPRequestHandler):
    def _send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed_url = urlsplit(self.path)
        if parsed_url.path != "/jobs":
            self._send_json(404, {"error": "Not found"})
            return

        params = parse_qs(parsed_url.query)
        jobs = search(
            load(JOBS_PATH),
            city=params.get("city", [None])[0],
            role_contains=params.get("q", [None])[0],
        )
        self._send_json(200, jobs)


def serve(host="127.0.0.1", port=8000):
    """Run the HTTP server until interrupted."""
    server = ThreadingHTTPServer((host, port), JobsHandler)
    print("Serving jobs at http://{}:{}/jobs".format(host, port))
    server.serve_forever()


if __name__ == "__main__":
    serve()
