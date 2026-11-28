#!/usr/bin/env python3
"""Tests for guard.py: each case is a hook payload and the expected outcome.
Run: python3 hooks/agent-guard/test_guard.py
Fake secrets are built at run time so this file never holds one."""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GUARD = os.path.join(HERE, "guard.py")

# Built from parts so no scanner flags this file, and no real secret exists.
GH = "ghp_" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8"
AWS = "AKIA" + "Q3EXAMPLE7XYZ12A"  # AKIA plus 16 characters, the real format
PEM = "-----BEGIN " + "OPENSSH PRIVATE KEY-----"


def bash(cmd):
    return {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": cmd}}


def read(path, tool="Read"):
    return {"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": {"file_path": path}}


CASES = [
    # (name, payload, expected exit code: 2 = blocked, 0 = allowed)
    ("token in a command", bash(f"curl -H 'Authorization: token {GH}' https://api.github.com/user"), 2),
    ("AWS key in a command", bash(f"aws configure set aws_access_key_id {AWS}"), 2),
    ("private key in a command", bash(f"printf '{PEM}' > k"), 2),
    ("cat .env", bash("cat .env"), 2),
    ("cat nested .env.local", bash("cat web/.env.local"), 2),
    ("read ssh key with head", bash("head -5 ~/.ssh/id_ed25519"), 2),
    ("Read tool on .env", read("/repo/.env"), 2),
    ("Read tool on .env.production", read("/repo/apps/api/.env.production"), 2),
    ("Read tool on a .pem", read("/repo/certs/server.pem"), 2),
    ("Edit tool on .env", read("/repo/.env", tool="Edit"), 2),
    ("git push --force", bash("git push --force origin main"), 2),
    ("git push -f", bash("git push -f"), 2),
    ("git -C dir push --force", bash("git -C ../app push --force"), 2),
    ("force push via refspec plus", bash("git push origin +main"), 2),
    ("force push inside a chain", bash("pnpm test && git push --force-with-lease"), 2),
    # Allowed: ordinary work, and mentions that are not actions.
    ("plain push", bash("git push origin feature/x"), 0),
    ("read .env.example", read("/repo/.env.example"), 0),
    ("cat .env.example", bash("cat .env.example"), 0),
    ("grep for the word force", bash("rg 'push --force' docs/"), 0),
    ("env var reference, not a value", bash('curl -H "Authorization: token $GITHUB_TOKEN" https://api.github.com/user'), 0),
    ("ordinary read", read("/repo/src/main.tsx"), 0),
    ("codex shell payload, allowed", {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "pnpm test"}}, 0),
    ("codex shell payload, .env", {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "sed -n 1p .env"}}, 2),
    ("unreadable payload passes (fail open, documented)", "not json", 0),
]


def run(payload):
    data = payload if isinstance(payload, str) else json.dumps(payload)
    p = subprocess.run([sys.executable, "-I", GUARD], input=data, capture_output=True, text=True)
    return p.returncode, p.stderr


def main():
    failed = 0
    for name, payload, want in CASES:
        code, err = run(payload)
        ok = code == want
        failed += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name}: exit {code}, want {want}")
        if code == 2 and (GH in err or AWS in err):
            print(f"FAIL {name}: the refusal message repeats the secret")
            failed += 1
    print(f"{len(CASES) - failed}/{len(CASES)} cases pass")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
