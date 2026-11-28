<!-- Illustration distilled from a real project (a platform for technical challenges, November 2026). Names, paths, versions and open findings are left out on purpose. -->

# Dependency record: repository floor

## Floor

| Setting | Value |
|---|---|
| minimumReleaseAge | 20160 (14 days) |
| trustPolicy | no-downgrade |
| allowBuilds | two build tools only |
| Refusal observed | in a scratch project with the same settings, adding a router library release published four days earlier failed with `ERR_PNPM_NO_MATURE_MATCHING_VERSION`; without a pinned version, pnpm chose the previous release |

## Advisories

| Advisory | Path | In the shipped build? | Reachable? | Decision |
|---|---|---|---|---|
| a moderate advisory in a glob library | build tooling (component docs generator) | no: the build output was searched, 0 files | no: patterns come from the project's own config | take the patched release once it passes the age floor |
| a moderate advisory in a pattern-matching library | a UI scaffolding CLI listed as a dependency only for its CSS file | no | no | same |

## Lessons

- `pnpm audit --prod` can list a package that never reaches the browser: search the build output before deciding.
- The refusal is the proof that the floor works; reading the setting is not.
