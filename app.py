from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse

from routes import handle_request


class RequestHandler(BaseHTTPRequestHandler):
    def _send(self, status, payload):
        import json
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _dispatch(self):
        import json
        parsed = urlparse(self.path)
        length = int(self.headers.get("Content-Length", "0"))
        raw_body = self.rfile.read(length) if length else b"{}"
        try:
            body = json.loads(raw_body.decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            return self._send(400, {"error": "Invalid JSON"})

        status, payload = handle_request(
            self.command, parsed.path, parsed.query, body
        )
        self._send(status, payload)

    do_GET = _dispatch
    do_POST = _dispatch
    do_PATCH = _dispatch

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), RequestHandler)
    print("Ticket API running at http://127.0.0.1:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server.")
        server.server_close()
