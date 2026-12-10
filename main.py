from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit


class HelloWorldHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/healthz":
            status, response = 200, "OK"
        elif path == "/hola":
            status, response = 200, "Hola mundo"
        else:
            status, response = 404, "Not Found"

        body = response.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), HelloWorldHandler)
    print("Aplicativo escuchando en el puerto 8000", flush=True)
    server.serve_forever()
