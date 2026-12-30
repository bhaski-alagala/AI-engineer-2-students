import html
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
from tinyai import TinyAI
from projects import PROJECTS, run

ai = TinyAI()

def page(answer=""):
    options = "".join(f'<option value="{n}">{p[0]}</option>' for n, p in PROJECTS.items())
    return ('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            '<body style="font:18px sans-serif;max-width:40em;margin:auto;padding:12px">'
            f'<h2>My AI labs</h2><form method="post"><select name="p">{options}</select>'
            '<textarea name="t" rows="6" style="width:100%" maxlength="4000" required></textarea>'
            f'<button>Run</button></form><pre style="white-space:pre-wrap">{html.escape(answer)}</pre>')

class App(BaseHTTPRequestHandler):
    def send(self, answer=""):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page(answer).encode())

    def do_GET(self):
        self.send()

    def do_POST(self):
        size = min(int(self.headers.get("Content-Length", 0)), 50000)
        form = parse_qs(self.rfile.read(size).decode())
        try:
            self.send(run(form.get("p", [""])[0], form.get("t", [""])[0], ai))
        except ValueError as e:
            self.send(str(e))
        except Exception:
            self.send("The model did not answer. Check your three settings.")

HTTPServer(("0.0.0.0", 8092), App).serve_forever()
