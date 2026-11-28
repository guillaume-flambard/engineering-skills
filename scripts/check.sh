#!/bin/sh
# Same checks before push and in CI: framework rules, then a secret scan.
set -e
cd "$(dirname "$0")/.."
python3 scripts/check.py
if command -v gitleaks >/dev/null 2>&1; then
  gitleaks git --redact --no-banner .
else
  echo "gitleaks not installed: secret scan skipped locally (CI runs it)"
fi
