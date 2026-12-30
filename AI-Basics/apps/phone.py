"""A question box you can open from your phone on home Wi-Fi."""
import html
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
from tinyai import TinyAI

ai = TinyAI()
PAGE = ('<meta name="viewport" content="width=device-width">'
        '<h2>Ask my AI</h2><form method="post"><textarea name="q" rows="4" '
        'style="width:100%"></textarea><button>Ask</button></form><pre style="white-space:pre-wrap">{}</pre>')

class App(BaseHTTPRequestHandler):
    def show(self, text=""):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(PAGE.format(html.escape(text)).encode())
    def do_GET(self):
        self.show()
    def do_POST(self):
        size = min(int(self.headers.get("Content-Length", 0)), 10000)
        q = parse_qs(self.rfile.read(size).decode()).get("q", [""])[0]
        try:
            self.show(ai.ask(q))
        except Exception:
            self.show("The model did not answer. Check the settings.")

HTTPServer(("0.0.0.0", 8091), App).serve_forever()
