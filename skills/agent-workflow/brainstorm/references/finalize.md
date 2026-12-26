# Close and Deliver

Follow the [output contract](../SKILL.md#output-contract). Use only the parts
that serve the user's request. In user-led sessions, keep the user's priorities
and identify any suggestions you added. Leave unresolved choices open.

## Match the result to the request

- **Requirements.** Name the affected user, the problem, and the expected change.
  State scope and exclusions. Show a typical scenario and an observable success
  condition. Add a failure case when it changes the required behavior.
- **Ideas.** Group distinct directions by the need they address. Show what each
  makes possible and any important limitation. Preserve authorship in joint work.
- **Comparison.** Lead with the recommendation if requested. Give the deciding
  tradeoff, the strongest objection, and what could reverse the choice.
- **Investigation.** Answer the factual question. Link key claims to files,
  lines, or sources. Identify any remaining gap and how to check it.

## Requested artifacts

Deliver in chat unless the user explicitly requests a file. For roundtable outputs, follow [roundtables](roundtable.md) and its storage rules instead. Create
`docs/brainstorm/` only for that request. Use a short filename based on the topic.
For a pressure test, follow [session storage](session.md) for HTML and updates to existing sessions. Never save a transcript.

- **HTML review** at `docs/brainstorm/<topic>-brainstorm.html`. Include key
  ideas, tradeoffs, and the chosen direction if known. Inline styles and scripts
  so the page works offline.
- **Intent document** at `docs/brainstorm/<topic>-intent.md`. Record the goal,
  scope, confirmed decisions, assumptions, and items to verify.
- **Other formats** only on explicit request, such as a one-page brief or slides.

For authorized parallel work, give each agent the confirmed conclusions and
its assigned output. Otherwise create the requested files directly.

Report only paths you actually wrote. Saving a file leaves the session read-only.
Do not start design, planning, or implementation automatically.
