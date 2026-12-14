import os
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/chao":
            self.responder(200, "chao")
        elif self.path == "/live":
            self.responder(200, "ok")
        else:
            self.responder(404, "no encontrado")

    def responder(self, codigo, texto):
        cuerpo = texto.encode()
        self.send_response(codigo)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", "8000"))
    HTTPServer(("0.0.0.0", puerto), Handler).serve_forever()