---
name: check-apple-toolchain
description: "Establish the Apple toolchain a project really uses before writing code, configuration or advice: read the installed Xcode, Swift and SDK versions from the machine, read that version's release notes, prefer the stable release over betas unless the task needs one, decide the architectures on purpose, and rank sources (installed SDK, Apple docs, Apple's own agent skills, WWDC sessions, project docs, memory last). Use when starting or configuring an Apple project, before writing versions into AGENTS.md, CI or Package.swift, when unsure whether an API is available, or when connecting a coding agent to Xcode."
license: MIT
---

# Check the Apple toolchain: the machine first, memory last

Apple's toolchain moves every few weeks, and a model's memory of it is always out of date. This skill reads the real state of the machine and the documentation for that exact version before anything is written down. The facts dated below were checked on 2026-11-28; the method does not depend on them.

## Inputs

- The machine or the CI image that will build the project.
- The project's targets (iOS, iPadOS, macOS, others) and the oldest OS it must support.

## Steps

1. **Read the installed versions**: `xcodebuild -version`, `swift --version`, `xcrun --show-sdk-version --sdk macosx` (or `iphoneos`), and `sw_vers` for the host. On CI, read them on the CI image, not on your laptop. Done when the versions are written down with where they were read.
2. **Read that version's release notes** on developer.apple.com, including the known issues. An API is available when the installed SDK's headers or interfaces declare it, whatever a blog post says.
3. **Stable unless the task needs a beta.** Production work uses the current stable Xcode. A beta is used only when the task requires it (a new device or an API only in the beta), and it is said so in the project's `AGENTS.md`.
4. **Decide the architectures on purpose.** Read what the project's build settings actually produce (`ARCHS`, or `lipo -archs` on a built binary). Ship an Intel slice only if the product has Intel users to serve, and write the decision down.
5. **Rank the sources** when they disagree:
   1. the installed SDK's headers and interfaces;
   2. Apple's developer documentation for that version;
   3. Apple's own agent skills shipped with Xcode, when available;
   4. Apple's WWDC sessions;
   5. the project's documentation;
   6. model memory, last.
   A claim about an Apple API that contradicts the first four is wrong until rechecked.
6. **Connect the coding agent to Xcode**, when the agent needs Xcode's tools: enable external agents in Xcode's settings, then use Apple's documented command, for example `claude mcp add --transport stdio xcode -- xcrun mcpbridge` or `codex mcp add xcode -- xcrun mcpbridge` (Apple, "Giving external agents access to Xcode").
7. **Write the baseline into the project**: versions, where they were read, the beta decision, the architecture decision, in `AGENTS.md` or the project's README, with the date.

Template: [assets/template.md](assets/template.md).

## Writing the document

- Name an Apple API, a version or a date only if you read it during this task, in the installed SDK or on Apple's site; otherwise write it as "to confirm in the installed SDK". Memory is not a source.
- Lead with the verdict and the changes, in a few lines; details after, only if they change a decision.
- Every version says where it was read (command or page) and when.
- No version copied from memory or from another project.
- Short: a few lines in `AGENTS.md` are enough.

## Mistakes, and what to do instead

- Hard-coding the version you remember. Read it from the machine.
- Reading "2027 releases" in Apple's docs as "not available yet". Apple names the release train that way; check the installed SDK instead.
- Moving production to a beta out of curiosity. Use a beta only when the task needs it, and say so.
- Universal binaries "just in case". Decide from the users you have.
- Trusting a blog post over the SDK headers. Rank the sources.

## Ready for the next step when

- [ ] Installed Xcode, Swift and SDK versions are written down with their source and date.
- [ ] The release notes of that version were read, known issues included.
- [ ] The beta decision and the architecture decision are written in the project.
- [ ] Any disputed API was checked against the installed SDK first.

## Facts as of November 2026 (re-read before relying on them)

- Xcode 27 ships Swift 6.4 and the SDKs for iOS 27 and macOS 27, and runs only on Apple silicon; Apple announced macOS 26 as the last release for Intel Macs. Release notes: https://developer.apple.com/documentation/xcode-release-notes/xcode-27-release-notes ; announcement: https://developer.apple.com/news/?id=k1mtkt1k
- Apple's docs call this generation the "2027 releases" although the systems shipped on 14 September 2026: https://developer.apple.com/swiftui/whats-new/
- Xcode's agent bridge and its documented commands: https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode
- Apple's agent skills can be exported with `xcrun agent skills export`: https://developer.apple.com/iphone-duo/prepare/
- Apple pages disagree on when Rosetta ends; do not state a date without reading the current page.

## Worked example (illustration)

A new macOS app. On the build machine: Xcode 27.2, Swift 6.4.2, macOS SDK 27.2 (read with the three commands, 2026-11-28). Release notes read, including two known issues in previews. No beta needed. The app has no existing Intel users, so it builds for Apple silicon only; the decision and the versions go into `AGENTS.md`. A teammate's claim that an API was "2027 only" was checked in the installed SDK's interface: it is there.

## Next step

Build, then prove the change with `verify-apple-change`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/check-apple-toolchain/](../../evals/check-apple-toolchain/).
