# Deep review

Use the same scope, permissions, finding IDs, and severity levels as the main
review. Start with the working tree unless the user names a target. For a
named target, inspect related files only to establish impact.

## Establish evidence

1. Read the relevant instructions, contracts, tests, schemas, configuration,
   dependencies, and nearby code. Identify the versions that actually run.
2. Check [domain guidance](skill-loading.md) if available. Keep the review
   self-contained. Use project rules and primary sources without a skill registry.
3. Follow [external verification](external-research.md) for version-specific
   behavior, migrations, protocols, security, and standards. When verification
   is unavailable, identify the affected claim and lower confidence.
4. Trace changes through consumers and error paths. For each applicable
   [review dimension](review-dimensions.md), record evidence for a finding
   or the coverage that ruled it out.

## Challenge the findings

Check reachability, guards, caller assumptions, and tests. Try to disprove
each candidate. Merge findings with the same cause and preserve distinct
effects. Avoid speculative rewrites and unrelated cleanup.

## Deliver one report

Use the [review report](review-checklist.md#输出模板). Lead with confirmed
defects by impact. Include the path and line, trigger, observed behavior,
expected contract, consequence, and correction. Cite the source and version
when external evidence matters.

Add the actual scope, baseline, checks, sources, unresolved questions, and
residual risk. Disclose unavailable evidence and omitted checks. When no
defects remain, state what was verified. Do not imply that all paths passed
if checks were unavailable.
