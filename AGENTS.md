# Rules for agents and contributors

- Stack: Markdown only. Each skill follows the Agent Skills format (https://agentskills.io/specification): one folder under `skills/`, `name` equal to the folder name, a `description` that says what the skill does and when to use it, the artifact template in `assets/template.md`.
- Every skill keeps the same parts: inputs (the decision log first), numbered steps with a clear "done when", how to write the document, mistakes and what to do instead, "ready for the next step when" (its gate), a worked example, the next step, `assets/` and `evals/`.
- A change to a skill reruns its evals (`docs/evals.md`) and replaces its `evals/results.md`; a result older than the change says so.
- Keep each `SKILL.md` under 150 lines. A new skill earns its place when a real project needed it; say which in the pull request.
- Every rule taken from a method cites its source in `docs/research.md`.
- Examples are anonymised: no client name, no private data.
- Plain English, short sentences. No em dash or en dash anywhere, HTML entities included.
- Commits follow Conventional Commits (`feat:`, `fix:`, `docs:`).
