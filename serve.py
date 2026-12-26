"""Run the game: python serve.py, then open http://127.0.0.1:8000/

Same as python -m http.server, but the browser always checks for your latest edits.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8000), partial(Handler, directory=Path(__file__).parent))
    print("Open http://127.0.0.1:8000/  (Ctrl+C stops the server)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
