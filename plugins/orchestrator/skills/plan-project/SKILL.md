---
name: plan-project
description: Use when starting a new project — collaborative design from idea to high level project plan.
---

# Overview

Help turn an idea into a high level design plan focused on project scope, features, architecture and requirements. The end goal is to go from "build an app that does X, Y and Z" to a robust `PROJECT_PLAN.md` that can act as a source of truth for the entire project lifecycle.

Project plans must be divided into stages that can be further developed into implementation plans using logical separation between stages (e.g. scaffold, integration, logic, hardening, quality, acceptance). Each stage should be self-contained enough to produce an independent implementation plan via orchestrator:plan-stage and orchestrator:generate-plan.

## Process

1. **Explore options** - If sufficient detail is already provided, briefly explore potential existing solutions
2. **Ask clarifying questions** — One at a time. Prefer multiple choice when possible. Focuses: purpose, scope, constraints, success criteria, user expectations.
3. **Propose 2-3 architectures** — With considerations and your recommendation. Lead with the recommended option and explain why.
4. **Present project plan in stages** — Break the project into logical stages of roughly equal scope, with total number of stages scaling to project complexity.
5. **Get approval** — Explicit user approval of the complete plan.
6. **Save project plan** — Write to `docs/PROJECT_PLAN.md` using the template below.

After saving, offer to begin stage 1: "Project plan saved. Shall I start designing stage 1 now, or would you prefer to do that later?"

If yes, invoke orchestrator:plan-stage on stage 1.

## PROJECT_PLAN.md Template

```markdown
# <Project Name>

## Overview
<2-3 sentences describing the project purpose and goals>

## Architecture
<High-level architecture decisions, tech stack, key design choices>

## Stages

### Stage 1: <Name>
**Scope:** <What this stage delivers>
**Dependencies:** <What must exist before this stage can start>
**Outputs:** <What exists when this stage is complete>

### Stage 2: <Name>
...

## Progress
- [ ] Stage 1: <Name>
- [ ] Stage 2: <Name>
...

## Notes
<Constraints, assumptions, decisions made during planning>
```

## Plan Presentation

Present the stages in sequence, focused on:
- high level design, architecture
- logical separation between stages
- Get approval after each stage before moving on

Sections to cover (skip any that aren't relevant to the request):
- concept & required outcomes
- infrastructure & architecture
- deployment strategy
- inter-stage dependencies

## Common Mistakes

- **Stages too tightly coupled** — If stage 3 can't be implemented without half of stage 4, they should be one stage or redrawn.
- **Stages too large** — A stage that would produce a 30-task implementation plan should be split. Aim for stages that produce 5-15 tasks each.
- **Missing dependency mapping** — Each stage must declare what it needs from previous stages. An agent starting stage 3 with no idea what stage 2 produced will fail.
- **Skipping the architecture question** — Don't jump to stages before the user has approved the overall approach. A wrong architecture wastes every stage built on it.
- **Gold-plating early stages** — Scaffolding and integration stages should be minimal. Don't add polish or UX refinement until the core works.
