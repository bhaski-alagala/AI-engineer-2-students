#!/usr/bin/env bash
set -euo pipefail
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_DIR"
if [[ ! -x .venv/bin/uvicorn ]]; then
  echo "Run ./scripts/setup_ubuntu.sh first."
  exit 1
fi
exec .venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8080
