---
name: dependency-check
description: Decide whether a new or updated npm or pnpm dependency may enter the project, and set the package manager so a freshly hijacked release cannot get in. Use before `pnpm add`, `npm install <pkg>` or a version bump, when an advisory appears in `pnpm audit`, when setting up a JavaScript repository, or when asked about supply-chain security, lockfiles or provenance.
license: MIT
---

# Dependency check: what may enter the lockfile

Most npm attacks of 2025 and 2026 were new malicious versions of real packages, found and pulled within hours or days (chalk and debug, the Shai-Hulud worms, axios, TanStack). A release-age delay, script blocking and a trust policy stop that class before any audit knows about it. Audit catches the other class: known advisories.

## Inputs

- The decision log, `docs/decision-log.md`: read it first.
- The package and version wanted, and why.
- The package manager and its real version (`pnpm --version`), and `pnpm-workspace.yaml`.
- The lockfile.

## Steps

1. **Set the floor once per repository** (pnpm 11 or later). In `pnpm-workspace.yaml`: `minimumReleaseAge` in minutes (pnpm's own default is 1440, one day; a week or two is safer), `trustPolicy: no-downgrade` (off by default: refuses a release that lost the provenance or trusted publisher its earlier versions had), `allowBuilds` listing the few packages whose install scripts may run. Keep the defaults `blockExoticSubdeps` and `strictDepBuilds` on. Set `minimumReleaseAge` explicitly: only then is it strict, otherwise pnpm can fall back to a version that is too young. Done when `pnpm config get` prints each value.
2. **Prove the floor works.** In a scratch project with the same settings, add a version published a few days ago. pnpm must refuse with `ERR_PNPM_NO_MATURE_MATCHING_VERSION`. Done when the refusal is pasted in the record.
3. **Question the new package.** Is it needed, or is it ten lines? Who maintains it, how many, how recently? Does it have install scripts, git or URL dependencies? Was its latest version published with provenance (the provenance section on its npmjs.com page; `npm audit signatures` checks the installed tree)? Provenance proves where it was built, not that it is safe: TanStack's malicious versions came from its real CI. Done when each question has an answer in the record.
4. **Add it, then read the diff of the lockfile.** One package should bring the transitive packages you expect. A new install script fails the install until you add it to `allowBuilds` on purpose. Done when the lockfile diff is read and the commit message names the dependency and why.
5. **Audit and decide.** Run `pnpm audit` and `pnpm audit --prod`. For each advisory: is the vulnerable code in what ships (search the build output) or only in tooling? Is the attack reachable (who controls the input)? Prefer the patched release once it passes the age floor over an override. Done when every advisory has a decision and a date to look again.
6. **If a bad version ever entered the lockfile**: remove it, reinstall from a clean store, rotate every token the machine or CI held, and read the incident's advisory for what the payload touched.

Template: [assets/template.md](assets/template.md).

## Mistakes, and what to do instead

- Trusting `pnpm audit` alone. It only knows published advisories; a worm is caught by the age floor and the script policy.
- A misspelt setting. pnpm 12 warns on unknown keys; older versions silently ignore them. Check with `pnpm config get`.
- `dangerouslyAllowAllBuilds: true` to make an install pass. Add the one package to `allowBuilds` after reading its script.
- Exempting a package from the age floor "because it is popular". The 2025 and 2026 incidents hit the most popular packages.
- Regenerating the whole lockfile to fix one entry. Change one package and read the diff.

## Ready for the next step when

- [ ] `minimumReleaseAge`, `trustPolicy`, `allowBuilds` set and printed by `pnpm config get`.
- [ ] A refusal of a too-young version was observed.
- [ ] The new package was questioned: need, maintainers, scripts, provenance.
- [ ] The lockfile diff was read; the commit names the dependency and the reason.
- [ ] Every advisory has a decision: shipped or tooling, reachable or not, when to look again.
- [ ] The decision is logged. No new dependency is committed until every box is checked.

The same checks run before every push with the optional Git hooks (`hooks/git/`): a secret scan and `pnpm audit --audit-level high`.

## Worked example (anonymised, November 2026)

A front end on pnpm with `minimumReleaseAge: 20160` (14 days). Adding a router library release published four days earlier was refused with `ERR_PNPM_NO_MATURE_MATCHING_VERSION`; unpinned, pnpm chose the previous release. `pnpm audit` listed two moderate advisories, both reached through build tooling. A search of the production build found neither package, so the decision was to take the patched releases once they pass the floor. Full record: [examples/challenge-platform.md](examples/challenge-platform.md).

## Next step

Before merging, `security-review` reads the whole change.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/dependency-check/](../../evals/dependency-check/).
