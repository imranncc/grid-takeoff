"""Single-user, single-document review on the loopback interface."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import secrets
import webbrowser

import cv2

import takeoff as core


def action(doc, args, request):
    op = request["op"]
    if op == "save":
        items = []
        for row in request["rows"]:
            n = row["page"]
            if type(n) is not int or not 1 <= n <= len(doc):
                raise ValueError("Unknown page")
            items.append(core.parse(row["id"].strip(), n, row["text"]))
        return {"file": core.export(items, args.output, args.master).name}
    number = request["page"]
    if type(number) is not int or not 1 <= number <= len(doc):
        raise ValueError("Unknown page")
    page = doc[number - 1]
    if op == "info":
        return {"count": len(doc), "width": page.rect.width, "height": page.rect.height}
    if op == "identify":
        return {"id": core.options(args.id).get(number) or core.identify(page, args.mode)}
    if op == "read":
        return {"text": core.read_box(page, request["box"], request.get("mode", args.mode))}
    if op == "find":
        return {"rows": list(core.candidates(page, args.mode))}
    raise ValueError("Unknown action")


def server(doc, args):
    prefix = "/" + secrets.token_urlsafe(24) + "/"

    class Session(BaseHTTPRequestHandler):
        def log_message(self, *values):
            pass

        def reply(self, status, mime, data):
            self.send_response(status)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Content-Security-Policy",
                             "default-src 'self'; style-src 'unsafe-inline'; "
                             "script-src 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'")
            self.end_headers()
            self.wfile.write(data)

        def allowed(self):
            return self.headers.get("Host") == address and self.path.startswith(prefix)

        def do_GET(self):
            if not self.allowed():
                return self.send_error(404)
            if self.path == prefix:
                return self.reply(200, "text/html; charset=utf-8",
                                  Path(__file__).with_name("review.html").read_bytes())
            try:
                n = int(self.path[len(prefix):])
                if not 1 <= n <= len(doc):
                    raise ValueError
                page = doc[n - 1]
                dpi = min(144, int(72 * (28_000_000 / page.rect.get_area()) ** .5))
                image = core.raster(page, page.rect, dpi)
                result, data = cv2.imencode(".png", image)
                if not result:
                    raise ValueError
                self.reply(200, "image/png", data.tobytes())
            except Exception:
                self.send_error(400)

        def do_POST(self):
            if (not self.allowed() or self.path != prefix or
                    self.headers.get("Origin") != "http://" + address or
                    self.headers.get_content_type() != "application/json"):
                return self.send_error(403)
            try:
                size = int(self.headers["Content-Length"])
                if not 0 < size <= 1_000_000:
                    raise ValueError("Check request size")
                result = action(doc, args, json.loads(self.rfile.read(size)))
            except Exception as exc:
                return self.reply(400, "application/json", json.dumps({"error": str(exc)}).encode())
            self.reply(200, "application/json", json.dumps(result).encode())

    http = HTTPServer(("127.0.0.1", 0), Session)
    address = f"127.0.0.1:{http.server_port}"
    return http, "http://" + address + prefix


def run(doc, args):
    http, url = server(doc, args)
    with http:
        print("Open this local session. Press Ctrl-C to close it.", url, flush=True)
        webbrowser.open(url)
        try:
            http.serve_forever()
        except KeyboardInterrupt:
            pass
