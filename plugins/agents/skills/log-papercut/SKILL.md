---
name: log-papercut
description: "Report a tooling papercut in one command, the moment you fight a tool, a skill, a hook or a doc: a flag the help lists but the tool refuses, a command that exits 0 on failure, a skill that points to the wrong path, a hook that blocks a legitimate command, a query that returns nothing when it should, a workaround found after several tries. Use before moving on from any such friction, and to list or close known papercuts."
license: MIT
---

# Log a papercut: agents report what slows them down

A **papercut** is a small, repeatable friction in the tooling, not in the code of the task: a flag the help lists and the tool refuses, a command that exits 0 on an error, a skill that sends you to the wrong path, a hook that blocks a legitimate command. Each one written down saves the next session the same workaround. The idea comes from Uber Engineering, which reported that an always-available papercut skill let its agents file thousands of friction reports in three months, hundreds of them fixed ("How Uber Evals 1 Million Agent Skill Invocations a Month", read through summaries).

The script ships with this skill: `scripts/papercut.py`, standard library only. The ledger is one append-only file, safe when several sessions write at once: `$PAPERCUT_LEDGER`, else `~/.local/state/papercut/ledger.jsonl`.

## Inputs

- The friction you just hit: the exact command or action, what you expected, the decisive error line and exit code.
- The workaround, if you found one.

## Steps

1. **Check whether it is known**: `python3 scripts/papercut.py list --skill <name>`. A workaround already written saves you turns. Done when you have read the list, or it is empty.
2. **Unblock your task** as best you can.
3. **Log the papercut, one command per friction**, when you find the workaround or give up:

   ```bash
   python3 scripts/papercut.py add --agent <claude-code|codex|opencode> \
     --skill "<skill, tool, hook or doc>" \
     --tried "<exact command or action>" \
     --expected "<what should have happened>" \
     --got "<decisive error line, exit code>" \
     --fix "<what would fix it, or the workaround>"
   ```

   Done when the command prints an id `pc-...`. Quote it in your report.
4. **Close it once fixed**: `python3 scripts/papercut.py close <id> --note "<commit or reason>"`. `summary` gives a one-line count for a status page.

What a papercut holds: commands, paths, error messages. The script refuses anything that looks like a secret and any field over 600 characters: keep the decisive line, not the whole log.

Not a papercut: a bug in the code you are working on (that is the task), a one-off network outage, a style preference.

Template: [assets/template.md](assets/template.md) shows a filled entry.

## Mistakes, and what to do instead

- A whole log pasted into `--got`. The decisive line and the exit code.
- "The tool is broken". Say what you tried, what you expected and what happened.
- Logging the same papercut again. List first, then add only what is new.
- A token or password in a field. Describe the error without the value.

## If it breaks

| Failure | What to do |
|---|---|
| The script is missing | Write the friction in your final report, under "Papercut not logged". |
| The ledger is not writable | Same, with the write error, or set `PAPERCUT_LEDGER` to a writable path. |
| A field is refused as a secret or too long | Rephrase without the value, keep the error line. |

## Ready for the next step when

- [ ] The known list was read first.
- [ ] Each friction has its own entry with tried, expected and got.
- [ ] The id is quoted in the report, or the friction is written there as not logged.

## Worked example

An agent runs a package manager with a flag the help lists; the tool answers `Unknown option` and exits 1. It finds that the flag only works after the subcommand. It logs: skill `the package manager`, tried the exact command, expected the flag to be accepted, got the error line and exit 1, fix "put the flag after the subcommand; update the help". The script prints `pc-20261128-174210-0421`, quoted in the report. The next agent lists that tool and uses the workaround at once.

## Next step

Back to your task.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/log-papercut/](../../evals/log-papercut/).
