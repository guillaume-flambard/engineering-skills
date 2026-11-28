#!/bin/sh
# Same checks before push and in CI: framework rules, hook tests, then a secret scan.
set -e
cd "$(dirname "$0")/.."
python3 scripts/check.py
if [ -x scripts/check-hooks.sh ]; then
  sh scripts/check-hooks.sh
fi
if command -v gitleaks >/dev/null 2>&1; then
  gitleaks git --redact --no-banner .
else
  echo "skipped: gitleaks missing, the secret scan did not run locally (CI runs it)"
fi
