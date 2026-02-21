---
name: design
description: Use when starting any new project, feature, or significant change — collaborative design from idea to approved spec before any planning or implementation
---

# Design

Turn an idea into an approved design through collaborative Q&A. Scales from full project (multi-stage plan) to single feature (focused design doc).

**Core principle:** No planning or implementation until the design is understood and approved.

## Process

1. **Explore context** — Check existing files, docs, project state. Understand what exists and why.
2. **Ask clarifying questions** — One at a time. Prefer multiple choice. Focus: purpose, scope, constraints, success criteria.
3. **Propose 2-3 approaches** — With trade-offs. Lead with your recommendation and explain why.
4. **Present design in sections** — Scale each to its complexity. Confirm each section before moving on.
5. **Get approval** — Explicit user approval of the complete design.
6. **Save** — `docs/PROJECT_PLAN.md` (project-scope) or `docs/plans/YYYY-MM-DD-<topic>-design.md` (feature-scope).

After saving, offer: "Design saved. Shall I generate the implementation plan now?" If yes, invoke orchestrator:generate-plan.

## Scaling to Scope

**Project scope** ("build an app that does X, Y, Z"):
- Architecture, tech stack, key design choices
- Break into stages of roughly equal scope (5-15 implementation tasks each)
- Each stage self-contained enough for an independent implementation plan
- Declare inter-stage dependencies explicitly
- Sections: overview, architecture, stages (each with scope/dependencies/outputs), progress checklist, notes
- Save to `docs/PROJECT_PLAN.md`

**Feature/stage scope** ("add user auth", "implement stage 2"):
- Components, data flow, interfaces, error handling
- Scale each section to complexity — a few sentences for straightforward, more for nuanced
- Sections (skip irrelevant ones): approach, components, data flow, dependencies, error handling, testing
- Save to `docs/plans/YYYY-MM-DD-<topic>-design.md`

## Rules

- One question per message. Always.
- Always propose 2-3 approaches, even if one is obviously better.
- Design proportional to scope — a 3-step plan is fine for a small feature.
- Read existing code and docs before asking questions you could look up.
- Stages: not too coupled (can't need half of the next stage), not too large (30+ tasks → split), dependencies declared.
