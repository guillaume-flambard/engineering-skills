# Rules for agents and contributors

- Stack: Markdown, plus one standard-library Python check (`scripts/check.py`). Skills follow the Agent Skills format (https://agentskills.io/specification) and live in `plugins/<family>/skills/<name>/`: `name` equal to the folder name, a `description` that says what the skill does and when to use it, the document template in `assets/`.
- Every skill keeps the same parts: inputs (the decision log first), numbered steps with a clear "done when", how to write the document, mistakes and what to do instead, "Ready for the next step when" (its gate), a worked example, the next step, and a link to its evals.
- Evals live in `plugins/<family>/evals/<name>/` (Claude Code refuses an eval folder inside `skills/`): `triggers.md`, `rubric.md`, `results.md` and case folders with `prompt.md` and `graders/`. A change to a skill reruns its evals (`docs/evals.md`) and replaces `results.md`; a result older than the change says so.
- Keep each `SKILL.md` under 150 lines. A new skill earns its place when a real project needed it; say which in the pull request.
- Every rule taken from a method cites its source in `docs/research.md`.
- Examples are anonymised: no client name, no private data.
- Plain English, short sentences. No em dash or en dash anywhere, HTML entities included. No local paths, no AI attribution.
- Run `scripts/check.sh` before pushing; CI runs the same checks. Bump the version in `plugin.json` and add a `CHANGELOG.md` line for every release.
- Commits follow Conventional Commits (`feat:`, `fix:`, `docs:`).
