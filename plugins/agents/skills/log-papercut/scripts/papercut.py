#!/usr/bin/env python3
"""papercut: coding agents report the tooling frictions they hit, in one command.

An agent knows when a tool, a skill, a hook or a doc wastes its time. It writes
that down in one command; whoever owns the component sees the pile grow and fixes
the ones that repeat.

The ledger is one JSON line per event, append-only. Each line is written in a
single write() with O_APPEND, so several sessions can write at once without a lock.
The state of a papercut (open, closed) is rebuilt by replaying the events in order.

  papercut.py add --skill <name> --tried "..." --expected "..." --got "..." [--fix "..."]
  papercut.py list [--skill NAME] [--all]
  papercut.py close ID --note "fixed in <commit>"
  papercut.py summary

Ledger location: $PAPERCUT_LEDGER, else $XDG_STATE_HOME/papercut/ledger.jsonl,
else ~/.local/state/papercut/ledger.jsonl. Standard library only, no network.
"""
import argparse
import datetime as dt
import json
import os
import re
import socket
import subprocess
import sys
from collections import Counter, defaultdict

STATE = os.environ.get("XDG_STATE_HOME") or os.path.expanduser("~/.local/state")
LEDGER = os.environ.get("PAPERCUT_LEDGER") or os.path.join(STATE, "papercut", "ledger.jsonl")
MAX_FIELD = 600
# Rough guard: a papercut describes a command and an error, never a secret.
SECRET = re.compile(
    r"(sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|xox[abprs]-[A-Za-z0-9-]{10,}"
    r"|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|(?i:password|passwd|secret|token)\s*[=:]\s*\S{6,})"
)


def now():
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def project():
    try:
        top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, timeout=3).stdout.strip()
        return os.path.basename(top) if top else os.path.basename(os.getcwd())
    except Exception:
        return os.path.basename(os.getcwd())


def append(event):
    line = (json.dumps(event, ensure_ascii=False) + "\n").encode("utf-8")
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    fd = os.open(LEDGER, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        os.write(fd, line)
    finally:
        os.close(fd)


def load():
    """Replay the ledger: {id: papercut}, with status open or closed."""
    cuts = {}
    try:
        with open(LEDGER, encoding="utf-8") as f:
            for raw in f:
                try:
                    ev = json.loads(raw)
                except ValueError:
                    continue
                if ev.get("event") == "add":
                    ev["status"] = "open"
                    cuts[ev["id"]] = ev
                elif ev.get("event") == "close" and ev.get("id") in cuts:
                    cuts[ev["id"]]["status"] = "closed"
                    cuts[ev["id"]]["closed_note"] = ev.get("note", "")
    except FileNotFoundError:
        pass
    return cuts


def cmd_add(a):
    fields = {k: (getattr(a, k) or "").strip() for k in ("skill", "tried", "expected", "got", "fix")}
    for k, v in fields.items():
        if len(v) > MAX_FIELD:
            sys.exit(f"papercut: --{k} is longer than {MAX_FIELD} characters; keep the decisive line.")
        if SECRET.search(v):
            sys.exit(f"papercut: --{k} looks like a secret; remove it and describe the error without the value.")
    if not fields["skill"] or not fields["got"]:
        sys.exit("papercut: --skill and --got are required.")
    pid = f"pc-{dt.datetime.now().strftime('%Y%m%d-%H%M%S')}-{os.getpid() % 10000:04d}"
    append({"event": "add", "id": pid, "ts": now(), "host": socket.gethostname().split(".")[0],
            "project": project(), "agent": a.agent or os.environ.get("PAPERCUT_AGENT", "unknown"), **fields})
    print(pid)


def cmd_list(a):
    cuts = [c for c in load().values() if a.all or c["status"] == "open"]
    if a.skill:
        cuts = [c for c in cuts if c["skill"] == a.skill]
    if not cuts:
        print("no papercut" + ("" if a.all else " open"))
        return
    by = defaultdict(list)
    for c in cuts:
        by[c["skill"]].append(c)
    for skill, items in sorted(by.items(), key=lambda kv: -len(kv[1])):
        print(f"## {skill} ({len(items)})")
        for c in sorted(items, key=lambda c: c["ts"]):
            print(f"- {c['id']} [{c['status']}] {c['ts'][:16]} {c['project']}")
            print(f"  tried: {c['tried']}")
            print(f"  expected: {c['expected']}")
            print(f"  got: {c['got']}")
            if c.get("fix"):
                print(f"  fix: {c['fix']}")
            if c.get("closed_note"):
                print(f"  closed: {c['closed_note']}")


def cmd_close(a):
    if a.id not in load():
        sys.exit(f"papercut: {a.id} not found.")
    append({"event": "close", "id": a.id, "ts": now(), "note": a.note})
    print(f"{a.id} closed")


def cmd_summary(_a):
    opened = [c for c in load().values() if c["status"] == "open"]
    if not opened:
        return
    week = dt.datetime.now().astimezone() - dt.timedelta(days=7)
    recent = sum(1 for c in opened if dt.datetime.fromisoformat(c["ts"]) >= week)
    top = ", ".join(f"{s} ({n})" for s, n in Counter(c["skill"] for c in opened).most_common(3))
    print(f"{len(opened)} open, {recent} in the last 7 days. Most hit: {top}")


def main():
    p = argparse.ArgumentParser(prog="papercut", description=__doc__.split("\n\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("add")
    s.add_argument("--skill", required=True, help="the skill, tool, hook or doc at fault")
    s.add_argument("--tried", required=True, help="the exact command or action")
    s.add_argument("--expected", required=True)
    s.add_argument("--got", required=True, help="the decisive error line and exit code")
    s.add_argument("--fix", help="what would fix it, or the workaround found")
    s.add_argument("--agent", help="claude-code, codex, opencode... (default: $PAPERCUT_AGENT)")
    s.set_defaults(fn=cmd_add)
    s = sub.add_parser("list")
    s.add_argument("--skill")
    s.add_argument("--all", action="store_true", help="include closed ones")
    s.set_defaults(fn=cmd_list)
    s = sub.add_parser("close")
    s.add_argument("id")
    s.add_argument("--note", required=True, help="what was fixed, or why it stays")
    s.set_defaults(fn=cmd_close)
    s = sub.add_parser("summary")
    s.set_defaults(fn=cmd_summary)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
