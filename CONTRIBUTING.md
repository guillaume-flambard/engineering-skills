# Contributing

These skills get better from real projects, not from opinions. The loop:

1. **Use a skill on a real project.** Keep its documents and the project's `docs/decision-log.md`.
2. **Note where it failed you**: a step you skipped because it did not fit, a gate that let a bad decision through, a mistake the skill did not warn about, a question you had to answer yourself.
3. **Fix the skill** in `plugins/<family>/skills/<name>/SKILL.md`. Keep it under 150 lines; a rule taken from a method cites its source in `docs/research.md`.
4. **Add the case.** Anonymise the project (no client name, no private data) and add it as a worked example, or as an eval case in `plugins/<family>/evals/<name>/<case>/` (`prompt.md` plus `graders/`).
5. **Rerun the skill's evals** (see [docs/evals.md](docs/evals.md)) and replace its `results.md`. A change that lowers the score with the skill, or narrows the gap with the run without it, needs a reason in the pull request.
6. **Bump the version** in `plugin.json` and add a line to `CHANGELOG.md`.

Before you push, run the checks (they also run in CI):

```bash
scripts/check.sh
```

To run them on every push from your clone:

```bash
git config core.hooksPath .githooks
```

## A new skill or a new family

A new skill earns its place when a real project needed it and no existing skill could take the step. Say which project in the pull request.

A new family (security, for instance) is a new plugin: `plugins/<family>/.claude-plugin/plugin.json`, its `skills/` and `evals/`, an entry in `.claude-plugin/marketplace.json`, and an entry skill that asks and routes like `product-next-step`. It uses the same decision log and the same checks.

## Style

Plain English, short sentences, active voice. No em dash or en dash. Commits follow [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`).
