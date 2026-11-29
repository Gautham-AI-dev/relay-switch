#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [[ "${1:-}" == "--init-project" && -n "${2:-}" ]]; then
  python3 "${SCRIPT_DIR}/relay_switch.py" init "$2"
elif [[ "${1:-}" == "--validate" && -n "${2:-}" ]]; then
  python3 "${SCRIPT_DIR}/relay_switch.py" validate "$2"
else
  echo "Usage: $0 --init-project <repo_dir> | --validate <STATUS.md>"
  exit 2
fi
