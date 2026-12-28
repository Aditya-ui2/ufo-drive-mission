import http.server
import socketserver
import webbrowser
import os
import sys

PORT = 8000

# Change working directory to the directory of this script
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Enable CORS and range requests for 3D assets
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        super().end_headers()

# Find an available port if 8000 is taken
for p in range(PORT, PORT + 20):
    try:
        httpd = socketserver.TCPServer(("", p), Handler)
        PORT = p
        break
    except OSError:
        continue

url = f"http://localhost:{PORT}/index.html"
print("=" * 55)
print("🚀 CYBERPUNK HIGHWAY 3D GAME SERVER STARTED!")
print(f"👉 Playing locally: {url}")
print("=" * 55)

# Open browser automatically
webbrowser.open(url)

try:
    httpd.serve_forever()
except KeyboardInterrupt:
    print("\n🛑 Server stopped.")
    sys.exit(0)
