#!/bin/sh
# Proves the pre-commit secret scan of lefthook.example.yml blocks a planted
# secret and lets a clean commit through. Works in a throwaway repository under
# $TMPDIR; touches nothing else. Needs git, gitleaks and lefthook on PATH
# (or LEFTHOOK=<path to the binary>).
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
LH=${LEFTHOOK_BIN:-lefthook}
# Missing tools: say so, never a silent pass.
for tool in "$LH" gitleaks git; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    echo "skipped: $(basename "$tool") missing, the Git hook test did not run"
    exit 0
  fi
done
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
cd "$T"
git init -q
git config user.email test@example.com
git config user.name test
cp "$HERE/lefthook.example.yml" lefthook.yml

pass=0
fail=0
check() { if [ "$2" = "$3" ]; then pass=$((pass + 1)); echo "ok   $1"; else fail=$((fail + 1)); echo "FAIL $1: exit $2, want $3"; fi; }

# A clean file passes.
echo "hello" > readme.txt
git add readme.txt
set +e; "$LH" run pre-commit >/dev/null 2>&1; code=$?; set -e
check "clean commit passes" "$code" 0
git commit -q -m clean --no-verify

# A planted token is refused. Built from parts: no real secret exists.
printf 'GITHUB_TOKEN=%s%s\n' "ghp_" "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8" > config.txt
git add config.txt
set +e; "$LH" run pre-commit >/dev/null 2>&1; code=$?; set -e
[ "$code" -ne 0 ] && code=1
check "planted token blocked" "$code" 1

echo "$pass passed, $fail failed"
[ "$fail" -eq 0 ]
