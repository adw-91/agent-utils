---
name: plan-stage
description: Use when starting any new feature, stage, or significant change — collaborative design to turn project plan stages into an approved spec before any planning or implementation
---

# Overview

Help turn a project stage into a comprehensive and fully formed implementation plan through a collaborative Q&A session. Gather existing documentation for context, explore the existing code for patterns and standards, clarify ambiguity, uncertainty and design decisions to create a comprehensive and complete design plan for approval.

Designs do not need to be complicated and should be scoped to the idea's complexity. A simple three step plan is sufficient, as is a 10 point overview requiring deeper per-stage planning. 

**Core principle:** No planning or implementation until the design is understood and approved.

## Process

1. **Explore context** — Check existing files, docs, project state. Understand what already exists and why.
2. **Ask clarifying questions** — One at a time. Prefer multiple choice when possible. Focuses: purpose, scope, constraints, success criteria, user expectations.
3. **Propose 2-3 approaches** — With considerations and your recommendation. Lead with the recommended option and explain why.
4. **Present design in sections** — Scale each section to its complexity. Ask after each section whether it looks right. Cover: architecture, components, data flow, error handling, testing strategy.
5. **Get approval** — Explicit user approval of the complete design.
6. **Save design doc** — Write to `docs/plans/YYYY-MM-DD-<topic>-design.md`

After saving, offer to generate the implementation plan: "Design saved. Shall I generate the implementation plan now, or would you prefer to do that later?"

If yes, invoke orchestrator:generate-plan against the saved design doc.

## Question Guidelines

- **One question per message** — Don't overwhelm. If a topic needs more exploration, break it into multiple questions.
- **Multiple choice preferred** — Easier to answer than open-ended when the options are knowable.
- **Open-ended when exploring** — Use open questions when you genuinely don't know the option space.

## Design Presentation

Scale each section to its complexity:
- Straightforward sections: a few sentences
- Nuanced sections: up to 200-300 words
- Get approval after each section before moving on

Sections to cover (skip any that aren't relevant):
- Architecture / high-level approach
- Components and their responsibilities
- Data flow
- External dependencies
- Error handling strategy
- Testing strategy

## Common Mistakes

- **Jumping to implementation** — Design first. "Simple" projects are where unexamined assumptions cause the most wasted work.
- **Asking too many questions at once** — One question per message. Always.
- **Not exploring alternatives** — Always propose 2-3 approaches. Even if one is obviously better, articulate why.
- **Over-designing** — YAGNI. Remove features that aren't needed for the stated goal. The design can be short for simple projects.
- **Skipping context gathering** — Read existing code, docs, and project state before asking questions. Don't ask what you can look up.
