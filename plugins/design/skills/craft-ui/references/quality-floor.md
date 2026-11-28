# Quality floor

Rules applied while building a web interface, and the gotchas that silently break a page. Most were hit and measured on real prototypes; the ones taken from a standard name it.

## System

- **Tokens first.** Colours, radii, spacing, fonts and motion durations are custom properties; components read only tokens. Dark mode redefines tokens, never components.
- **One colour, one meaning.** Action and selection in the brand colour, success green, "to do" orange used sparingly, error red. Every status is also written in words, never colour alone (WCAG 2.2, 1.4.1).
- **A prefix for your own classes** that collides with nothing in the UI library (a library may already use short prefixes such as `ms-` for margins).
- **Fix in the shared layer.** A defect seen on one screen is fixed in the token or component CSS, so every screen benefits.
- **Contrast on the render.** Library default greys and greens often fall under 4.5:1 once branded; measure the rendered colours (`scripts/ui-check.js` does) and darken the token (WCAG 2.2, 1.4.3).

## Five states per screen

Loading, empty, error, partial, normal.

- Loading: show nothing for the first fraction of a second, then a skeleton that matches the final layout, so fast responses never flash. Past about a second, show progress; past about ten seconds, an estimate of how long (Nielsen Norman Group, https://www.nngroup.com/articles/progress-indicators/).
- Empty: never blank; say what will appear here and give the action that fills it. Never show "no results" while data is still loading (Nielsen Norman Group, https://www.nngroup.com/articles/empty-state-interface-design/).
- Error: the cause in plain words next to its source, the user's input kept, a next step (Nielsen Norman Group, https://www.nngroup.com/articles/error-message-guidelines/).
- Busy buttons keep their width and show a spinner; toasts confirm actions that leave the screen unchanged.

## Motion and focus

- Interface moves short, about 100 to 300 ms, eased out; nothing eases in on entry.
- Under `prefers-reduced-motion`, stop movement but keep state feedback (opacity, colour, focus).
- Animate `transform` and `opacity`; animating `box-shadow` or layout properties drops frames.
- One visible focus ring for everything interactive, on `:focus-visible`, never covered by a sticky header or a banner (WCAG 2.2, 2.4.11).
- Hover effects inside `@media (hover: hover)`; touch devices get `:active` feedback instead.
- Between full page loads, no entrance animation: content that renders, vanishes and rises again reads as a flicker. Animate in-page changes only (filtering, a new row, a toast).

## Cascade and layout gotchas

- **Cascade layers:** an unlayered rule beats every layered rule. If the library declares its `:root` tokens outside a layer, your token overrides must be unlayered too. Component rules go in a layer so utilities still win.
- **Specificity collisions:** an element carrying two component classes takes the more specific rule. Measure the computed value before assuming your rule applies.
- **Child selectors:** `.legend span` also hits spans nested inside the item; use `.legend > span`.
- **Empty inline boxes:** an empty `inline-grid` or `inline-block` aligns on its bottom edge, so an icon-less cell sits higher than its neighbours. Set `vertical-align: middle`.
- **Uneven table columns:** columns size to their header text; give repeated data columns one fixed width.
- **Shared shell:** render the navigation and top bar before first paint. A shell injected by a deferred script appears after the content, on every page.
- **Placeholders:** show a neutral block for values still loading, not `...` that jumps into digits.
- **Long content:** `min-width: 0` on flex and grid children that hold text, `minmax(0, 1fr)` tracks, `overflow-wrap: anywhere` on user text. Test every list or card with a 120-character token and a long URL: demo strings never trigger the overflow.

## Responsive

- Size by input, not only width: under `@media (pointer: coarse)`, interactive targets of 44 px and inputs of 16 px (below 16 px, iOS Safari zooms into the field). The WCAG 2.2 AA floor is 24 by 24 px (2.5.8).
- Sweep every width, not four breakpoints: layout bugs live between them. `scripts/overflow-sweep.mjs` checks 320 to 1440 px in 8 px steps, plus a landscape phone and the 320 by 256 reflow floor (WCAG 2.2, 1.4.10).
- Avoid `100vw` and `100vh` on layout wrappers; prefer `overflow-x: clip` to `hidden` on wrappers.
- Data tables: stack rows into labelled cards on narrow screens, or keep scrolling with the first column sticky.
- `viewport-fit=cover` plus `env(safe-area-inset-*)` padding on fixed bars.
- Emulation is not a phone: a pass on a real device is its own check.
