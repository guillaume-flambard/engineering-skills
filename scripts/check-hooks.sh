#!/bin/sh
# Security family check not covered by the shared scripts/check.py:
# the hooks must block what they claim to block. Run before every push.
set -e
HERE=$(cd "$(dirname "$0")/.." && pwd)
python3 -I "$HERE/hooks/agent-guard/test_guard.py"
sh "$HERE/hooks/git/test.sh"
