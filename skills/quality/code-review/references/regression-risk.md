# What Would Break?

After a change, find how it fails before someone else does.

## Steps

1. Summarize the change in one line.
2. Identify the most likely failures. Aim for three to five if supported by evidence. Look at:
   - Callers and importers of anything you changed (search for them).
   - Edge inputs: empty, null, huge, unicode, negative, duplicate.
   - State: loading, error, retry, stale cache, double submit.
   - Concurrency and ordering.
   - Data: existing rows, migrations, saved formats.
   - Build, config, env, and deploy differences.
3. Inspect callers or use an existing permitted check. Record the trigger, evidence, and affected behavior.
4. Report each risk as confirmed, ruled out, or open. Only call a risk fixed after a verified correction.
5. Follow the main rules for finding IDs and severity. An open risk needs evidence. Give the smallest check that could resolve it.

Review alone stays read-only. For an explicit repair request, hand confirmed problems back to the implementer and verify the result.

## Rules

- Name concrete risks for this change, not a generic checklist.
- An unchecked risk stays "open" in the report.
