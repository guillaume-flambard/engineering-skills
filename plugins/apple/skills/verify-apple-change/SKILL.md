---
name: verify-apple-change
description: "Decide whether a change in an Apple codebase is really done and prove it: builds, tests in the right framework (Swift Testing for new unit tests, XCTest for UI and performance), App Intents tested out of process, AI features evaluated, previews and the running app checked across sizes, accessibility and localization done during the work, and no performance or energy claim without an Instruments measurement before and after. Use when finishing a task in a Swift or SwiftUI project, writing or migrating tests, testing App Intents, before claiming a speed-up, or when an app drains CPU, GPU or battery."
license: MIT
---

# Verify an Apple change: prove it, do not assume it

"It should compile" is not done. This skill is the proof layer for Swift and SwiftUI work: the right tests, the running app at several sizes, accessibility and localization as part of the change, and measurements behind any performance claim. Framework facts are dated and sourced at the end.

## Inputs

- The change and its acceptance criteria.
- The toolchain the project uses (see `check-apple-toolchain`).
- The devices and simulators the change must work on.

## Steps

1. **Build cleanly**, with no new warnings or dead code from the change. Do not silence concurrency warnings to get a build through.
2. **Test in the right framework.** New unit and integration tests in Swift Testing (`import Testing`), parameterized instead of copied. Keep existing XCTest suites and migrate them only when you touch them; a target can hold both, but do not mix the two APIs in one test. UI tests and performance tests stay in XCTest (Apple, XCTest documentation).
3. **App Intents, out of process.** When the change adds or alters App Intents that matter, test them with the AppIntentsTesting framework, which runs intents, entities and queries out of process the way Siri and Shortcuts do (Xcode 27 and later).
4. **AI features, evaluated.** A feature built on a language model gets evaluations in addition to tests: a dataset, metrics and a comparison between versions (Apple's Evaluations framework, Xcode 27 and later, or your own harness).
5. **Run it.** Check previews and the running app after any UI change, on a simulator and on a real device when behaviour can differ (input, performance, size). Resize: windows on macOS, size classes and split views on iPad, folding devices where they apply. Reason in available space (`ViewThatFits`, `Layout`, size classes), never in device models or `UIScreen.main.bounds`.
6. **Accessibility and localization, during the change**: VoiceOver labels, keyboard navigation and focus order, Dynamic Type, contrast, Reduce Motion and Reduce Transparency, target sizes; strings in String Catalogs, no sentences built from fragments, long strings and right-to-left checked when relevant.
7. **Performance and energy, measured.** Profile, find the cause, fix, then measure again before and after with Instruments: Time Profiler for CPU, the Swift Concurrency instrument for task scheduling and actor contention, System Trace for system interactions, the energy tools for battery. Check that the app returns to idle. A claim with no before-and-after measurement is not made.
8. **Concurrency and errors.** UI on the main actor, input-output and heavy work off it, shared mutable state behind an actor; errors handled with real types, not hidden behind `try?`.

Template: [assets/template.md](assets/template.md).

## Writing the document

- Name an Apple API, a version or a date only if you read it during this task, in the installed SDK or on Apple's site; otherwise write it as "to confirm in the installed SDK". Memory is not a source.
- Lead with the verdict and the changes, in a few lines; details after, only if they change a decision.
- Each item says what was run and its result, or "not checked".
- Performance claims carry both measurements and the tool used.
- Short: one line per check.

## Mistakes, and what to do instead

- Declaring done on a green build. Run the tests, the app and the sizes.
- Rewriting XCTest suites for fashion. Migrate when you touch them.
- An optimisation claimed because the code is shorter. Measure before and after.
- Layouts keyed on device models. Use available space.
- Accessibility left for later. Do it with the change.
- Hiding Apple API errors with `try?`. Handle them.

## Ready for the next step when

- [ ] It builds with no new warnings, and the relevant tests pass in the right framework.
- [ ] App Intents that matter were tested out of process; AI features were evaluated.
- [ ] The running app was checked at the sizes that apply, on a simulator and a device where behaviour can differ.
- [ ] Accessibility and localization were checked for the change.
- [ ] Every performance or energy claim has a before-and-after measurement.

## Worked example (illustration)

A SwiftUI list that scrolled badly after adding thumbnails. Time Profiler showed image decoding on the main actor on every scroll (before: frames dropped on a 500-item list). Decoding moved off the main actor with a small cache; after: no dropped frames on the same list, same device. New tests in Swift Testing, parameterized over three image sizes. Checked with Dynamic Type at the largest size and VoiceOver. Not checked: a device older than two generations.

## Sources (read on 2026-11-28)

- XCTest and Swift Testing guidance: https://developer.apple.com/documentation/xctest ; https://developer.apple.com/documentation/testing
- AppIntentsTesting: https://developer.apple.com/documentation/appintentstesting
- Evaluations: https://developer.apple.com/documentation/evaluations
- Swift Concurrency instrument and Device Hub: https://developer.apple.com/xcode/whats-new/

## Next step

Hand the change over with `hand-off-to-human` (agents family) if it is installed.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/verify-apple-change/](../../evals/verify-apple-change/).
