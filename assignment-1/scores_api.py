# A small local API with sample scores, because I had no real one to call.
# Run this first, then run q2_scores.py in another terminal.

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

SCORES = [
    {"name": "Aarav", "maths": 78, "science": 85, "english": 69},
    {"name": "Diya", "maths": 92, "science": 88, "english": 95},
    {"name": "Kabir", "maths": 55, "science": 61, "english": 70},
    {"name": "Meera", "maths": 84, "science": 79, "english": 88},
    {"name": "Rohan", "maths": 67, "science": 72, "english": 58},
    {"name": "Sara", "maths": 90, "science": 94, "english": 86},
]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/scores":
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(SCORES).encode())


if __name__ == "__main__":
    print("Running on http://localhost:8000/scores")
    HTTPServer(("localhost", 8000), Handler).serve_forever()
