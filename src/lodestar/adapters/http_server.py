"""HTTP server adapter for Lodestar.

Exposes Lodestar as a simple REST API. Useful when you want to integrate
Lodestar into a web app, Slack bot, or any non-Python environment.

Endpoints:
    POST /v1/memo      — generate a pricing memo (returns markdown)
    GET  /v1/health    — health check
    GET  /v1/schema    — return the input schema

Run with:
    lodestar serve --http --port 8080

Or programmatically:
    from lodestar.adapters.http_server import run_http_server
    run_http_server(host="0.0.0.0", port=8080)
"""
from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from lodestar.adapters.generic import TOOL_SCHEMA, lodestar_tool


class LodestarHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/v1/health":
            self._respond(200, {"status": "ok"})
        elif self.path == "/v1/schema":
            self._respond(200, TOOL_SCHEMA)
        else:
            self._respond(404, {"error": "not_found"})

    def do_POST(self) -> None:  # noqa: N802
        if self.path != "/v1/memo":
            self._respond(404, {"error": "not_found"})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length).decode("utf-8")
            data = json.loads(body) if body else {}
            memo = lodestar_tool(**data)
            self._respond(200, {"memo": memo})
        except Exception as exc:  # noqa: BLE001
            self._respond(500, {"error": str(exc)})

    def _respond(self, status: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt: str, *args) -> None:  # noqa: A003
        # Quiet by default. Override for verbose logging.
        return


def run_http_server(host: str = "127.0.0.1", port: int = 8080) -> None:
    server = ThreadingHTTPServer((host, port), LodestarHandler)
    print(f"Lodestar HTTP server listening on http://{host}:{port}")
    print("POST /v1/memo with JSON inputs. GET /v1/schema for the schema.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()


if __name__ == "__main__":
    run_http_server()
