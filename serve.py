import http.server
import socketserver
import os
import sys

DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        # Cache heavy .glb 3D models on mobile/browser, but never cache HTML/JS/JSON
        if self.path.lower().endswith('.glb'):
            self.send_header('Cache-Control', 'public, max-age=86400')
        else:
            self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
            self.send_header('Pragma', 'no-cache')
            self.send_header('Expires', '0')
        super().end_headers()

class ThreadedHTTPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True

def run():
    ports = [8000, 8001, 8002, 8080, 8888, 3000]
    httpd = None
    active_port = None
    for p in ports:
        try:
            httpd = ThreadedHTTPServer(("", p), Handler)
            active_port = p
            break
        except OSError:
            continue

    if not httpd:
        httpd = ThreadedHTTPServer(("", 0), Handler)
        active_port = httpd.server_address[1]

    print(f"Server (No-Cache) running at http://localhost:{active_port}", flush=True)
    with httpd:
        httpd.serve_forever()

if __name__ == "__main__":
    run()
