# Agent Skills

[![Skills](https://img.shields.io/badge/skills-33-2563eb)](#skills)
[![Categories](https://img.shields.io/badge/categories-6-0891b2)](#categories)
[![README coverage](https://img.shields.io/badge/README%20coverage-33%2F33-16a34a)](#skills)
[![License](https://img.shields.io/github/license/zhijunio/skills)](LICENSE)

[English](README.md) · [简体中文](README.zh-CN.md)

[Categories](#categories) · [Quick start](#quick-start) · [Name changes](#migrate-older-skill-names) · [72 optional skills](optional/README.md)

The default catalog has 33 skills in 6 categories. Select a category to see its skills. Each skill links to a Chinese guide with examples.

## Categories

| Category | Count | Purpose | Folder |
| --- | ---: | --- | --- |
| [Agent workflows](#agent-workflow) | 9 | Planning, research, handoff, and agent collaboration. | [`agent-workflow`](skills/agent-workflow/) |
| [Code quality](#quality) | 4 | Review, debugging, verification, and refactoring. | [`quality`](skills/quality/) |
| [Backend](#backend) | 5 | Spring Boot, Testcontainers, AI SDK, MCP servers, and Zod. | [`backend`](skills/backend/) |
| [Frontend](#frontend) | 4 | React, Motion, Storybook, and Tailwind CSS. | [`frontend`](skills/frontend/) |
| [Developer tools](#tooling) | 7 | Bun, CI, browser tests, builds, dates, and dependency updates. | [`tooling`](skills/tooling/) |
| [Design and content](#design-content) | 4 | UI design, image generation, copywriting, and visual analysis. | [`design-content`](skills/design-content/) |

## Quick start

Run these commands from the repository root. The first lists default skills. Replace `loop` with the skill you want to install.

```bash
bunx skills add . --list
bunx skills add . --skill loop
```

[Use scenarios](#use-scenarios) · [More installation options](#install-with-skillssh)

## Use scenarios

Run these commands with Bun from this checkout. [Scenarios](scenarios.yaml) select candidate skills. Resolution lists paths without loading every instruction.

```sh
bun run resolve auto --project ../my-app
bun run resolve auto review --project ../my-app
bun run resolve spring-boot-4 debug
bun run resolve skill:debug
bun run resolve skill:redis
bun run activate frontend --project ../my-app
bun run restore --project ../my-app
bun run import
bun run check
bun run sync architect
bun run doctor
```

- `auto` checks only the target module. Unknown stacks and plain Java projects return no skills by default. With no matches, `activate` stops before changing links.
- Append a task to the stack. For example, `spring-boot-4 review` returns `spring-boot` and `code-review`. Use `research`, `brainstorm`, or `technical-design` alone for a single skill.
- React projects prefer `react`. Append `frontend` for page design. Use `prototype` alone for a standalone prototype. Check each module separately or use `fullstack` for UI, technical design, and browser tests.
- `resolve` searches both catalogs. Use the same skill and scenario names after a move.
- `backend` and `database` group TypeScript skills. Select individual skills as needed, such as `skill:redis`.
- `import`, `sync`, `activate`, and `restore` preview changes by default. Append `--apply` to make changes.
- Use `resolve` for a single task. `activate` replaces the full set of managed links in the project's `.agents/skills/`. Preview `selected` and `changes` first. The script removes managed links outside the selection. `restore` removes all managed links. Start a new session after changes.
- `import` reads `~/.agents/skills/` and its install records. It stores copies under `.library/skills/` and sources in `.library/registry.json`. Use `external:design` to select an imported namesake.
- `check` contacts GitHub. `sync` updates only unchanged upstream copies. Omit the name to check all sources. Previous versions go to `.library/history/`.
- Edit local skills in place. App-managed skills stay with their owner. Run `bun run validate` for catalog and document checks. Use `bun run doctor` to check local scenarios.

### Back up and recover imported skills

Preview with `bun run backup`, then run `bun run backup --apply`. Copy the entire directory shown in `path` to private storage. Git ignores `.library/history/`.

- `manifest.json` records known sources, versions, sync baselines, and checksums. The backup groups upstream copies under `upstream/` and forks or local edits under `protected/`.
- The backup excludes app-managed skills, project links, and old versions. Back up your own repositories and Brain notes separately.
- In a new checkout, run `bun run recover /path/to/backup` to verify a trusted backup offline. Append `--apply` to recover. Recovery stops if `.library/registry.json` or `.library/skills/` exists.
- Run `bun run doctor` after recovery. Use `import` to register local app skills as needed. The `restore` command only removes links.

## Skills

### agent-workflow

| Skill | Purpose |
| --- | --- |
| [`agents-md`](skills/agent-workflow/agents-md/README.md) | Create, review, or enforce AGENTS.md with commands, boundaries, required ASD-STE100 communication, and E2E/integration-first testing rules. |
| [`brainstorm`](skills/agent-workflow/brainstorm/README.md) | Explore ideas, compare options, critique a draft on request, run interviews, or host a roundtable. |
| [`git-ship`](skills/agent-workflow/git-ship/README.md) | Draft a commit message, commit locally, or complete the requested push, PR, and merge steps. Invoke explicitly. |
| [`handoff`](skills/agent-workflow/handoff/README.md) | Produce or consume agent-to-agent handoff context so another session can resume work. |
| [`research`](skills/agent-workflow/research/README.md) | Check facts, run deep research, trace code history, and update reports. |
| [`self-improve`](skills/agent-workflow/self-improve/README.md) | One-time setup: AGENTS.md rules, permanent Bun scripts, runbooks (in the agent docs site when the repo has one, else `runbooks/`), and a bounded quality pass. |
| [`subagents`](skills/agent-workflow/subagents/README.md) | Split harder work into safe disjoint lanes and coordinate subagent results. |
| [`technical-design`](skills/agent-workflow/technical-design/README.md) | Design or challenge architecture, APIs, data models, migrations, and validation plans before implementation. |
| [`ultraplan`](skills/agent-workflow/ultraplan/README.md) | Plan in chat, draft a PR description before coding, or save a phased plan on request. |

[Back to categories](#categories)

### quality

| Skill | Purpose |
| --- | --- |
| [`code-review`](skills/quality/code-review/README.md) | Review changes, assess regression risk and test value, verify results, or request deep or independent checks. |
| [`debug`](skills/quality/debug/README.md) | Root-cause debugging workflow: reproduce, minimize, rank hypotheses, prove the cause, fix at the root, add a regression check, and hunt sibling bugs. |
| [`loop`](skills/quality/loop/README.md) | Repeat implementation and fixes, or improve a draft against measurable criteria. |
| [`unsmell`](skills/quality/unsmell/README.md) | Clean up code, untangle imports, plan file moves, or audit and retire legacy paths on request. |

[Back to categories](#categories)

### backend

| Skill | Purpose |
| --- | --- |
| [`ai-sdk`](skills/backend/ai-sdk/README.md) | Vercel AI SDK 7 TypeScript: Core, UI, agents, harnesses, tool search, batches, evaluation, Gateway, multimodal, and v5–v7 migrations. |
| [`mcp-server`](skills/backend/mcp-server/README.md) | TypeScript MCP servers with the official SDK v2 (spec 2026-07-28): tools, auth, transports, Bun, Workers, testing, and v1 migration. |
| [`spring-boot`](skills/backend/spring-boot/README.md) | Build, debug, and migrate Spring Boot 4 applications on Java 21 or later. |
| [`testcontainers`](skills/backend/testcontainers/README.md) | Build, review, debug, configure, or plan Testcontainers integration tests with real Docker dependencies. |
| [`zod`](skills/backend/zod/README.md) | Build, review, debug, migrate, or plan Zod 4.6 validation and schema code. |

[Back to categories](#categories)

### frontend

| Skill | Purpose |
| --- | --- |
| [`motion`](skills/frontend/motion/README.md) | Motion for React (motion@13.5): components, AnimatePresence, layout, gestures, scroll, free AnimateView, plus product UI motion a11y and performance. |
| [`react`](skills/frontend/react/README.md) | Build, debug, migrate, or review React 19.3 apps, including component boundaries and state ownership. |
| [`storybook`](skills/frontend/storybook/README.md) | Build, review, debug, configure, migrate, or plan Storybook 10.6 UI workshops, including addon-mcp agent tooling. |
| [`tailwind`](skills/frontend/tailwind/README.md) | Build, review, debug, configure, or migrate Tailwind CSS v4.3 projects (Vite/PostCSS/CLI/webpack/Turbopack). |

[Back to categories](#categories)

### tooling

| Skill | Purpose |
| --- | --- |
| [`bun`](skills/tooling/bun/README.md) | Bun 1.4 runtime, package manager, test runner, bundler, bunfig, and Node compat. |
| [`date-fns`](skills/tooling/date-fns/README.md) | date-fns v4 date/time math with `@date-fns/tz` and `@date-fns/utc`. |
| [`github-actions`](skills/tooling/github-actions/README.md) | GitHub Actions CI/CD for Bun, TypeScript, and Turborepo: workflow templates, caching, quality gates, OIDC, SHA pinning, and releases. |
| [`playwright`](skills/tooling/playwright/README.md) | Build, review, debug, configure, or plan Playwright 1.63 E2E tests and browser automation. |
| [`upgrade-deps`](skills/tooling/upgrade-deps/README.md) | Safely upgrade JS/TS dependencies in verified groups: baseline gates, security first, one major per commit, release-age and supply-chain checks, rollback. |
| [`vite`](skills/tooling/vite/README.md) | Vite 8.3 tooling: config, Rolldown/Oxc builds, plugins, SSR, and v7→v8 migration. |
| [`vitest`](skills/tooling/vitest/README.md) | Use Vitest 5 for mocks, coverage, browser tests, and migrations. Plan test architecture on request. |

[Back to categories](#categories)

### design-content

| Skill | Purpose |
| --- | --- |
| [`codex-image-gen`](skills/design-content/codex-image-gen/README.md) | Generate or edit images, including transparent-background PNGs and background removal, through the Codex CLI built-in image tool always on gpt-6-luna (no API key). |
| [`copywriting`](skills/design-content/copywriting/README.md) | Simple visitor copy for sites, apps, and docs. STE for technical text. Bans jargon and model words. |
| [`design`](skills/design-content/design/README.md) | Style shadcn/ui sites, review usability, compare designs, or improve interactions in an existing design system. |
| [`learn-ui`](skills/design-content/learn-ui/README.md) | Study a reference UI or measure motion frame by frame, including timing and easing. |

[Back to categories](#categories)

## Migrate older skill names

Use the current names in prompts and `--skill` arguments. The old names have no aliases.
If you installed an old skill, install the replacement and update saved prompts.
For review and fixes, explicitly request both. Review alone leaves files unchanged.

Skills moved to `optional/` keep their names. Install them with `bunx skills add ./optional --skill <name>`. Update direct paths and local links from `skills/<category>/<name>` to `optional/<category>/<name>`.

<details>
<summary>Show 33 renamed or merged skills and 3 retired entries</summary>

| Old name | Install with `--skill` | Example prompt |
| --- | --- | --- |
| forge-idea | `brainstorm` | `$brainstorm Test the assumptions behind this proposal.` |
| grilling | `brainstorm` | `$brainstorm Interview me about the decisions. Recommend one answer per question.` |
| deep-recon | `research` | `$research Run deep research and verify the evidence.` |
| supa-review | `code-review` | `$code-review Run a deep review of this diff.` |
| fresh-eyes | `code-review` | `$code-review Get an independent review of this diff.` |
| deduplicate | `unsmell` | `$unsmell Consolidate duplicated rules only.` |
| untangle | `unsmell` | `$unsmell Untangle the dependency graph.` |
| simplify-layout | `unsmell` | `$unsmell Propose shorter file and folder names.` |
| create-durable-plan | `ultraplan` | `$ultraplan Save a durable plan pack under plans/.` |
| party-mode | `brainstorm` | `$brainstorm Host a roundtable on this proposal.` |
| what-would-break | `code-review` | `$code-review Check what this change could break.` |
| are-you-sure | `technical-design` | `$technical-design Challenge this API design before implementation.` |
| iterate | `loop` | `$loop Improve this draft in up to three rounds.` |
| git-commit | `git-ship` | `$git-ship Confirm the staged changes and commit locally only.` |
| setup-project-md | `setup-product-docs` | `$setup-product-docs Create PROJECT.md from the repository and my brief.` |
| setup-icp-md | `setup-product-docs` | `$setup-product-docs Draft ICP.md for our primary customer.` |
| setup-competitors-md | `setup-product-docs` | `$setup-product-docs Compare alternatives in COMPETITORS.md.` |
| setup-copywriting-md | `setup-product-docs` | `$setup-product-docs Document our voice in COPYWRITING.md.` |
| enforce-mantine-hooks | `mantine-hooks` | `$mantine-hooks Audit custom hooks for safe replacements.` |
| learn-motion | `learn-ui` | `$learn-ui Measure this transition frame by frame.` |
| explain-like-pr | `ultraplan` | `$ultraplan Draft the PR description before coding.` |
| react-boundaries | `react` | `$react Review component boundaries and state ownership.` |
| elysia-architecture | `elysia` | `$elysia Review the Elysia module architecture.` |
| vitest-architecture | `vitest` | `$vitest Plan the Vitest test architecture.` |
| turborepo-architecture | `turborepo` | `$turborepo Review the workspace architecture and package boundaries.` |
| tanstack-start-architecture | `tanstack-start` | `$tanstack-start Review route and module architecture.` |
| reorganize | `unsmell` | `$unsmell Propose a file map for this module.` |
| design-engineer | `design` | `$design Compare ways to improve this checkout flow.` |
| draft-critique | `brainstorm` | `$brainstorm Critique this draft and propose numbered revisions.` |
| kill-legacy | `unsmell` | `$unsmell Audit legacy fallbacks and report their remaining callers.` |
| high-signal-tests | `code-review` | `$code-review Audit unit test value without deleting tests.` |
| prove-it | `code-review` | `$code-review Verify this fix and show the evidence.` |
| zhijun-spring-boot | `spring-boot` | `$spring-boot Check input validation for the order API.` |

These three entries have no replacement skill. Remove their names from install lists and saved prompts.

- `grok` — choose the model in your editor settings.
- `plain-language` — this repository keeps its writing rules in `AGENTS.md`.
- `improve-prompt` — ask for a prompt rewrite directly in chat.

For a message draft alone, use `$git-ship Draft a message only.` Local commits stop before any push.

</details>

## Install With skills.sh

The [skills.sh](https://www.skills.sh/) CLI can install skills from GitHub repos, URLs, or local paths.

From this checkout:

```bash
bunx skills add .
```

Install skills directly from the GitHub repo:

```bash
# List default skills without installing
bunx skills add zhijunio/skills --list

# Install one skill
bunx skills add zhijunio/skills --skill loop

# Install multiple skills
bunx skills add zhijunio/skills --skill loop --skill ultraplan

# Install all skills in the default catalog
bunx skills add zhijunio/skills --skill '*'
```

Useful options:

- `-g, --global`: install globally instead of into the current project.
- `-a, --agent <name>`: install for a specific agent, such as `codex` or `claude-code`.
- `--copy`: copy files instead of symlinking them.
- `-y, --yes`: skip prompts.
- `--all`: install every skill from the selected source for all supported agents without prompts.

Example:

```bash
bunx skills add zhijunio/skills --skill motion -a codex -g
```

## Skill Conventions

- Skill folder names are lowercase with hyphens.
- Use `name` and `description` in `SKILL.md` frontmatter. Keep `description` within 1,024 characters.
- State what the skill does and when to use it. Keep detailed API lists in the body or references.
- Use architecture guides only when the user requests architecture work.
- Long or detailed guidance goes in `references/` and is linked from `SKILL.md`.
- Scripts and assets are included only when the skill actually uses them.
- Prefer `bun` / `bunx` in command examples over `npm` / `npx`.
- Every skill folder includes a Chinese README.
- Skills stay isolated: no mentions of or dependencies on other skills inside a skill folder.

## License

[MIT](LICENSE)


## Reference sources

Some skills are based on or adapted from the following open-source projects. The scope differs by skill. Each adapted skill keeps its source and license details in its own `SKILL.md` or `LICENSE` file when applicable.

| Source | How this repository uses it |
| --- | --- |
| [DobroslavRadosavljevic/skills](https://github.com/DobroslavRadosavljevic/skills) | Skill packaging, catalog structure, and general agent workflow patterns. |
| [aileron-tech/design-doc](https://github.com/aileron-tech/design-doc) | The `technical-design` skill's design, review, and validation workflow. |
| [bmad-code-org/bmad-method](https://github.com/bmad-code-org/bmad-method) | Product discovery and idea pressure-testing patterns used by selected workflow skills. |
| [mattpocock/skills](https://github.com/mattpocock/skills) | The decision interview in `brainstorm`. |
| [piomin/claude-ai-spring-boot](https://github.com/piomin/claude-ai-spring-boot) | Parts of `spring-boot`. See the [license notice](skills/backend/spring-boot/LICENSE). |
