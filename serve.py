#!/usr/bin/env python3
"""Serve the site with clean URLs: /route → route.html, /route/ → route.html, / → index.html."""
import http.server
import os
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
DIR = os.path.dirname(os.path.abspath(__file__)) if "__file__" in dir() else os.getcwd()

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=DIR, **kw)

    def do_GET(self):
        path = self.path.split("?")[0].split("#")[0]
        if path.endswith("/"):
            path = path[:-1]
        if path and not os.path.splitext(path)[1]:
            html = f"{DIR}{path}.html"
            if os.path.isfile(html):
                self.path = f"{path}.html"
            elif path:
                legal = f"{DIR}/legal{path}.html"
                if os.path.isfile(legal):
                    self.path = f"/legal{path}.html"
        super().do_GET()

if __name__ == "__main__":
    os.chdir(DIR)
    http.server.HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
