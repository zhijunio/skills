# Agent Skills

[![Skills](https://img.shields.io/badge/skills-111-2563eb)](#skills)
[![Categories](https://img.shields.io/badge/categories-10-0891b2)](#categories)
[![README coverage](https://img.shields.io/badge/README%20coverage-111%2F111-16a34a)](#skills)
[![License](https://img.shields.io/github/license/zhijunio/skills)](LICENSE)

[English](README.md) | [简体中文](README.zh-CN.md)

This is a collection of agent skills organized by category. English is the default documentation language. Each skill includes a Chinese README that explains its purpose, use cases, how to use it, and examples.

The repository contains 111 skills in 10 categories. Each skill lives under `skills/<category>/<skill-name>/` and uses `SKILL.md` as its entrypoint.


## Quick start

List the available skills:

```bash
bunx skills add . --list
```

Install one skill:

```bash
bunx skills add . --skill <skill-name>
```

Open `skills/<category>/<skill-name>/README.md` to understand what a skill does and see example prompts. Open `SKILL.md` for the full agent instructions.

## Categories

| Category | Focus |
| --- | --- |
| `agent-workflow` | Planning, research, handoff, prompts, and agent collaboration. |
| `quality` | Debugging, review, testing, refactoring, and maintainability. |
| `frontend` | React, UI components, styling, state, accessibility, and interaction. |
| `tanstack` | TanStack Start, Router, Query, DB, Form, Table, and related tools. |
| `backend` | APIs, auth, databases, queues, infrastructure, observability, and schemas. |
| `tooling` | Runtimes, bundlers, linting, formatting, CI, testing, and dependency tools. |
| `web-data` | Crawling, HTTP, feeds, URL parsing, SEO, and web metadata. |
| `ai-media` | AI SDKs, image, audio, video, games, 3D, and visualization. |
| `design-content` | Design systems, UI study, motion, copywriting, and language quality. |
| `product` | Documentation sites, project setup, ICP, competitors, and commerce. |

## Skills

| Skill | Purpose |
| --- | --- |
| `agents-md` | Create, review, or enforce AGENTS.md with commands, boundaries, required ASD-STE100 communication, and E2E/integration-first testing rules. |
| `ai-sdk` | Vercel AI SDK 7 TypeScript: Core, UI, agents, harnesses, tool search, batches, evaluation, Gateway, multimodal, and v5–v7 migrations. |
| `base-ui` | Build, review, migrate, or debug React UIs with Base UI 1.8 primitives. |
| `better-auth` | TypeScript auth with better-auth 1.7 (≥1.7.7 security baseline), official plugins, adapters, and security. |
| `blume` | Blume 2.2 Markdown-first docs sites on Astro: config, MDX, navigation, search, llms.txt/MCP, API references, i18n, CLI, deploy, v1→v2 upgrade, and migration. |
| `brainstorm` | Explore ideas, test assumptions, compare options, run a decision interview, or host a roundtable. |
| `bullmq` | Build, review, debug, operate, or migrate BullMQ 6 Redis/Postgres job queues. |
| `bun` | Bun 1.4 runtime, package manager, test runner, bundler, bunfig, and Node compat. |
| `clickhouse` | ClickHouse OLAP from TypeScript: @clickhouse/client, MergeTree, ingest, and Cloud. |
| `clone-to-temp` | Manual-only: fetch repos and datasets into ignored `.temp/` for read-only inspection (never run or install). |
| `code-review` | Review changes or repositories, assess regression risks, and request deep or independent checks. |
| `codex-image-gen` | Generate or edit images, including transparent-background PNGs and background removal, through the Codex CLI built-in image tool always on gpt-6-luna (no API key). |
| `compound-ui` | Build or refactor React UI into shadcn-style compound components. |
| `copywriting` | Simple visitor copy for sites, apps, and docs. STE for technical text. Bans jargon and model words. |
| `crawlee` | Build, scale, and deploy Crawlee 3.18 scrapers: crawler choice, routers, storage, sessions, proxies, anti-blocking, Docker, Apify, and v4 migration. |
| `d3` | D3.js visualizations: scales, shapes, selections, layouts, geo, and React interop. |
| `data-for-seo` | Enforce the DataForSEO MCP for SEO data: rankings, keywords, SERPs, competitors, backlinks, and AI search, with cost checks and large-response scripts. |
| `date-fns` | date-fns v4 date/time math with `@date-fns/tz` and `@date-fns/utc`. |
| `debug` | Root-cause debugging workflow: reproduce, minimize, rank hypotheses, prove the cause, fix at the root, add a regression check, and hunt sibling bugs. |
| `decimal-js` | decimal.js v10 arbitrary-precision math, money patterns, and rounding. |
| `design` | Style shadcn/ui sites, review usability, compare designs, or improve interactions in an existing design system. |
| `drizzle-orm` | Drizzle ORM 1.0 RC (not 0.x): schema, RQBv2, kit, seed, validators, and Effect drivers. |
| `draft-critique` | Explicitly invoke `$draft-critique` to challenge a draft, design, plan, or decision and propose specific revisions. |
| `effect` | Enforce consistent Effect 4.x (stable LTS) application code, thin framework adapters, RC→4.0 migration, and a complete module and package index. |
| `elevenlabs` | Every ElevenLabs product: TTS (Eleven v4), dialogue, Scribe STT, voices, music, SFX, dubbing, Speech Engine, ElevenAgents, SDKs, CLI, MCP. |
| `elysia` | Build, test, and deploy Elysia 1.4 apps, plan 2 beta migrations, or review module architecture. |
| `evlog` | Build, review, debug, configure, or migrate evlog 2.29 wide-event TypeScript logging (CLI map, drains, AI/eve, telemetry). |
| `feedsmith` | Feedsmith 3.0.x RSS/Atom/RDF/JSON Feed/OPML parse and generate for TypeScript. |
| `fxembed` | Read public X/Twitter and Bluesky posts, threads, media, and profiles as JSON with the free FxEmbed API v2 (no key). |
| `github-actions` | GitHub Actions CI/CD for Bun, TypeScript, and Turborepo: workflow templates, caching, quality gates, OIDC, SHA pinning, and releases. |
| `git-ship` | Draft a commit message, commit locally, or complete the requested push, PR, and merge steps. Invoke explicitly. |
| `grok` | Cursor IDE only: always-on lock to Grok 4.7 (`cursor-grok-4.7-*`, any reasoning effort). Skip in Codex. |
| `handoff` | Produce or consume agent-to-agent handoff context so another session can resume work. |
| `heyapi` | Hey API (`@hey-api/openapi-ts`): OpenAPI → TypeScript SDKs, validators, Query plugins. |
| `high-signal-tests` | Prune low-signal unit tests; prefer existing E2E and integration setups (never add new ones), E2E artifacts, failure modes first. |
| `hugeicons` | Hugeicons with `@hugeicons/react` and the free and Pro icon packs: finding and checking names, rendering, a11y, Pro registry auth and install errors, all framework renderers, the hosted MCP server, and Lucide or old-package migration. |
| `impit` | Apify Impit: browser-impersonating HTTP (TLS/HTTP fingerprints) for Node, Python, Rust. |
| `improve-prompt` | Rewrite rough requests into clear, proportional, actionable prompts without doing the work. |
| `intlayer` | Build, review, configure, or debug Intlayer 9.6 i18n in TanStack Start React apps. |
| `ipaddr-js` | ipaddr.js v2 IPv4/IPv6 parsing, CIDR matching, range classification, SSRF guards, and proxy allowlists. |
| `is-bot` | Detect self-identifying crawlers/spiders from User-Agent with isbot v5 (`isBot`, custom lists). |
| `jsdoc` | Purposeful JSDoc for complex or non-obvious TypeScript; no type-echo or narration. |
| `kafka` | Apache Kafka from TypeScript: prefer @platformatic/kafka 2.13 (cooperative-sticky, KIP-848), topics, and delivery semantics. |
| `kill-legacy` | Remove legacy, deprecated, compatibility-shim, and fallback code paths. |
| `knip` | Enforce a proper Knip 6.40 setup: minimal config, zero hints, production/strict runs, CI gate, triage, safe auto-fix, and v5 migration. |
| `learn-ui` | Study a reference UI or measure motion frame by frame, including timing and easing. |
| `legend-state` | Build, review, migrate, and debug Legend-State v3 observable, React, persistence, and sync systems. |
| `loop` | Repeat implementation and fixes, or improve a draft against measurable criteria. |
| `mantine-hooks` | Use `@mantine/hooks` in React and audit or replace custom equivalents. |
| `mcp-server` | TypeScript MCP servers with the official SDK v2 (spec 2026-07-28): tools, auth, transports, Bun, Workers, testing, and v1 migration. |
| `mediabunny` | Mediabunny 1.61 media toolkit: read, write, convert, record, and HLS in browser and server, plus all `@mediabunny/*` extensions. |
| `mobbin` | Enforce Mobbin MCP for real shipped-app UI/UX inspiration before designing. |
| `motion` | Motion for React (motion@13.5): components, AnimatePresence, layout, gestures, scroll, free AnimateView, plus product UI motion a11y and performance. |
| `nitro` | Nitro v3 servers (3.0.260903-beta): file routes, route rules, Vite plugin, ocache/storage, and deploy-anywhere presets. |
| `oxfmt` | Full Oxfmt 0.71 usage guide plus setup, Prettier migration, and CI formatting. |
| `oxlint` | Full Oxlint 1.86 usage guide plus setup, rules/plugins, type-aware lint, Vite+ lint, and ESLint migration. |
| `paper` | Design in Paper via MCP, sync components and tokens, edit images and shaders, and export assets or code. |
| `permix` | Type-safe Permix 4.3 permissions: setup/check, SSR, React/Next/Nest, and server middleware. |
| `phaser` | Phaser 4.2 HTML5 games: scenes, Arcade/Matter, tilemaps, filters, lighting, framework embedding, Spine/rex/Box2D add-ons, performance, and v3-to-v4 migration. |
| `plain-language` | Always-on ASD-STE100 hard prose (short, active, one word per idea) plus readable naming. |
| `playwright` | Build, review, debug, configure, or plan Playwright 1.63 E2E tests and browser automation. |
| `polar` | Polar.sh merchant-of-record billing with SDK 1.0: checkout, customers, subscriptions, benefits, usage billing, webhooks, and the Better Auth plugin. |
| `postgres` | PostgreSQL 18 schema design, indexing, EXPLAIN, locking, zero-downtime migrations, pooling, RLS, and ops from TypeScript (postgres.js, pg, Bun.SQL). |
| `prove-it` | Evidence gate: no "done" or "fixed" claim without real proof (output, failing-then-passing test, screenshot). |
| `react` | Build, debug, migrate, or review React 19.3 apps, including component boundaries and state ownership. |
| `react-aria` | React Aria Components 1.22, `react-aria` hooks, `react-stately`, and `@internationalized/*`: all components, styling, forms, collections, drag and drop, i18n, SSR, and testing. |
| `react-email` | React Email 6.11 templates: components, Tailwind styling, CLI preview/export, render, sending, and the editor 1.7. |
| `react-scan` | React Scan 0.5.7 render debugging: dev-only setup per framework, reading outlines/inspector/slowdowns, a verified headless Playwright render probe, paste-in page probes for remounts, layout jumps, and long frames, cause-to-fix catalog, and before/after proof. |
| `redis` | Redis 8 and Valkey 9 from TypeScript: client choice, caching, rate limits, locks, streams, Lua/Functions, memory, HA, and security. |
| `remotion` | Remotion 4.0.532 programmatic React video: compositions, animation, media, captions, effects, Studio, Player, SSR/Lambda/web rendering, and v5 readiness. |
| `research` | Check facts, run deep research, trace code history, and update reports. |
| `schema-dts` | Type-safe Schema.org JSON-LD with Google schema-dts v2 (WithContext, Graph, Leaf types, gen 2.0.1). |
| `self-improve` | One-time setup: AGENTS.md rules, permanent Bun scripts, runbooks (in the agent docs site when the repo has one, else `runbooks/`), and a bounded quality pass. |
| `sentry` | Sentry JS SDK 11 for TS/JS: errors, span streaming, replay, logs, metrics, source maps, framework packages, and v10→v11 migration. |
| `seo` | Complete SEO playbook: crawl/index, on-page, copywriting, linking, research, schema, GEO, i18n, local, ecommerce, audits. |
| `setup-codebase-docs` | One-time setup of private Blume human and agent docs apps, hand-written from code, with all docs and runbooks moved in and AGENTS.md rules that keep them current. |
| `setup-product-docs` | Create selected root documents for project context, customer profiles, competitors, or writing rules. |
| `storybook` | Build, review, debug, configure, migrate, or plan Storybook 10.6 UI workshops, including addon-mcp agent tooling. |
| `stripe` | Stripe payments and billing with stripe-node 23: Checkout, webhooks, subscriptions, usage, entitlements, Connect, API-version migration, and go-live. |
| `stylex` | Configure StyleX, build typed components and themes, migrate styles, and diagnose missing production CSS. |
| `subagents` | Split harder work into safe disjoint lanes and coordinate subagent results. |
| `t3-env` | Type-safe env vars with T3 Env: createEnv, server/client split, Standard Schema, presets. |
| `tailwind` | Build, review, debug, configure, or migrate Tailwind CSS v4.3 projects (Vite/PostCSS/CLI/webpack/Turbopack). |
| `tailwind-variants` | Build, review, debug, migrate, or plan Tailwind Variants class recipes. |
| `takumi` | JSX/HTML to OG images & animations with takumi-js 2.14 (no headless browser). |
| `tanstack-charts` | Build, review, debug, migrate, or plan TanStack Charts Alpha visualizations. |
| `tanstack-db` | Build, review, debug, migrate, or plan TanStack DB 0.12 beta collections, live queries, optimistic mutations, and Query-to-DB migration. |
| `tanstack-form` | Build, review, debug, migrate, or plan TanStack Form React forms. |
| `tanstack-hotkeys` | Build, review, debug, migrate, or plan TanStack Hotkeys shortcut systems. |
| `tanstack-query` | Build, review, debug, migrate, or plan TanStack Query server-state code. |
| `tanstack-router` | Build, review, debug, configure, migrate, or plan TanStack Router apps. |
| `tanstack-start` | Build, review, debug, or migrate TanStack Start apps. Review route and module architecture on request. |
| `tanstack-store` | Build, review, debug, migrate, or plan TanStack Store state management. |
| `tanstack-table` | Build, review, debug, migrate, or plan TanStack Table React tables. |
| `tanstack-virtual` | TanStack Virtual 3 lists, grids, tables, and chat feeds in React: dynamic heights, window scroll, sticky items, infinite load, and testing. |
| `technical-design` | Design or challenge architecture, APIs, data models, migrations, and validation plans before implementation. |
| `testcontainers` | Build, review, debug, configure, or plan Testcontainers integration tests with real Docker dependencies. |
| `threejs` | Three.js r186 3D graphics: scene/render loop, PBR materials, glTF loaders, WebGPURenderer and TSL, post-processing, performance, R3F/drei ecosystem, and r17x to r186 migration. |
| `tldts` | tldts v7 hostname, registrable domain, subdomain, and public suffix parsing with the bundled Public Suffix List. |
| `tsdown` | tsdown 0.23 Rolldown library bundler: config, dts generators, exports, deps, watch/unbundle, 0.22→0.23 upgrade, and tsup migration. |
| `turborepo` | Configure Turborepo 2.11 tasks, caching, filters, Docker, and CI. Review workspace architecture on request. |
| `ua-parser` | UAParser.js v2 User-Agent detection: OSS AGPL, PRO packages, Client Hints, bots, and extensions. |
| `ultraplan` | Plan in chat, draft a PR description before coding, or save a phased plan on request. |
| `unsmell` | Clean up code, remove duplication, untangle imports, or propose file moves and shorter paths. |
| `upgrade-deps` | Safely upgrade JS/TS dependencies in verified groups: baseline gates, security first, one major per commit, release-age and supply-chain checks, rollback. |
| `visx` | Airbnb visx React+D3 visualization primitives, XYChart, and v3→v4 migration. |
| `vite` | Vite 8.3 tooling: config, Rolldown/Oxc builds, plugins, SSR, and v7→v8 migration. |
| `vitest` | Use Vitest 5 for mocks, coverage, browser tests, and migrations. Plan test architecture on request. |
| `wxt` | Build, test, migrate, and publish browser extensions with WXT 0.21: entrypoints, content-script UIs, storage, SPA scraping, MV3 rules, Playwright, wxt submit. |
| `xstate` | XState 5.33 statecharts and actors: modeling method, setup/types, actions, invoke/spawn, persistence, inspection, React 6 and other adapters, @xstate/store 4, graph testing, Stately tooling, and v4→v5/v6-alpha migration. |
| `zod` | Build, review, debug, migrate, or plan Zod 4.6 validation and schema code. |

## Migrate older skill names

Use the current names in prompts and `--skill` arguments. The old names have no aliases.
If you installed an old skill, install the replacement and update saved prompts.
For review and fixes, explicitly request both. Review alone leaves files unchanged.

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

For a message draft alone, use `$git-ship Draft a message only.` Local commits stop before any push.

## Install With skills.sh

The [skills.sh](https://www.skills.sh/) CLI can install skills from GitHub repos, URLs, or local paths.

From this checkout:

```bash
bunx skills add .
```

Install skills directly from the GitHub repo:

```bash
# List available skills without installing
bunx skills add zhijunio/skills --list

# Install one skill
bunx skills add zhijunio/skills --skill loop

# Install multiple skills
bunx skills add zhijunio/skills --skill loop --skill ultraplan

# Install all skills from the repo
bunx skills add zhijunio/skills --skill '*'
```

Useful options:

- `-g, --global`: install globally instead of into the current project.
- `-a, --agent <name>`: install for a specific agent, such as `codex` or `claude-code`.
- `--copy`: copy files instead of symlinking them.
- `-y, --yes`: skip prompts.
- `--all`: install all skills to all supported agents without prompts.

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
