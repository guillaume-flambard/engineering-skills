# A filled papercut

```bash
python3 scripts/papercut.py add --agent claude-code \
  --skill "<tool name>" \
  --tried "<tool> --frozen-lockfile install" \
  --expected "the flag is accepted, as the help lists it" \
  --got "Unknown option: frozen-lockfile (exit 1)" \
  --fix "the flag only works after the subcommand: <tool> install --frozen-lockfile; update the help"
```

Output: `pc-<date>-<time>-<n>`. Quote it in the report.

In the ledger, one line:

```json
{"event": "add", "id": "pc-...", "ts": "...", "host": "...", "project": "...", "agent": "claude-code", "skill": "<tool name>", "tried": "...", "expected": "...", "got": "...", "fix": "..."}
```
