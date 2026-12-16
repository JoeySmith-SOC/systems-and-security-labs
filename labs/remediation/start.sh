#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1 || ! python3 -c 'import sys; sys.exit(sys.version_info < (3,9))'; then
  echo 'Use Python 3.9 or later from your Linux distribution. Nothing was installed.' >&2
  exit 1
fi
export PYTHONDONTWRITEBYTECODE=1
echo 'Local readiness (keep this part private)'
python3 lab.py check
echo 'Local file permission exercise'
python3 lab.py permissions
echo 'Automated tests'
python3 -m unittest discover -s tests -v
printf '%s\n' 'Now rank the five cases yourself. Then compare with: python3 lab.py triage'
