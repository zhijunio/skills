# Verify completion claims

Check the requested claim against the actual result. Keep review requests read-only.
Use existing evidence or safe checks. Report any check that needs additional access or changes.

## Steps

1. List each claim you are about to make (for example "the bug is fixed", "the tests pass").
2. For each claim, get proof by running it now, not from memory:
   - A command and its real output.
   - A test that fails without the change and passes with it.
   - A screenshot or log of the real flow, as a user would run it.
3. Report each claim next to its proof.
4. If you cannot prove a claim, say so plainly: "not verified", and why.

## Rules

- Typecheck or "it compiles" is not proof that a feature works.
- Quote only the relevant output. Omit secrets and private data.
- A claim without proof is downgraded to "not verified".
