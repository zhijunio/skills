# Review test value

Start in read-only review mode. Identify the bug each test catches and the coverage that would remain without it.
Treat deletion rules in this guide and its rubric as recommendations unless the user explicitly requests pruning.
Only an authorized implementer changes files. Independent reviewers report findings only.

## The Policy

1. **Use only the test setups the repo already has.** Do not add an E2E setup (for example Playwright) or an integration setup (for example Testcontainers) on your own. Suggest one if a gap is serious, then wait for approval.
2. **Never write unit tests after you write code.** A test written after the code only restates the code. It does not find bugs.
3. **Prefer E2E and integration tests** when those setups exist. Use them to prove that complex features work through real entry points and real services.
4. **End each E2E test with an artifact.** The artifact must be verifiable and repeatable. See [e2e-artifacts.md](e2e-artifacts.md). Applies only when an E2E setup exists.
5. **Test a unit in isolation only when you must.** First, write down all the ways it can fail. Then write the code. Each isolated test checks one listed failure. See [failure-modes.md](failure-modes.md).

Apply rules 3 and 4 only to existing setups. Review findings alone never authorize pruning.

## Modes

Pick from the request:

- **Prune**: delete low-signal unit tests from an existing repo.
- **Write**: add tests for new or changed behavior under the policy.
- **Review**: audit a diff or test suite against the policy. Report only, do not edit.
- **Encode**: add the policy to the repo's `AGENTS.md` so later agents follow it.

Use only the modes requested. For review, detect setups, map coverage, inventory tests, and apply the rubric.
Report the evidence for each verdict, then stop before changes.
For a combined request, complete each authorized mode separately.

## Detect Setups First

Before any mode, find which higher-level setups exist. Signals and the "counts as a setup" bar are in [detect-setups.md](detect-setups.md). Record for each one: tool, config path, command for all tests, command for one test, and artifact path (E2E only).

If a setup does not exist, do not create it, do not install its packages, and do not write tests for it. Note the gap in the report.

## Core Rules

- Judge each unit test by one question: *Would this test catch a real bug that the existing E2E and integration tests miss?* If no, delete it. With no higher-level setup, "miss" means every bug, so the test must still catch a real bug to stay. The full rubric is in [prune-rubric.md](prune-rubric.md).
- Map E2E and integration coverage before you delete a test for being a duplicate.
- Never delete or weaken E2E or integration tests during a prune.
- Never weaken an assertion, add a retry, or add a skip to make a test pass.
- Delete what only existed for the removed tests: orphan mocks, fixtures, factories, test helpers, and snapshot files.
- Ask first before removing test-runner packages, changing CI jobs, or deleting a whole test project or config.
- Preserve unrelated user changes. Keep each pass reviewable.

## Coverage and pruning

### 1. Map coverage

For each existing E2E and integration setup, write a short coverage map: feature, route, or service → spec that exercises it, and what it asserts. Every worker gets this map and the run commands. With no higher-level setup, the map is empty and only the coverage-free delete signals apply.

### 2. Inventory unit tests

List unit and component test files with their subject module. Exclude E2E and integration specs, generated files, vendored code, and build output.

### 3. Assess each test

Split the inventory into disjoint batches, by package or directory, about 10–30 files each. If delegation is available and authorized, give each reviewer a read-only brief with

- the setup list, coverage map, and run commands,
- the rubric from [prune-rubric.md](prune-rubric.md),
- the exact files to inspect and the requirement to report findings without edits,
- the required output: one verdict per test (`delete`, `keep`, or `move up`) with a one-line reason.

Otherwise, inspect each batch locally. For review alone, report the verdicts and stop here.

### 4. Apply approved pruning

Explain the purpose of each test and why its removal preserves useful coverage. Keep uncertain cases. Remove shared helpers that no remaining test imports. For each `move up` verdict, add the assertion to an existing E2E or integration spec first, then delete the unit test. For each `keep`, make sure a failure-mode comment names the bug it catches.

### 5. Verify

Run typecheck, lint, the remaining unit tests, and every existing E2E and integration suite. Search for imports of deleted helpers. If a check cannot run (for example, no Docker for integration tests), say so.

## Write Workflow

- Start at the highest existing level. If an E2E setup exists, write the E2E test for the user-visible behavior and end it with an artifact. Else, if an integration setup exists, write the integration test against real services.
- Need an isolated unit test, or no higher-level setup exists? Write the failure-mode list first, before the code. Then write the tests and the code from the list.
- Do not add a test for code you already wrote just to raise coverage.

## Encode Workflow

Only on request, merge [the testing rules](agents-md-block.md) into the root `AGENTS.md`. Preserve unrelated rules and stricter local requirements. Fill the setup lines with real commands from `package.json`, CI, or the test config. Delete the lines for setups that do not exist. Never invent a command.

## Completion Report

- Mode and scope
- Setups found (E2E, integration) and setups missing
- Coverage map summary and gaps
- Deleted: count, plus files grouped by reason
- Kept: each test with the bug it catches
- Moved up: unit test → new E2E or integration assertion
- Artifacts: where E2E runs write them
- Verification run and results; anything skipped
