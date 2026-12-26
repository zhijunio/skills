# Independent review

Use a reviewer who did not write the change. Give them the original task,
a baseline, the scope, and the expected behavior. Leave out the author's
conclusions. Prefer a fresh context when available.

## Assign the work

- Use the main risk table to select expertise. One reviewer can cover a
  small change. Split broad changes by behavior or module. Keep a single
  owner for each finding and check cross-module effects.
- Provide the paths, relevant project guidance, allowed inspection commands,
  excluded areas, and acceptance criteria. Reviewers may read callers but
  must not edit, commit, push, or delegate.
- If independent review is unavailable, disclose the limit. Provide a
  separate read-only pass if permitted. Never describe a self-check as independent.

## Inspect and report

Read the actual change, including relevant untracked files. Check each
affected path for broken callers, missing failure states, scope creep,
leftover debugging code, repeated rules, and tests that miss the defect.
Distinguish an introduced regression from a pre-existing issue.

Report the location, trigger, impact, supporting evidence, and smallest
useful correction. Include commands actually run and gaps in coverage.
The lead verifies findings and resolves conflicting reports.

For an explicit request to review and fix, return confirmed defects to the
implementer. After targeted verification, inspect the changed paths again
using [the follow-up checklist](re-review.md). Report remaining risks.
