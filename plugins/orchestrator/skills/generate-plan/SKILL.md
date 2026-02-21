---
name: generate-plan
description: Use when a design or spec exists and needs to be turned into a detailed implementation plan with bite-sized tasks
---

# Generate Implementation Plan

Turn an approved design into a sequenced implementation plan. Tasks define *what* to build and *how to verify it* — the implementing agent writes the code.

Never use EnterPlanMode/ExitPlanMode. Never write implementation code in the plan.

## Process

1. **Locate design doc** — Read from `docs/plans/` or `docs/PROJECT_PLAN.md`. If multiple, ask which one.
2. **Explore codebase** — Read existing code, patterns, configs, CLAUDE.md. Understand conventions.
3. **Write plan** — Save to `docs/plans/YYYY-MM-DD-<feature-name>-plan.md`.
4. **Auto-review** — Dispatch subagent with orchestrator:review-plan. Fix clearly broken items. Note considerations for user.
5. **Revise** — Apply any remaining changes the user requests.

Terminal state is the saved plan. Do not offer execution handoff.

## Plan Format

Start with: goal (one sentence), architecture (2-3 sentences), tech stack, task count. Then tasks. End with task summary table.

## Task Structure

Each task defines **what** to build, **what behavior/interface** it should have, and **acceptance criteria** to verify.

````markdown
### Task N: [Component Name]

**Files:**
- Create: `exact/path/to/file.ext`
- Modify: `exact/path/to/existing.ext` (describe what changes)
- Test: `tests/exact/path/to/test_file.ext`

**Behavior:**
- [What this component does, in plain language]
- [Key interface: function signatures, API endpoints, data shapes]
- [Edge cases and error handling expectations]

**Acceptance criteria:**
- [ ] [Specific, testable criterion]
- [ ] [Another criterion]
- [ ] [Error case: scenario and expected result]

**Dependencies:** Task N-1 (or "none")

**Commit:** `feat: add [component name]`
````

## Task Granularity

One logical unit per task — something a subagent can implement in a single session: a service with its tests, an API endpoint with handler and tests, a data model with migration and tests.

Too small: separate tasks for "create file", "add function", "add test." Too large: "build the entire auth system." Right size: "implement user registration endpoint" with criteria covering happy path, validation, and duplicates.

## Task Summary Table

Every plan ends with this. Source of truth for implement-plan.

```markdown
| Task | Subject | Dependencies | Est. |
|------|---------|-------------|------|
| 1 | Component Name | — | 5 min |
| 2 | Other Component | Task 1 | 5 min |
```

## Rules

- Exact file paths always. Never "add to the appropriate file."
- Behavior and acceptance criteria, not code. If you're writing function bodies, stop.
- Acceptance criteria must be specific and testable. "Works correctly" is not a criterion.
- Every task addresses error cases explicitly.
- Every task has a conventional commit message.
- Verify file paths exist before referencing them.
- If a task has 10+ acceptance criteria, split it.
