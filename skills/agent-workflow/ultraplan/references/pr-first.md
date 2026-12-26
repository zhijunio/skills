# Explain Like a PR

Draft the PR description before writing code.

## Steps

1. Draft the description:
   - **What**: the change in one or two sentences.
   - **Why**: the problem it solves.
   - **How**: the approach and the main files.
   - **Risks**: what could break and who is affected.
   - **Testing**: how you will prove it works.
2. If any section is vague or hard to write, the plan is not ready. Resolve it (read code, ask the user) before coding.
3. Show the draft. Implement only if the user requested code changes.
4. After implementation, report actual checks and update the description to match what you built. Note any changes from the draft.

## Rules

- Keep the description short and plain; a reviewer should read it in under a minute.
- If the code drifts from the description, update one of them so they agree.
