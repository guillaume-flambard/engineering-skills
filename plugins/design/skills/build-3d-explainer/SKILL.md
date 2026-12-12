---
name: build-3d-explainer
description: "Build a scroll-driven 3D explainer page in one HTML file (Three.js and Motion, no build step): one idea per section, a short text on one side and a 3D scene on the other that shows the same idea and moves with the scroll, then verify every section at three widths before sending it. Use to explain a method, a project or a proposal with an animated visual page, or when asked for a \"3D page\", a \"visual explainer\" or an animated walkthrough."
license: MIT
---

# Build a 3D explainer: one idea per section, one scene that shows it

A page you read by scrolling: a short text per section on one side, a 3D scene on the other that shows the same idea and moves with the scroll. One HTML file, no build, that you can send or open in a meeting. The complete example is [examples/idea-to-release.html](examples/idea-to-release.html): read it before writing; it carries the whole architecture below.

## Inputs

- The question the page answers, and who will read it (they set the tone and the jargon).
- The sources for every fact: documents, notes, transcripts.
- What must stay out: prices, internal code names, real data, unless explicitly allowed.

## Steps

1. **Story first.** Write in one sentence the question the page answers, and for whom. Cut it into **4 to 7 sections**; a section is one idea and one state of the scene; more than 7 makes two pages. Every fact comes from a source; a fact without one leaves the page. Pick **one visual metaphor** for the whole page (files passing through gates, a cube that gets limits, layers of soil) built from Three.js geometry: no brand model, no logo, no 3D file to load. Done when the section list fits on one screen: title, key sentence and scene state for each.
2. **The file's five blocks, in this order.**
   1. **`STORY`**: every visible word, and only those, in one object at the top of the script (`brand`, `ui`, `labels`, `sections[]` with `id`, `scene`, `length` in vh, `title`, `paragraphs`). Another story means another `STORY` object and other scene presets.
   2. **Text rendering**: one function builds the sections from `STORY`. No text hard-coded in the HTML.
   3. **Scroll model**: each section owns a scroll range. Its action plays first (`a` from 0 to 1), then it hands over to the next scene (`w` from 0 to 1).
   4. **Scene presets**: pure functions `SCENES.name(a)` that return numbers (camera, positions, opacities). The handover interpolates two states. Nothing animates on its own: everything derives from the scroll.
   5. **Three.js scene**: reads the state and draws it. Procedural objects only.
   Pin library versions with an import map (`three@0.160.0`, `motion@11.11.13` in the example). The page needs the internet for those libraries: tell whoever receives it.
3. **What makes it good.**
   - Layout: text panel on one side, scene on the other; below 720 px the scene goes on top and the text below, and the text card stays in view while its section plays.
   - A fixed top bar over scrolling text always has a background.
   - **Framing follows the free space**: compute the camera's offset from the space actually free beside the text panel, on every resize, and make the camera follow the point of interest of each section. A fixed percentage tuned for one width cuts objects at another.
   - A calm palette: a light ground, tones tied to the subject, one accent colour used rarely.
   - **3D labels** are HTML projected onto objects: they stay inside the frame, never cover the text panel or another label, appear on a steep curve so two sets never show during a transition, and never sit on the path of a moving object.
   - Navigation: scroll, plus previous and next buttons and the arrow keys, stopping where something happens; the counter and the navigation give the same total. `?at=<section>` opens the page at a section (more reliable than a `#` anchor, which the browser overrides).
   - Text appearances have a timer as a safety net: a hidden tab slows animations and the text would stay invisible.
   - Accessibility: under `prefers-reduced-motion`, each section shows its final state with no interpolation; without WebGL the text stays complete, with a short message in the first section; buttons are reachable by keyboard, 44 px or more.
   - Writing: short sentences, one idea per sentence.
4. **Verify before sending.**
   1. Serve the folder locally (`python3 -m http.server 8765 --bind 127.0.0.1`) and open the page with the browser cache disabled.
   2. Console: zero errors.
   3. **Look at every section at 1440, 1024 and 390 px.** Open each one with `?at=<section>` and capture it (a headless browser such as Playwright gives reliable captures; an emulated, scrolled browser pane can return blank images). Check automatically that labels do not overlap each other, the text panel or the frame edge, and that nothing overflows; then look at a contact sheet of every view yourself: cut text, an object cut by an edge, an overlapping label, an empty scene.
   4. Reread every sentence against its source.
   Done when every view has been looked at and every defect fixed or named.

Template: [assets/template.md](assets/template.md) for planning the sections.

## Writing the document

- Plain words; the reader has not seen the project.
- One idea per section, two or three short sentences.
- Nothing confidential, nothing without a source.

## Mistakes, and what to do instead

- Text written straight into the HTML. Keep every word in `STORY`.
- Animations on timers. Derive every movement from the scroll.
- A camera offset tuned for one screen. Compute it from the free space on every resize.
- One screenshot per page at one width. Every section, three widths, looked at one by one.
- A loaded 3D model or a logo. Build the metaphor from simple geometry.

## Ready for the next step when

- [ ] The question, the reader and 4 to 7 sections are written, each with its scene state.
- [ ] Every fact has a source; nothing confidential remains.
- [ ] All visible text lives in `STORY`; every movement derives from the scroll.
- [ ] Every section was looked at in 1440, 1024 and 390 px captures, with no overlap, cut or overflow.
- [ ] Zero console errors; what was not checked (Safari, a real GPU, reduced motion) is named.

## Worked example

[examples/idea-to-release.html](examples/idea-to-release.html): four sections on how an idea becomes a release, with one metaphor (a cube that gets limits, passes a gate and joins a shelf). Its first checks caught three real defects: the canvas drawn at twice its size on a high-density screen, a gate seen edge-on that read as a plank, and a final shelf cut by the right edge at 1024 px. All three were fixed by the rules above (CSS size on the canvas, a diagonal camera, a camera that follows each section's point of interest), then the 12 views were captured again and looked at.

## Next step

Send the file with a note that it needs the internet for its two libraries.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/build-3d-explainer/](../../evals/build-3d-explainer/).
