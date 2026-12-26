# Reorganize

Start with the requested path or the relevant current changes. If neither
defines a boundary, ask which part of the project to inspect.

## Choose the change

- **Split or regroup.** For mixed responsibilities or oversized files, follow
  [file splitting](split-files.md). Keep descriptive names.
  Check [module organization](organization-model.md),
  [split criteria](split-heuristics.md), and [examples](examples.md).
- **Shorten names.** When the user asks for shorter paths, follow
  [path simplification](short-paths.md) and the
  [naming model](layout-model.md). Keep responsibilities intact.
- **Both.** Choose module boundaries first. Then simplify names within each
  group. Show one map from original paths to final paths. Avoid intermediate renames.

## Protect behavior

Inspect local conventions, public entry points, imports, tests, route names,
and paths referenced by configuration. Keep public paths and migrations
stable unless the user explicitly includes them.

Default to a read-only proposal. Explain why each move or rename helps.
Include paths that must stay unchanged and any collisions or ambiguous names.
Do not edit files until the user requests application.

When applying, preserve unrelated changes. Update references and verify
affected consumers with existing project checks. Report actual changes,
skipped moves, checks, and remaining risks.
