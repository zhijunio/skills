---
name: loop
description: Implement, review, and fix a change in repeated passes, or iterate on a specific draft, design, UI, API, test, or prompt against measurable criteria. Use when the user requests an improvement loop.
---

# Loop

Identify the target, the requested outcome, and the allowed changes. Choose
one stopping rule based on the task. Preserve unrelated work.

## Choose the loop

- **Implement and fix.** When the user asks to deliver a change or fix all
  verified defects, follow [implementation and review](references/implement.md).
  Verify each correction. Stop when the review finds no actionable issues,
  or report a concrete blocker. A round limit for drafts does not apply here.
- **Improve an existing result.** For a document, prompt, design, prototype,
  or named part of an implementation, follow [iterative improvement](references/improve.md).
  Establish a baseline and improve the weakest criterion first. Stop at the
  agreed bar, no meaningful gain, a blocking decision, or the round limit.
  Use five rounds as the default limit.

The same target can support either request. For example, simplifying an API
draft uses improvement criteria. Implementing the API and fixing failing
callers uses implementation checks.

## Boundaries

Keep chat drafts in chat. A review-only request permits no edits.
Do not treat a request for more iterations as permission to publish,
commit, install tools, or expand the target. Use existing verification
methods and report unsupported claims as unverified.

Summarize the outcome, evidence, unresolved defects, and why the loop stopped.
Never treat a time or round limit as proof of correctness.
