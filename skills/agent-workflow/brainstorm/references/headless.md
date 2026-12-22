# Headless Mode

Use this guide only when no interactive user is present. An interactive request
such as “brainstorm this and give me HTML” still uses [autonomous mode](mode-autonomous.md).

## Entry signals

Start headless mode when one of these machine signals is present:

- The caller sets `headless: true` or an equivalent host flag.
- Another skill or runner starts the task without a TTY or user message stream.
- The caller declares a headless run and the host context confirms it.

If the signal is unclear, use interactive mode.

## Inputs

The caller may provide:

- `topic`: the topic. It must be explicit or reliably inferable.
- `goal`: the goal or background.
- `techniques`: requested techniques. Select suitable techniques when omitted.
- `context`: source text or file paths to use as evidence.
- `artifacts`: `html`, `intent`, or both. Do not create files when omitted.

## Execution

1. Read the supplied context and relevant project material. Extract the topic,
   goal, current state, and constraints. Put inferred content in `assumptions`.
   Return `blocked` when a missing fact makes the result speculative.
2. Use requested techniques. Otherwise select one or a small set based on the
   goal. Use `brain.py` for category lookup or random selection when useful.
3. Explore diverse directions without a target idea count or method-switching
   quota. Summarize directions, assumptions, and open questions before
   converging.
4. Create files only when `artifacts` explicitly requests them. Write them under
   `docs/brainstorm/` using [finalize.md](finalize.md). Do not open a browser.

Do not greet, ask questions, or add conversational filler. If you infer key
inputs, list them in `assumptions`.

## Return value

Return exactly one JSON object. Use `complete` when the input is sufficient,
`partial` when artifacts were created with important inferred input, and
`blocked` when the input is insufficient.

Omit paths for artifacts that were not created.

```json
{
  "status": "complete",
  "intent": "brainstorm",
  "html": "<actual HTML path>",
  "intent_doc": "<actual intent document path>",
  "assumptions": []
}
```
