---
name: brainstorm
description: >-
  Run a read-only discovery session before implementation. Use to clarify
  requirements, explore product ideas, compare technical options, investigate
  codebase questions, or research alternatives when the user asks to brainstorm,
  think first, explore, research only, or discuss before making changes. Do not
  mutate the repo unless the user explicitly requests a brainstorm artifact.
---

# Brainstorm

Produce a decision-ready result without implementing it. The result may be a
clarified requirement, a set of ideas, a technical comparison, an investigation
brief, or an open-question ledger.

## Choose a mode

Use one primary mode. Do not force the user through all modes.

- **Clarify requirements** when the desired behavior, audience, scope, or
  acceptance criteria are unclear. Start with a concrete scenario. Clarify the
  goal, behavior, scope, non-goals, constraints, and observable success. Ask
  only questions that can change the decision. Do not choose technology before
  the behavior needs a technical decision.
- **Explore ideas** when the user wants product directions or creative options.
  Choose one participation style and read its guide:
  [facilitator](references/mode-facilitator.md),
  [partner](references/mode-partner.md), or
  [autonomous](references/mode-autonomous.md).
- **Explore solutions** when the goal is known but the architecture, API,
  implementation, or debugging approach is not. Compare viable options against
  the same goals and constraints.

If the user asks for a direct recommendation, state the assumptions that make
the recommendation possible. Do not present an assumption as a user decision.

## Read-only contract

Brainstorm mode does not change the codebase or persistent project state.

Do not, unless the user explicitly exits brainstorm mode:

- create, edit, delete, move, format, or generate files;
- apply patches or automated refactors;
- install, upgrade, or remove dependencies;
- run commands that write to the repo, database, services, caches, generated
  output, lockfiles, or configuration;
- commit, stage, branch, rebase, push, open a PR, or change a task tracker; or
- begin implementation after a request for exploration or discussion.

An explicitly requested brainstorm artifact is the only exception. Write it
under `docs/brainstorm/` and do not change source code, configuration, or
dependencies.

Allowed work includes reading files and history, searching the codebase,
running state-inspection commands, researching current external sources, and
proposing options, diagrams, risks, tradeoffs, and next steps.

## Session workflow

1. Confirm the topic and mode when the request is ambiguous. State the read-only
   boundary when the user may expect implementation.
2. Read the relevant project guidance, code, docs, tests, history, and external
   sources. Verify facts that can be checked instead of asking for them.
3. Separate user decisions, project facts, assistant recommendations, and
   assumptions.
4. Map goals, constraints, non-goals, unknowns, risks, stakeholders, and
   direction-changing questions.
5. Ask a few high-leverage questions, or continue with clearly marked
   assumptions when the user asks for direct exploration.
6. During divergence, preserve multiple directions and do not rank too early.
7. When the user is ready to decide, read [converge.md](references/converge.md)
   and compare candidates with the same criteria.
8. Deliver the smallest useful summary. Do not start design, planning, or
   implementation automatically.

## Questions and attribution

- Match the user’s language in interactive sessions unless the user requests
  another language. Keep code, API names, errors, and file paths exact.
- Ask about goals, constraints, deadlines, target users, risk tolerance, and
  non-goals only when the answer can affect the result.
- Ask dependent questions after the answer they depend on is known.
- When interpretations conflict, show their different outcomes and ask the user
  to choose.
- Keep the user’s ideas distinct from assistant suggestions. Label examples,
  recommendations, assumptions, and confirmed decisions.
- Review new decisions and unresolved direction-changing questions after each
  round. Do not keep a round-by-round transcript.

## Resource routing

Read only the resource needed for the current mode:

- Structured techniques: [in-chat-techniques.md](references/in-chat-techniques.md).
  Use `scripts/brain.py` only when method lookup, random selection, validation,
  or visual browsing will improve the session. `assets/brain-selector-zh-cn.html` is
  the checked-in offline selector; regenerate it with `html --out PATH` after
  changing the catalog.
- Convergence: [converge.md](references/converge.md).
- Delivery and saved artifacts: [finalize.md](references/finalize.md).
- Non-interactive callers: [headless.md](references/headless.md).

## Output contract

Deliver a concise result that separates:

- confirmed user decisions;
- verified project or external facts;
- assistant recommendations;
- assumptions;
- unresolved questions; and
- next steps.

For requirements, include representative scenarios and failure boundaries when
they can change behavior. Default delivery stays in chat. Save an HTML review or
intent document only when the user explicitly requests it, under
`docs/brainstorm/`. Never save a round-by-round transcript.

## Exit

Remain read-only until the user clearly asks to change state, for example:

- “Implement this.”
- “Make the changes.”
- “Edit the files.”
- “Apply the plan.”
- “Write this into the repo.”
- “Install it.”
- “Commit it.”

After the user exits, restate the implementation scope and assumptions before
editing. Requesting a brainstorm artifact does not exit brainstorm mode.
