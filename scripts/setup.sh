#!/bin/sh
# Gate 0: python present, pages and routes present, checklist green.
set -eu

cd "$(dirname "$0")/.."

python3 --version
test -f .nojekyll
test -f CNAME
python3 scripts/verify_rules.py .
python3 scripts/verify_seo.py

echo "phase0: pass"
