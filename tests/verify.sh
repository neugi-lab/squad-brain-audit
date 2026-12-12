#!/usr/bin/env bash
# Full offline gate: unit tests + one-command demo + secret/home-path scan.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m unittest discover -s tests -v
python3 demo.py
echo "--- secret / home-path / email scan ---"
if grep -RInE "/home/[a-z]+|~/workspace|[A-Za-z0-9._%+-]+@(gmail|neugi)\.|\bsk-[A-Za-z0-9_-]{20,}|\bghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY" \
    --exclude-dir=out --exclude=verify.sh . ; then
  echo "SCAN FAIL: hits above" >&2; exit 1
fi
echo "scan clean"
echo "ALL GREEN"
