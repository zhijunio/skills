# Close and Deliver

Use this guide when the user wants to stop or the topic has enough evidence.

## Summary

1. Review the goal, current state, constraints, and representative ideas. In
   facilitator and partner modes, let the user identify themes, connections,
   and valuable directions first. In partner mode, label ideas by author. In
   autonomous mode, perform this review yourself.
2. Surface overlooked connections. One round may resolve a conflict from another
   round, or several different ideas may combine into one direction. Focus on
   existing ideas and important tradeoffs. Separate user decisions, assistant
   recommendations, assumptions, and open questions.

Use the [Summary and Delivery](../SKILL.md#summary-and-delivery) rules for
software requirements.

## Artifacts

Default delivery stays in chat. Do not save a round-by-round transcript. Create
an artifact only when the user explicitly requests one.

- **HTML review:** `docs/brainstorm/<topic>-brainstorm.html`. Show the topic,
  key ideas, discoveries, tradeoffs, and final direction. Inline the styles and
  scripts so the page opens offline.
- **Intent document:** `docs/brainstorm/<topic>-intent.md`. Record the chosen
  direction, key discoveries, assumptions, and items to verify.
- **Other formats:** Create a proposal, one-page brief, task list, or slide deck
  when it matches the user’s stated goal.

For parallel artifact generation, pass confirmed conclusions and requested
content to subagents when available. Otherwise create the artifact directly.
Create `docs/brainstorm/` only when a requested artifact needs it.

## Follow-up

Report the actual output path. You may suggest a new exploration round. Do not
start design, planning, or implementation automatically.
