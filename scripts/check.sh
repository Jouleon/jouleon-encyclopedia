#!/usr/bin/env bash
# The checks of CI: articles complete and in the allowed form, generated files up to date.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/build.py --check
