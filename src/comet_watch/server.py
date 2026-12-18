"""Local HTTP server: page + JSON API, 127.0.0.1 only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import demo, plan
from .web import PAGE

PORT = 14180

def handle(method, path, body=b""):
    """Pure request handler (testable): returns (status, content_type, bytes)."""
    if method == "GET" and path == "/":
        return 200, "text/html; charset=utf-8", PAGE.encode("utf-8")
    if method == "GET" and path == "/api/health":
        return 200, "application/json", json.dumps(
            {"ok": True, "agente": "ara1418", "porta": PORT}).encode()
    if method == "GET" and path == "/api/demo":
        return 200, "application/json", json.dumps(demo()).encode()
    if method == "POST" and path == "/api/plan":
        try:
            data = json.loads(body or b"{}")
            items = data["items"] if isinstance(data, dict) and "items" in data else [data]
            return 200, "application/json", json.dumps(plan(items)).encode()
        except (ValueError, KeyError, TypeError) as exc:
            return 400, "application/json", json.dumps({"error": str(exc)}).encode()
    return 404, "application/json", b'{"error":"not found"}'

class Handler(BaseHTTPRequestHandler):
    def _reply(self, method):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else b""
        status, ctype, payload = handle(method, self.path.split("?")[0], body)
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)
    def do_GET(self): self._reply("GET")
    def do_POST(self): self._reply("POST")
    def log_message(self, *args): pass

def serve(port=PORT):
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print("ARA 1418 Comet Watch at http://127.0.0.1:%d" % port)
    server.serve_forever()
