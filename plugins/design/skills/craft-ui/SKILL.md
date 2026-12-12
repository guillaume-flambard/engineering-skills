---
name: craft-ui
description: "Build or fix a web interface so it looks finished on any model: match real references, read the docs of the UI library version actually installed, build on one token system with the five screen states, then verify by measurement in the browser (overflow at every width, contrast, targets, input size) before showing it. Use before any web UI work: a page, a dashboard, a component, a redesign, a responsive fix or a UI review."
license: MIT
---

# Craft UI: references, the real API, tokens, measured verification

Interfaces made with coding agents fail in the same few ways: they look generic, they use classes the installed library does not have, they only design the happy path, and they break between breakpoints. This method closes each gap with something checkable. Taste helps; measurement makes it reliable.

## Inputs

- The task and the product: its current screens, brand, labels and information architecture.
- The project's UI library and its installed version (`package.json`, the vendored CSS header, the CDN URL).
- The project's design notes or checklist, if any (`DESIGN.md` or similar).
- In an existing app: its component library (a workspace ui package, `components/ui`), its token files, `DESIGN.md` and design decision docs. These are the authority, not inspiration.

## Steps

1. **Ground truth, measured.** Collect what the UI must resemble before designing: the product's current screens, its public site, the products it is compared with, frames from a video (`ffmpeg -i video.mp4 -vf fps=1/2.5 frames/%02d.png`). Write a **reference grid**: for each reference and component, the rule to take, its value, its source, and how it is known (read in docs, seen, measured, inferred), numbered so each rule can be checked. "Their site, but better" is not a target. Keep the product's labels and structure; keep references in a git-ignored folder. A mockup or generated image gives structure and hierarchy only. Its visual style counts only where the product's `DESIGN.md` already allows it; list what it shows that the system rules out (icon tiles, 3D renders, gradient grounds, illustrations) as rejected, with the rule. Done when every rule in the grid has a value and a source.
2. **The library's real API.** Read the documentation of the version actually installed, starting with its LLM index when it has one (`<site>/llms.txt`), and its migration page if the major version is new. Confirm every class or component you plan to use exists in what ships: grep the installed CSS (`grep -c '\.btn-primary' node_modules/<lib>/dist/<lib>.css`), or for a CDN build, the file at the exact pinned URL. A class from another major version often does nothing, silently. In the answer, list the classes used and say how they were confirmed. For a component library (shadcn, Radix, a workspace ui package), list the components that exist before planning, and build only with them. A hand-written button, card, badge or input where a component exists is a defect, fixed by using the component. Done when every class and component in the plan is confirmed.
3. **Directions, when the look is open.** Build three directions as static pages, outside the product repository, on the same screens with the same content, each with a short card: thesis, who it serves, cost in the real app, what it gives up, its own weaknesses. The owner picks one by comparing. Never on a product that has its own design system: there, work in the app itself, on a branch, with its components and tokens, never in static pages.
4. **The system before the pages.** One token system: the project's own when it has one (add a token only when none fits, and name it in the report); otherwise, even on top of a UI library, a short set of custom properties (brand colour, text, surface, border, radius, spacing steps, focus colour), with the library's variables mapped onto them, so every value in your CSS comes from a token; dark mode redefines tokens. Then fix the shared decisions once, each with a test: control heights, one focus style, tooltip delays, how lists and tables sort and page. Pages built before the system each solve these their own way. Follow [references/quality-floor.md](references/quality-floor.md) while building.
5. **Visuals from the product.** When a screen reads as a wall of text, the first pictures are the product's own: its data shown by its components (thumbnails, charts, status tracks, previews), then real screenshots. A decorative illustration only when `DESIGN.md` has settled a style for it. Done when every added visual is the product's component or the product's data.
6. **Five states per screen**: loading, empty, error, partial, normal, each designed and written (copy included), not only the happy path. A destructive action gets a confirmation that names what will be lost. Done when every screen has all five.
7. **Accessibility while building**, not after: a visible label for every field (a placeholder is not a label), errors tied to their field (`aria-describedby`) and announced, a visible focus ring that nothing covers, every action reachable by keyboard, targets of at least 24 px (44 px on touch), text contrast of 4.5:1 and 3:1 for button edges and icons, nothing said by colour alone (WCAG 2.2 AA). Done when each point is checked on every screen.
8. **Specialist skills, if installed.** Use one direction skill per surface, never two at once (they contradict each other): on an existing product, none: review with `better-interface`, build from an approved design with `build-design`; a direction skill only when the owner asks for a new look. Use review skills such as `web-design-guidelines` or an accessibility audit for the finish. Load a skill for its method, not its rituals.
9. **Anti-slop sweep.** Generated interfaces share recognisable tells, and a client spots them at once. Run a deterministic detector if one is installed (for example `impeccable detect <url>`) on every page you changed, and fix what it reports rather than suppressing it. The usual tells: a default face seen everywhere (Inter, Geist, Space Grotesk and the like), a decorative grid or stripe background outside a real measuring surface, an italic accent word in a heading, a numbered "how it works in three steps" section, logo walls, status chips with a coloured dot, glow and gradient blobs, tinted or pastel squares behind icons (icon tiles), glossy 3D renders and floating spheres, a generated illustration in a page head, lines over 80 characters, and AI writing tells in the copy (em dashes, "seamless", "leverage"). Done when the detector reports no anti-pattern, or each remaining finding is named with its reason.
10. **Verify by measurement.** Serve the UI and run [scripts/ui-check.js](scripts/ui-check.js) in the browser console (or a browser tool's JavaScript runner): `await uiCheck({ pages: ['/'] })`. It sweeps 375, 768, 1024 and 1440 px in light and dark, and counts horizontal overflow, lines over 80 characters, buttons that stand out from their background by less than 3:1, text under WCAG AA contrast, and, in mobile emulation, targets under 44 px and inputs under 16 px. Then run [scripts/overflow-sweep.mjs](scripts/overflow-sweep.mjs) with Playwright on the running app: every width from 320 to 1440 px in 8 px steps, failing on any page-level overflow and naming the elements. Read the console for errors. In a project with continuous integration, run the sweep there and block the merge when it fails (the US Web Design System: "If it doesn't pass, we don't merge the code"). Done when every count is zero, or each remaining count is named with its reason.
11. **Look.** Tests pass on pages nobody has seen: a page can show "not found" with every test green. Have an agent that changes nothing review every changed page by eye at phone and desktop width (375 and 1280 px) and list what looks wrong, then fix. A screenshot baseline is accepted only after someone looked at it.
12. **Know the blind spots.** A zero is a floor, not a proof. The sweep skips placeholders, input values, `pre` text and disabled controls for contrast, treats semi-transparent backgrounds as absent, and measures no accessibility semantics. For those semantics (names, roles, regions, focus), run axe-core inside the served page: install it once (`npm install -g axe-core`), serve its folder (`python3 -m http.server 8765 --bind 127.0.0.1 --directory "$(npm root -g)/axe-core"`), add a script tag for `http://127.0.0.1:8765/axe.min.js` from the JavaScript runner, then `await axe.run()` and read `violations`. No WebDriver is needed. Then check by eye, and do a keyboard and screen-reader pass (labels, focus after an error, live regions).
13. **Fix in the shared layer.** For each defect: measure it (`getBoundingClientRect`, computed style), find the cause, fix it in the token or component CSS so every screen benefits, measure again. A fix is done when the measurement changes, not when the code looks right.
14. **One page first, then the rest.** On a redesign of many pages, take one representative page through steps 5 to 13 and have the owner approve it by eye before building the others. Then replicate one surface at a time, with the sweep and the look after each. Done when every surface has passed both.

Template: [assets/template.md](assets/template.md) for the verification report.

## Writing the document

- Numbers, not impressions: widths tested, counts from the last sweep, what stayed untested.
- When no browser could run, say so first, give the exact commands of steps 10 and 11 for someone to run, and say for each accessibility point (labels, focus, keyboard, targets, contrast) what the code does and what still needs checking.
- Plain words; name the screen and the element.

## Mistakes, and what to do instead

- Designing from memory of what the library looks like. Read the installed version's docs and grep the shipped CSS.
- The happy path only. Design all five states, with their copy.
- Checking four breakpoints. Sweep every width; bugs live between them.
- A green sweep presented as done. Look at the screenshots, do the keyboard pass, and say what was not tested (real devices, Safari, touch gestures).
- Fixing a defect on one screen. Fix the token or the component.
- Two direction skills loaded together. Pick one per surface.
- Many pages built in parallel before the system exists. Fix the system, approve one page, then replicate.
- Shipping what the anti-slop detector flags. Change the face or remove the device; suppress a finding only with a named reason.

## Ready for the next step when

- [ ] References collected; labels and brand colours named.
- [ ] Every class or component used is confirmed in the installed version.
- [ ] In an existing app, every control and container comes from its component library, and every added visual is the product's component or data.
- [ ] Every colour, radius, spacing and font comes from a token.
- [ ] Every screen has its loading, empty, error, partial and normal states.
- [ ] Labels, focus, keyboard, target size and contrast are checked on every screen.
- [ ] The anti-slop detector reports no anti-pattern on the changed pages, or each finding has its reason.
- [ ] `ui-check.js` and `overflow-sweep.mjs` report zero, or each count has its reason.
- [ ] Every changed page looked at by eye at phone and desktop width; untested areas named.
- [ ] The report says, for labels, visible focus, keyboard use, target sizes and contrast, what the code does.
- [ ] Keyboard and screen-reader pass done, or written "not done".
- [ ] Tried by at least one person with an access need (screen reader, magnifier, voice control), or written "not done" with the reason (GOV.UK Service Manual: automated tools never suffice alone).
- [ ] On a multi-page redesign, one page was approved before the others were built.

## Worked example

An admin dashboard rebuilt on a new major version of its UI library. Step 2 found that three button classes from the old version did not exist in the shipped CSS; they rendered as plain text. The first sweep reported 14 contrast failures (a branded grey at 3.9:1) and overflow at 352 to 368 px only, caused by a table header that a four-breakpoint check had missed. The grey token was darkened once, and the header got `min-width: 0`: the next sweep reported zero. Not tested: Safari on a real iPhone.

## Next step

Hand the screens over with `hand-off-to-human` (agents family) if it is installed, with the sweep numbers.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/craft-ui/](../../evals/craft-ui/).
