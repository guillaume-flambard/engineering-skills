<!-- Illustration distilled from a real project (a platform for technical challenges, November 2026). Names, paths, versions and open findings are left out on purpose. -->

# Threat model: user-written pages and code submissions

## Trust boundaries

| # | From | To | Data |
|---|---|---|---|
| B1 | page author | every reader's browser | Markdown, links, images |
| B2 | API | reader's browser | URLs and text |
| B3 | browser | API | operations with the viewer's rights |
| B4 | participant upload | the platform's runner | code to execute |
| B5 | runner | participant's page | status, score, error reason |
| B6 | repository content, web pages | coding agent | instructions hidden in text |

## Threats and decisions

| Boundary | Threat | Decision | Owner | Proof |
|---|---|---|---|---|
| B1 | script in raw HTML | mitigate: renderer defaults, no raw-HTML plugin | front end | test with `<img onerror>` and `<script>` |
| B1 | `javascript:`, `vbscript:`, `data:` URL in a link or image | mitigate: the renderer's URL filter | front end | test with five hostile spellings; a control run with the filter disabled lets `javascript:` through, so the test can fail |
| B1 | any XSS the first layer misses | mitigate: a Content Security Policy that only allows the app's own scripts | front end | a build check injects a script into each page and expects the browser to refuse it; it failed first with "no policy" |
| B1 | external images leak the reader's address | decision handed to product: block, or proxy images | product | the policy's `img-src` |
| B2 | script URL from the API | mitigate: the UI library blocks it | front end | test |
| B3 | another user's object read or changed (BOLA) | transfer | API | per-object and per-field checks |
| B3 | abusive queries | transfer | API | depth, alias and cost limits; trusted documents |
| B4 | submitted code escapes to host, network or other jobs; reads hidden data | transfer | runner | isolation with its own kernel, no network, limits, data out of reach |
| B5 | hidden data leaks through error output or repeated submissions | split | front end shows a status and a generic reason only; runner caps output and submissions | the views render only status and reason fields |
| B6 | prompt injection makes the agent leak or push | mitigate | developer | no secret in the repository, sandbox network limited, push left to a person |

## Lessons

- The first version of the CSP proof passed while broken: it read the wrong global, so it could never see a script run. Breaking the control on purpose caught it; the fixed check also requires the browser's own violation report.
- Measuring a strict `style-src` first showed two UI libraries injecting `<style>` at run time; the policy kept inline styles and a strict `script-src`, with the reason written next to it.
- What the runner does was not public, so the threat model lists it as a question for the backend team instead of guessing.
