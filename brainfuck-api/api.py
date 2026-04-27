"""HTTP wrapper for Brainfuck-powered API responses."""

from __future__ import annotations

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from brainfuck import BrainfuckError, run


ROOT = Path(__file__).resolve().parent
PROGRAMS = {
    "/health": ROOT / "programs" / "health.bf",
    "/hello": ROOT / "programs" / "hello.bf",
    "/version": ROOT / "programs" / "version.bf",
}


class BrainfuckApiHandler(BaseHTTPRequestHandler):
    server_version = "BrainfuckAPI/1.0"

    def do_GET(self) -> None:  # noqa: N802 - stdlib hook
        path = urlparse(self.path).path
        program_path = PROGRAMS.get(path)

        if program_path is None:
            self._send(404, "Route not found. Try /health, /hello, or /version.\n")
            return

        try:
            body = run(program_path.read_text(encoding="utf-8")) + "\n"
        except (OSError, BrainfuckError) as exc:
            self._send(500, f"Brainfuck runtime error: {exc}\n")
            return

        self._send(200, body)

    def log_message(self, format: str, *args: object) -> None:
        print(f"[brainfuck-api] {self.address_string()} - {format % args}")

    def _send(self, status: int, body: str) -> None:
        payload = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def main() -> None:
    parser = argparse.ArgumentParser(description="Serve Brainfuck API routes.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()

    server = ThreadingHTTPServer((args.host, args.port), BrainfuckApiHandler)
    print(f"Brainfuck API listening on http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nBrainfuck API stopped")


if __name__ == "__main__":
    main()

