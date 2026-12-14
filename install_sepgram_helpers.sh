#!/bin/bash
# Patch helper sepgram: ikb()/btn() support tuple-3 + ButtonStyle
# Jalankan SETELAH venv + pip install -r requirements.txt
set -e
REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
SP="${1:-$REPO_DIR/venv/lib/python3.12/site-packages/pyrogram}"
HELPERS="$SP/helpers/helpers.py"
if [ ! -f "$HELPERS" ]; then
  HELPERS=$(find "$SP" -path "*pyrogram/helpers/helpers.py" 2>/dev/null | head -1)
fi
if [ ! -f "$HELPERS" ]; then
  echo "ERROR: helpers.py sepgram tidak ditemukan"
  exit 1
fi
cp "$HELPERS" "$HELPERS.bak" 2>/dev/null || true
cp "$REPO_DIR/sepgram_patch/helpers.py" "$HELPERS"
echo "OK: ikb() patched ($HELPERS)"
