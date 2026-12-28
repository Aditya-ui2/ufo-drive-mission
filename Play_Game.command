#!/bin/bash
cd "$(dirname "$0")"
echo "=================================================="
echo "🏎️  CYBERPUNK HIGHWAY 3D - GAME LAUNCHER"
echo "=================================================="
echo "Opening game in your browser..."
sleep 1
open "http://localhost:8000/index.html"
python3 -m http.server 8000
