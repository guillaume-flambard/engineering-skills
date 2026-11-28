#!/usr/bin/env python3
"""PreToolUse guard for coding agents (Claude Code and Codex share this input shape).

Blocks three things Git cannot see, because they happen before any commit:
  1. a command that carries a literal secret (token, cloud key, private key),
  2. reading or editing secret files (.env and .env.*, private keys, .pem),
     whether through the agent's file tools or a shell command,
  3. a force push.

Exit 2 blocks the call and the message on stderr goes back to the agent.
The message never repeats the secret.

Fails open: a payload it cannot read passes, so a broken guard never blocks all
work. That is a choice: a guard is one layer, not the wall. See hooks/README.md.
Standard library only, no network, reads nothing but its own input.
"""
import json
import re
import shlex
import sys

# Literal secret formats. A reference such as $TOKEN is not a secret.
SECRET_PATTERNS = [
    ("GitHub token", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36,}\b|\bgithub_pat_[A-Za-z0-9_]{40,}\b")),
    ("AWS access key", re.compile(r"\b(AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("API secret key", re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}\b")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]

# Secret files. .env.example and .env.sample are templates, not secrets.
SECRET_FILE = re.compile(
    r"(^|/)\.env(\.(?!example$|sample$|template$)[\w.-]+)?$"
    r"|(^|/)id_(rsa|dsa|ecdsa|ed25519)$"
    r"|\.(pem|p12|pfx|key)$"
)
FILE_TOOLS = {"Read", "Edit", "Write", "MultiEdit", "NotebookEdit"}
READERS = {"cat", "head", "tail", "less", "more", "sed", "awk", "grep", "rg", "cp", "mv", "base64", "xxd", "od", "strings", "source", "."}
SEGMENTS = re.compile(r"&&|\|\||;|\||\n")


def block(reason):
    sys.stderr.write(f"Blocked by agent-guard: {reason}\n")
    sys.exit(2)


def words(segment):
    try:
        return shlex.split(segment, comments=False)
    except ValueError:
        return segment.split()


def is_force_push(w):
    if not w or w[0] != "git":
        return False
    i = 1
    while i < len(w) and w[i].startswith("-"):  # git -C dir, git -c key=val
        i += 2 if w[i] in ("-C", "-c") else 1
    if i >= len(w) or w[i] != "push":
        return False
    rest = w[i + 1:]
    return any(a in ("-f", "--force") or a.startswith("--force") or (a.startswith("+") and len(a) > 1) for a in rest)


def check_command(cmd):
    for name, pattern in SECRET_PATTERNS:
        if pattern.search(cmd):
            block(f"the command contains a literal {name}. Read it from the environment or a secret manager instead, and rotate it if it was real.")
    for segment in SEGMENTS.split(cmd):
        w = words(segment.strip())
        if not w:
            continue
        if is_force_push(w):
            block("force push. Push normally, or ask the person to run it themselves.")
        if w[0] in READERS:
            for arg in w[1:]:
                path = arg.replace("~", "$HOME", 1)
                if not arg.startswith("-") and SECRET_FILE.search(path):
                    block(f"reading a secret file ({arg.split('/')[-1]}). Ask the person for the value you need, without the secret.")


def main():
    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        sys.exit(0)
    if not isinstance(payload, dict):
        sys.exit(0)
    tool = payload.get("tool_name", "")
    tool_input = payload.get("tool_input") or {}
    command = tool_input.get("command")
    if isinstance(command, str):
        check_command(command)
    path = tool_input.get("file_path") or tool_input.get("notebook_path")
    if tool in FILE_TOOLS and isinstance(path, str) and SECRET_FILE.search(path):
        block(f"{tool} on a secret file ({path.split('/')[-1]}). Ask the person for the value you need, without the secret.")
    sys.exit(0)


if __name__ == "__main__":
    main()
