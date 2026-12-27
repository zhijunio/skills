# Headless Mode

Use this mode when a caller sets `headless: true` or the host confirms there
is no interactive user. An interactive request for HTML still uses chat.
When unsure, use chat.

## Inputs and execution

Read the supplied `topic`, `goal`, and `context` (text or file paths). Infer
the topic only from the request or its supplied context. Use requested `techniques` when
present. Follow the relevant mode in [SKILL.md](../SKILL.md#choose-the-next-step).
Skip interactive questions. Record missing information in `open_questions`. For interviews, list unresolved choices and proposed answers separately. Never accept recommendations for the user.

For draft critique, put numbered revisions and their evidence in `recommendations`.
Leave disputed decisions in `open_questions`. Never apply revisions or save a critique session in this mode.

Apply the same read-only rules. For roundtables, summarize role disagreements in `options`. Never update group settings or memory in this mode. Only an explicit `artifacts` request for `html`,
`intent`, or both permits files. Use [finalize.md](finalize.md) for paths and
content. Never open a browser. If blocked, create no files.

## Return value

Return one JSON object without Markdown or extra text. Use the input language
for prose. Keep the keys below even without files. Use empty arrays for empty
lists. Each list contains strings. Keep `intent` equal to `brainstorm`.

Choose the first matching status.

1. `blocked` if no useful answer is possible. Explain the blocker in `summary`
   and list the missing inputs in `open_questions`. Do not invent options.
2. `partial` if useful work remains conditional on missing evidence or a
   requested file could not be created. Explain the limit in `summary`.
3. `complete` if the result answers the request and any requested files exist.
   A supported finding that no option qualifies can be a complete answer.

Put the substantive answer in `summary` even when files exist. Include only
confirmed user choices in `decisions`. Keep proposed actions in `recommendations`.
Use `options` for distinct ideas or comparisons, including the main tradeoff
of each.
Only add `html` and `intent_doc` for files actually created. Each path is a string.

```json
{
  "status": "complete",
  "intent": "brainstorm",
  "summary": "A shared page makes missing updates visible in one place.",
  "facts": ["The team already uses a shared document and a group chat."],
  "decisions": [],
  "options": [
    "Chat takes fewer steps, but discussion can separate updates.",
    "A shared page takes one extra click and keeps all updates together."
  ],
  "recommendations": ["Try the shared page for two Fridays."],
  "assumptions": [],
  "open_questions": [],
  "next_steps": ["Check whether everyone can post and read updates within five minutes."]
}
```
