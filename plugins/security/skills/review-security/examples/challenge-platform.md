<!-- Illustration distilled from a real project (a platform for technical challenges, November 2026). Names, paths, versions and open findings are left out on purpose. -->

# Security review: adding a Content Security Policy to a front-end build

Class: headers and CSP; user content and URLs (new tests). No dependency, auth or agent setting changed.

## Sink search

| Pattern | Hits | Verdict |
|---|---|---|
| raw-HTML sinks, `eval`, `new Function` | none | safe |
| raw-HTML Markdown plugins, custom URL transform | none added; one test renders a link from data on purpose | safe |
| secrets in code or logs | none | safe |
| widened CSP directive | inline styles allowed | accepted: measured, two violations per page without it, from two UI libraries; CSS cannot run script |

## Findings

| # | Severity | Reproduction | Status | Fix |
|---|---|---|---|---|
| F1 | high (the check could never fail) | the injection probe read the wrong global, so a page with no policy also reported "script did not run" | confirmed, fixed before commit | read the right global, and require the browser's own `script-src` violation report |
| F2 | low | the build writes quotes as HTML entities; the first parser read every directive wrong | confirmed, fixed | decode the entities the browser decodes |
| F3 | info | a `<meta>` policy cannot carry `frame-ancestors`, reporting or HSTS | accepted | handed to whoever serves the app |

## Not reviewed

Response headers (the host sets them), the component workshop page (not shipped), and the dev server, which runs without the policy by design.
