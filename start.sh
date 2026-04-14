#!/bin/bash
set -e

VENV_DIR="$(dirname "$0")/.venv"

if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
    echo "Installing dependencies..."
    "$VENV_DIR/bin/pip" install -r "$(dirname "$0")/requirements.txt"
fi

exec "$VENV_DIR/bin/python" "$(dirname "$0")/server.py"
