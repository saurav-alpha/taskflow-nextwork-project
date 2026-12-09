#!/usr/bin/env python3
# TaskFlow backend scaffold. Run: python3 backend/server.py
# Then open http://localhost:8000/tasks (stdlib only; GET /tasks returns JSON).

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TASKS = [
    {"id": 1, "title": "Project setup", "status": "done"},
    {"id": 2, "title": "API scaffold", "status": "in-progress"},
    {"id": 3, "title": "Write tests", "status": "todo"},
    {"id": 4, "title": "Review UI", "status": "todo"},
]

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/tasks":
            self.send_error(404)
            return
        body = json.dumps(TASKS).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    print("Serving on http://localhost:8000/tasks")
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()