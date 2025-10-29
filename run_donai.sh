#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   bash run_donai.sh "YOUR_GEMINI_API_KEY"
# If the key is omitted, the script uses existing .env if present.

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$PROJECT_DIR"

echo "[DonAI] Using project: $PROJECT_DIR"

PYBIN="python3"
if ! command -v "$PYBIN" >/dev/null 2>&1; then
  echo "[DonAI] python3 not found. Please install Python 3.10+" >&2
  exit 1
fi

if [ ! -d .venv ]; then
  echo "[DonAI] Creating virtual environment (.venv)..."
  "$PYBIN" -m venv .venv
fi

source .venv/bin/activate
python -m pip install --upgrade pip >/dev/null

if [ -f requirements.txt ]; then
  echo "[DonAI] Installing dependencies..."
  pip install -r requirements.txt >/dev/null
else
  echo "[DonAI] requirements.txt missing; installing base deps..."
  pip install django google-generativeai python-dotenv >/dev/null
fi

# Handle API key via arg or existing .env
API_KEY_ARG="${1:-}"
if [ -n "$API_KEY_ARG" ]; then
  echo "[DonAI] Writing GOOGLE_API_KEY from argument to .env"
  printf "%s\n" "GOOGLE_API_KEY=$API_KEY_ARG" > .env
else
  if [ ! -f .env ]; then
    echo "[DonAI] .env not found. Create it or pass your key: bash run_donai.sh \"YOUR_KEY\""
    printf "%s\n" "GOOGLE_API_KEY=" > .env
  fi
fi

echo "[DonAI] Applying database migrations..."
python manage.py migrate

mkdir -p static

echo "[DonAI] Starting server at http://127.0.0.1:8000/"
exec python manage.py runserver 0.0.0.0:8000



