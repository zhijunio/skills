# AGENTS.md

## Scope

This repo stores harness-neutral agent skills in two catalogs. Both use `<category>/<skill-name>/SKILL.md`.

Default categories under `skills/`

`agent-workflow`, `quality`, `backend`, `frontend`, `tooling`, `design-content`

Optional categories under `optional/`

`media`, `web-data`, `product`, `backend`, `frontend`, `tanstack`, `design-content`, `tooling`

Keep the 105 entrypoints in sync with their catalogs.
- `skills/` contains 33 default skills. List them in [README.md](README.md) and [README.zh-CN.md](README.zh-CN.md).
- `optional/` contains 72 optional skills. List them in [optional/README.md](optional/README.md). Link to that catalog once per main README.

Only create or modify a skill when the user explicitly asks for that skill or approves the change. Preserve unrelated user changes.

## Commands

- List both catalogs: `find skills optional -mindepth 3 -maxdepth 3 -name SKILL.md | sort`
- List default skills: `bunx skills add . --list`
- List optional skills: `bunx skills add ./optional --list`
- Install one default skill: `bunx skills add . --skill <skill-name>`
- Install one optional skill: `bunx skills add ./optional --skill <skill-name>`
- Check changed-file whitespace: `git diff --check`

The catalog uses Markdown. The optional local manager uses Bun without project dependencies.
This repo has no app build or E2E or integration test setup.

## Local skill management

- Keep stack and task choices separate in `scenarios.yaml`. Use `bun run resolve auto --project <directory>`. Append a task when needed, as in `bun run resolve auto review --project <directory>`. An empty result is valid.
- Run `bun run validate` for the catalog and `bun run doctor` for the local setup.
- Preview imports, updates, backups, recovery, and link changes before using `--apply`. Never sync protected or app-managed skills.
- Use `bun run backup` for private imports. Use `bun run recover <backup-directory>` in a new checkout. Use `restore` only for links.
- Keep private imports, backups, and machine state under the ignored `.library/` directory. Do not publish these files.
- Local imports and external paths do not count toward either public catalog.

## Communication (ASD-STE100)

Hard rule for all agent text to humans. Also covers names in the codebase. Do not skip for tone, polish, or expertise.

**ASD-STE100 Simplified Technical English** is a controlled writing standard. Aerospace and defense groups made it. It helps people write clear technical text.

**Key rules:**

- **Use approved words only.** Treat simple common English as the word list. Each word has one meaning.
- **Use one word for one idea.** Do not use two words for the same thing.
- **Write short sentences.** Use 20 words or less for instructions. Use 25 words or less for other sentences.
- **Use active voice.** Write "Turn the switch", not "The switch must be turned".
- **Write short paragraphs.** Keep one topic in each paragraph.

**Also:**

- Prefer common verbs: `use`, `start`, `stop`, `show`, `set`, `get`, `fix`, `add`, `remove`.
- Keep exact API names, errors, paths, and code. Define a hard term in one short sentence the first time. Then reuse that term.
- Match the user’s word for a thing. Do not rename it in prose.
- Names must read like English intent. No riddles, meme names, or opaque abbreviation piles.
- Lead with the outcome or the next action. Put raw dumps last.
- Do not send a reply until the prose passes these checks.

**Goal:** The goal is easy reading. Many readers are not native English speakers. Clear text helps them do the work in a safe and correct way.

## Testing (E2E and integration first)

Hard rule for all test work. A unit test that cannot catch a real bug costs upkeep and gives false trust.

- **Use only the test setups listed below.** Do not add a new E2E or integration setup (for example Playwright or Testcontainers). Ask first.
- **Never write unit tests after you write code.** A test written after the code only copies what the code does. It does not find bugs.
- **Prefer E2E and integration tests.** Use them to prove that complex features work through real entry points and real services.
- **End each E2E test with an artifact.** The artifact must be verifiable and repeatable: for example a trace, screenshot, video, HAR file, or JSON report.
- **Test a unit in isolation only when you must.** First, write down all the ways it can fail. Then write the code. Each isolated test checks one failure from that list. Keep the list next to the test.
- **Delete or do not add a unit test that cannot catch a real bug the E2E and integration tests miss.**

Setups in this repo:

- No E2E or integration setup. Do not add one without approval.

## Completion evidence

- Check the actual result before claiming a fix or completed task.
- Report the relevant command and result, a test outcome, or a verifiable artifact. Omit sensitive data.
- Mark unchecked claims as unverified. Explain any blocked checks.

## Skill Format

- Keep each skill in either `skills/<category>/<skill-name>/` or `optional/<category>/<skill-name>/`. Use a unique name across both catalogs.
- Use lowercase letters, digits, and hyphens for category and skill directory names.
- Require `SKILL.md` with `name` and `description` frontmatter. Do not add new frontmatter keys without approval.
- Match `name` to the skill folder name.
- Put trigger and use information in `description`. Keep the parsed description within the local validator's 1,024-character limit.
- Load architecture guides only for explicit architecture requests.
- Keep `SKILL.md` concise and procedural. Put detailed material in directly linked one-level `references/` files.
- Add `scripts/` or `assets/` only when the skill uses them.
- Keep product-specific UI metadata in `agents/openai.yaml` when useful.
- Keep skills isolated. Do not link to or depend on another skill from a skill folder, except the user-approved `research` to `brainstorm` routing.
- Write skill bodies for any Agent Harness. Include a plain chat or manual fallback when optional capabilities help.
- Prefer `bun` / `bunx` in command examples. Match the target project when its package manager differs.
- Do not add README, installation guides, changelogs, or other auxiliary docs inside individual skill folders, unless the user explicitly requests a human-facing usage guide. A skill-level `LICENSE` is allowed when bundled resources have separate licensing terms.

## Research

- Prefer Exa MCP for web search and research when available.
- Prefer Context7 MCP for current library, framework, SDK, API, CLI, and cloud documentation.
- For documentation tasks, resolve the library ID first unless the user gives an exact `/org/project` ID.
- Do not use Context7 for refactoring, new scripts, business-logic debugging, code review, or general programming concepts.

## Boundaries

- Always preserve unrelated changes and use existing references, scripts, and assets.
- Update the affected catalogs, `README.md`, `skills-lock.json`, and this file when paths, names, counts, or installation change.
- Use `skills-lock.json` for installed dependencies. Do not list this catalog as a dependency of itself.
- Always check frontmatter, linked paths, template markers, and `git diff --check` after changing a skill.
- Ask first before adding a skill, changing a skill’s behavior, installing missing prerequisites, or changing the category scheme.
- Never commit secrets, tokens, private keys, or real credentials.
- Never use destructive Git commands such as `git reset --hard` or `git checkout --`.

## Validation

- Confirm every skill has the expected `SKILL.md` entrypoint.
- Confirm `name` matches the skill directory name.
- Confirm frontmatter contains no unapproved keys.
- Confirm linked `references/`, `scripts/`, and `assets/` paths exist.
- Search for `TODO`, `[TODO]`, `Structuring This Skill`, and stale reference links.
- Run `quick_validate.py <path-to-skill>` when a local validator exists.
- Match each catalog to its directories and CLI listing. Check for missing or duplicate entries across both catalogs.

## Docs Index

| Topic | Document |
| --- | --- |
| Human catalog and install guide | [README.md](README.md) |
| Optional catalog and install guide | [optional/README.md](optional/README.md) |
| Default skill entrypoints | `skills/<category>/<skill-name>/SKILL.md` |
| Optional skill entrypoints | `optional/<category>/<skill-name>/SKILL.md` |
