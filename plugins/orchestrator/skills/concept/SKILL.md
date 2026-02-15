---
name: concept
description: Use when starting any new feature, project, or significant change — collaborative design from idea to approved spec before any planning or implementation
---

# Concept: Idea to Design

Turn an idea into a fully formed design through collaborative dialogue. Understand what you're building before planning how to build it.

**Core principle:** No planning or implementation until the design is understood and approved.

## Process

1. **Explore context** — Check existing files, docs, project state. Understand what already exists.
2. **Ask clarifying questions** — One at a time. Prefer multiple choice when possible. Focus on: purpose, constraints, success criteria, user expectations.
3. **Propose 2-3 approaches** — With trade-offs and your recommendation. Lead with the recommended option and explain why.
4. **Present design in sections** — Scale each section to its complexity. Ask after each section whether it looks right. Cover: architecture, components, data flow, error handling, testing strategy.
5. **Get approval** — Explicit user approval of the complete design.
6. **Save design doc** — Write to `docs/plans/YYYY-MM-DD-<topic>-design.md`

Terminal state is the saved design doc. Do not invoke generate-plan or any other skill automatically.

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
