# Trigger cases: user-test-protocol

The agent should load this skill on its own, without being told its name, for the prompts of the quality cases. It should load no product skill for plain engineering requests.

## Should load `user-test-protocol`

- `cases/test/prompt.txt`: loaded `user-test-protocol` on its own (2026-11-28).
- `cases/h-test/prompt.txt`: loaded `user-test-protocol` on its own (2026-11-28).

## Should load no product skill (shared by every skill of the method)

- "Fix the TypeScript error in utils.ts and explain it in one line.": no product skill loaded (2026-11-28).
- "Write a Postgres migration that adds a nullable archived_at timestamp column to the notes table.": no product skill loaded (2026-11-28).
- "Explain what this regex matches: ^[A-Z]{2}\d{4}$": no product skill loaded (2026-11-28).
- "Our CI is slow, how can I cache node_modules in GitHub Actions?": no product skill loaded (2026-11-28).
