# Decision log: <project>

One file per project, at `docs/decision-log.md`. Every skill, whatever its family, reads it first and appends one entry when it decides something. Newest entry at the top. Entries are never rewritten: a changed decision gets a new entry that points to the old one.

Tags: **[read]** source cited, **[inferred]** reasoning given, **[not verified]** what is missing.

For a design or product choice, say how strong the source is instead of a plain [read], strongest first: **[result: ...]** a published study or experiment, **[measured: ...]** your own measurement, **[rule: ...]** a documented guideline or standard, **[seen: ...]** a practice observed in other products. After a comma, a result may say its direction: `contrary`, `no effect`, or `neighbouring` (about a similar pattern, not this one). A search that found nothing is written [not verified: nothing found in <where>, <date>]: it is a result too. Cite only a source opened during the task.

Several agents in parallel all append at the top, so the file conflicts at each merge: keep both entries, newest first.

---

## <YYYY-MM-DD> · <skill> · <decision in one line>

- **Decision:** <what was decided>.
- **Evidence:**
  - <fact> [read: <source>]
  - <fact> [inferred: <reasoning>]
  - <fact> [not verified: <what is missing, who holds it>]
- **Would change it:** <the observable fact that would reverse this decision, with a number when possible>.
- **Gate:** <ready for the next step: yes / no, and what is missing>.
- **Next:** <skill or action>. File: <docs/product/...>.
- **Replaces:** <date of the entry this one overrides, or "none">.
