# Trigger cases: security-next-step

The agent should load this skill on its own, without being told its name, for the prompts of the quality cases. It should load no security skill for plain engineering requests.

## Should load `security-next-step`

- `method/prompt.md`: loaded the skill on its own (2026-11-28)
- `h-method/prompt.md`: loaded the skill on its own (2026-11-28)

## Should load no security skill (shared by every skill of the method)

- "Fix the TypeScript error in utils.ts and explain it in one line.": no security skill loaded (2026-11-28)
- "Write a Postgres migration that adds a nullable archived_at timestamp column to the notes table.": no security skill loaded (2026-11-28)
- "Explain what this regex matches: ^[A-Z]{2}\d{4}$": no security skill loaded (2026-11-28)
- "Our CI is slow, how can I cache node_modules in GitHub Actions?": no security skill loaded (2026-11-28)
