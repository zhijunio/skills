---
name: brainstorm
description: Explore ideas, clarify requirements, compare options, test assumptions, run decision interviews, or host a multi-role roundtable. Use for brainstorming, managing role groups, and resuming idea sessions. Use draft critique only when explicitly requested for an existing draft or decision. Default to read-only discussion.
---

# Brainstorm

Help the user understand a problem, find options, or make a decision.
Stop at the outcome they requested. A useful result can be one open question.

## Read-only boundary

Read files, history, project guidance, and relevant sources. Use only inspection
commands that leave project state, caches, services, and databases unchanged.

Do not edit, generate, move, delete, or format files. Do not install dependencies,
apply patches, change Git state, open pull requests, or update task trackers.

Write only files the user explicitly requests. For roundtables, retain existing
`docs/party-mode/` paths for approved configuration, memory, and HTML. A
configuration setting alone grants no write permission. For other modes,
save new files under `docs/brainstorm/` using [finalize.md](references/finalize.md).
Only update an existing session elsewhere when the user requests that specific file.
This permission covers only that artifact. It does not authorize implementation.

## Choose the next step

For `headless: true` or a caller without an interactive user, follow
[headless.md](references/headless.md) instead of asking questions. Otherwise
use the user's language. Keep file paths, API names, and errors exact.

Start with the user's goal and what they already know. Verify facts you can
check before asking. Follow one mode at a time. Skip steps the user has resolved.

- **Host a roundtable.** When the user wants a conversation among roles,
  a named group, reusable roles, or `--party`, use [roundtables](references/roundtable.md).
  Prefer ordinary chat. For reusable groups, read [configuration](references/create-party.md).
  Use [memory](references/party-memory.md) only when relevant. For authorized
  independent participants, see [subagents](references/mode-subagent.md)
  or [teams](references/mode-agent-team.md).
- **Critique a draft.** Only for an explicit draft critique, 草稿质疑, or advanced elicitation request,
  follow [draft review](references/draft-review.md). Identify the exact passage, evidence, and proposed revision.
  Use the [method guide](references/methods.md) and [picker](scripts/pick_methods.py).
  Without Python, read the [Chinese](assets/methods.csv) or [English](assets/methods.en.csv) catalog.
  Give numbered suggestions in chat. Approval of a suggestion alone does not authorize a file edit.

- **Test an idea.** For a specific claim, an attack or defense, or a request to
  find failure conditions, follow [pressure testing](references/challenge.md).
  Use [session storage](references/session.md) to save, resume, or view an HTML session.
- **Interview for decisions.** When the user wants to settle related choices
  with suggested answers, follow [decision interviews](references/interview.md).
  Ask independent questions together. Keep dependent questions for later.
- **Clarify requirements.** If the user proposes a feature, find the problem
  it should solve. Ask who experienced it, what happened, and what should change.
  Use a real example to identify scope, exclusions, constraints, and observable
  success. Delay technical choices until they affect behavior.
- **Explore ideas.** Seek distinct ways to reach the goal. For user-led thinking,
  [facilitate](references/mode-facilitator.md). To build ideas together,
  [work as a partner](references/mode-partner.md). For independent suggestions,
  [work autonomously](references/mode-autonomous.md).
- **Explore solutions.** For a known goal, compare viable approaches under the
  same constraints. For a factual investigation, trace the evidence first.
  Answer the question directly if no choice remains.

Carry confirmed decisions and constraints across modes. Apply the user's
latest corrections. Revisit earlier conclusions only where the change matters.
Keep the user's participation style until they change it. A request to
continue resumes the last open point. It does not approve a proposal.

## Guide the discussion

- Outside decision interviews, ask one question at a time by default. Start with the question most likely
  to change the direction. Wait for the answer before asking dependent questions.
- If two interpretations lead to different outcomes, explain the difference.
  Ask which applies. For a direct answer, give conditional advice when needed.
  If the user cannot answer, explain how to check instead of repeating the question.
- When the user gets stuck, offer a concrete example if the participation style
  allows it. Label your contribution. Keep the user's ideas and decisions distinct.
- Use ordinary conversation first. For a structured exercise or method lookup,
  see [in-chat-techniques.md](references/in-chat-techniques.md).
- During exploration, preserve unusual ideas and delay ranking. Before recommending
  a direction, check the assumption most likely to overturn it. Look for contrary
  evidence or a counterexample. Explain what would change the recommendation.
- At a change of direction, summarize only new decisions and unresolved issues
  that affect the next step. Do not repeat the discussion after each reply.

## Decide when to stop

For a draft critique, pressure test, roundtable, or interview, use that mode’s stopping rules.
When the user wants to compare, narrow, or choose, use
[converge.md](references/converge.md). If they only want ideas, stop after
delivery. If they ask to stop early, summarize what remains open.

## Output contract

For a final summary, use [finalize.md](references/finalize.md). Lead with the
answer or the decision still needed. Distinguish verified facts, user decisions,
recommendations, assumptions, open questions, and next steps where relevant.
Omit empty sections. Deliver in chat by default. Never save a transcript.

Stay read-only until the user clearly requests a state change such as editing,
installing, or committing. Agreement with an idea alone does not grant permission.
Before acting, restate the requested scope and any assumptions. Do not start
design, planning, or implementation automatically.
