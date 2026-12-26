---
name: setup-product-docs
description: "Create or update the requested root product documents. Use for PROJECT.md (project overview), ICP.md (ideal customer profile), COMPETITORS.md (competitor research), or COPYWRITING.md (voice and copy rules)."
---

# Set up product documents

Match the requested outcome to the table. Load only its guide and template.
If the request leaves the target unclear, ask which documents the user wants.
For multiple targets, share evidence and collect missing facts together.

| Root file | Guide | Template |
| --- | --- | --- |
| `PROJECT.md` | [Map the product and codebase](references/project.md) | [Project overview](references/project-template.md) |
| `ICP.md` | [Identify and test the audience](references/icp.md) | [Customer profile](references/icp-template.md) |
| `COMPETITORS.md` | [Compare rivals and substitutes](references/competitors.md) | [Competitive landscape](references/competitors-template.md) |
| `COPYWRITING.md` | [Study product language](references/copywriting.md) | [Writing rules](references/copywriting-template.md) |

## Workflow

1. Read existing documents for context. Drafts in chat need no overwrite decision.
2. Use the repository and user input first. Use public sources for market claims when available.
   If research is unavailable, request sources or mark unverified claims. Never expose private project details in searches.
3. Follow each selected guide. Separate evidence, assumptions, and open questions. Include environment variable names only.
4. For advice or drafts, respond in chat and stop. Write only the requested documents.
   Before changing an existing file, confirm whether to merge, replace, or skip unless already specified.
5. After writing, add missing links to an existing root `AGENTS.md` when the scope permits.
   Reuse its docs index or add a short project docs section. Never create this file or duplicate a link.
6. Report the paths, key findings, missing evidence, and link changes. Do not commit unless asked.
