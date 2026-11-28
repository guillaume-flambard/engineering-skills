# Dependency record: <package>@<version>

Date: <YYYY-MM-DD> · Package manager: <pnpm x.y.z> · Requested by: <who, why>

## Floor (once per repository)

| Setting | Value (`pnpm config get`) |
|---|---|
| minimumReleaseAge | <minutes> |
| trustPolicy | <no-downgrade> |
| allowBuilds | <list> |
| Refusal observed | <date, version tried, error code> |

## The package

| Question | Answer |
|---|---|
| Needed, or a few lines of our own? | <...> |
| Maintainers, last release | <...> |
| Install scripts, git or URL dependencies | <...> |
| Provenance or trusted publisher on the latest version | <yes / no, how checked> |
| Transitive packages added (lockfile diff) | <count, names that surprised> |

## Advisories (`pnpm audit`, `pnpm audit --prod`)

| Advisory | Package and path | In the shipped build? | Reachable? | Decision | Look again on |
|---|---|---|---|---|---|
| <GHSA-...> | <...> | <yes / no, how checked> | <...> | <...> | <date> |
