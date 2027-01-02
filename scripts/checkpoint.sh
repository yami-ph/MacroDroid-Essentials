#!/data/data/com.termux/files/usr/bin/sh
# Portable, read-only checkpoint for MacroDroid Essentials.
set -eu
ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
cd "$ROOT"

printf '%s\n' '[INFO] MacroDroid Essentials checkpoint'

if command -v python3 >/dev/null 2>&1; then
  PYTHON=python3
elif command -v python >/dev/null 2>&1; then
  PYTHON=python
else
  printf '%s\n' '[FAIL] Python 3 is required. Install it with: pkg install python'
  exit 1
fi

printf '%s\n' '[INFO] Running unit tests'
"$PYTHON" -m unittest discover -s tests -v

printf '%s\n' '[INFO] Validating capability JSON'
"$PYTHON" -m json.tool config/capabilities.json >/dev/null

printf '%s\n' '[INFO] Checking shell script syntax'
sh -n scripts/preflight-adb.sh
sh -n scripts/checkpoint.sh

if command -v node >/dev/null 2>&1; then
  printf '%s\n' '[INFO] Checking wizard JavaScript syntax'
  node --check wizard/wizard.js
else
  printf '%s\n' '[WARNING] Node.js not installed; JavaScript syntax check skipped.'
  printf '%s\n' '[INFO] Optional: pkg install nodejs'
fi

printf '%s\n' '[SUCCESS] Checkpoint passed.'
