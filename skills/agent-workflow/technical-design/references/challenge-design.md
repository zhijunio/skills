# Are You Sure?

Check the proposed design once against the actual constraints. State what evidence would justify a different choice.

## Steps

1. State the plan in a few lines: files, public API (names, arguments, return types), data shape, and approach.
2. Challenge each part:
   - Is there a simpler API with fewer arguments, options, or concepts?
   - Do the names say what the thing does? Would a new reader guess the usage right?
   - Does code for this already exist in the codebase or the platform? Reuse it.
   - Which edge cases, errors, and states does the plan miss?
   - What will hurt in six months: coupling, leaky abstractions, hidden state, a hard-to-change contract?
   - Is any part speculative? Remove it.
3. Write the revised plan. List what changed and why. If nothing changed, say what you checked.
4. Stop at the review unless the user also requested implementation. Any implementation stays within the original scope.

## Rules

- Do the check once per plan, before the first edit, not after.
- Do not just restate the first plan with more confidence. Explain the evidence for keeping or changing the design.
- If the check shows the request itself is a bad idea, say so and propose a better option before coding.
