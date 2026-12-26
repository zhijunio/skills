# Prepare PROJECT.md

## 1. Map the codebase

Inspect enough to describe the system accurately:

- Root docs: `README.md`, architecture notes, deploy docs, env examples (names only — never copy secret values).
- Manifests and tooling: package managers, workspaces, apps/packages layout, CI, Docker, infra entrypoints.
- Runtime shape: entrypoints, routes, major domains/modules, data stores, queues, external services.
- Product surfaces: web app, API, CLI, workers, admin, docs site — only what exists.

Prefer evidence from the repo over marketing claims. Mark inferences clearly.

## 2. Collect user context

Ask for product facts the code cannot fully answer. Batch questions. Cover:

- Mission / problem solved and non-goals.
- Target users and primary use cases.
- Business model or distribution (if relevant).
- Current stage (prototype, beta, production) and known constraints.
- Important history, ownership, or decisions agents routinely miss.
- Links to live product, design, or issue tracker (optional).

If the user provides a brief up front, use it and only ask for missing critical gaps. If they decline interview, proceed with labeled assumptions.

## 3. Reconcile code vs narrative

- Prefer code and configs for structure, stack, and commands.
- Prefer user input for intent, audience, roadmap, and business context.
- Call out contradictions and resolve with the user when they affect the overview.

## 4. Write PROJECT.md

Use [project-template.md](project-template.md). Fill applicable sections; omit empty ones. Quality bar:

- A new agent can understand purpose, surfaces, layout, and how to run after reading once.
- Distinguishes **product intent** from **implementation map**.
- Concrete paths and commands, not vague architecture essays.
- No secrets; env vars by name only.
- Honest about unknowns and WIP areas.

State the project purpose in one sentence and list the main product surfaces.

## Out of scope

- Replacing `README.md` or full architecture ADRs.
- Implementing features or refactoring while mapping.
