<!-- Illustration distilled from a real project (a platform for technical challenges, November 2026). Names, paths, versions and open findings are left out on purpose. -->

# Routing: security pass on a challenge platform's web front end

Read first: the decision log (empty), the product files, the package manager settings, the agent settings, the Markdown renderer, the submission views, the audit output.

```
Q1. Does the front end render content written by other users?
Recommended: yes, Markdown pages written by their owners and links returned by the API; route to threat-model first.

Q2. Does the platform run code its users upload, and does the front end touch it?
Recommended: the backend runs it; the front end only shows status and score. Model it, transfer isolation to the backend.

Q3. Which secrets does the front end need?
Recommended: none. Scan the history anyway.

Q4. Does a coding agent build this, with which access?
Recommended: yes; run secure-ai-dev-setup on the repository after the threat model.
```

Route: `threat-model`, then `dependency-check`, `secure-ai-dev-setup`, and `security-review` on the first change. Size: every gate, because content crosses a trust boundary (author to reader). Gate behind: none yet, so the threat model comes first.
