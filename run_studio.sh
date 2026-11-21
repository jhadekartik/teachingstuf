#!/bin/bash
ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
export PATH="/Users/jhadekartik/.local/node/bin:$PATH"

echo "=========================================================="
echo " 🚀 Starting AI Video Studio on http://localhost:8000 "
echo "=========================================================="

cd "$ROOT_DIR/app/backend"
"$ROOT_DIR/.venv/bin/python3" server.py
