from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


ROOT = Path(__file__).resolve().parent
WEB_ROOT = ROOT / "static"


class TradingSiteHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/", "/index.html"):
            self.send_error(404, "Not found")
            return

        page = (WEB_ROOT / "index.html").read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(page)

    def log_message(self, format, *args):
        print(f"{self.address_string()} - {format % args}")


def main():
    host = "127.0.0.1"
    port = 8000
    print(f"Paper trading dashboard running at http://{host}:{port}")
    print("Demo only: trades and balances are simulated; no real orders are placed.")
    try:
        ThreadingHTTPServer((host, port), TradingSiteHandler).serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")


if __name__ == "__main__":
    main()
