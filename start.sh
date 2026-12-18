#!/usr/bin/env bash
# Student Task Manager - one-command start for macOS / Linux.
# First run: creates .venv, installs Django, creates the database and the demo
# accounts. Every run: applies migrations and starts the server.
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -x ".venv/bin/python" ]; then
  echo "[1/4] Creating the virtual environment .venv ..."
  python3 -m venv .venv
fi

echo "[2/4] Installing dependencies ..."
.venv/bin/python -m pip install --disable-pip-version-check -q -r requirements.txt

FIRST_RUN=0
[ -f db.sqlite3 ] || FIRST_RUN=1

echo "[3/4] Preparing the database ..."
.venv/bin/python manage.py migrate --verbosity 0
if [ "$FIRST_RUN" = "1" ]; then
  .venv/bin/python manage.py seed_demo
fi

echo "[4/4] Starting the server on http://127.0.0.1:8000/  (press CTRL+C to stop)"
echo "      Log in as  demo / demo12345   (admin panel: admin / admin12345)"
exec .venv/bin/python manage.py runserver 127.0.0.1:8000
