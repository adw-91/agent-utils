---
name: generate-plan
description: Use when a design or spec exists and needs to be turned into a detailed implementation plan with bite-sized TDD tasks
---

# Generate Implementation Plan

Turn an approved design into a comprehensive implementation plan. Assume the implementing agent has zero context for the codebase and needs exact file paths, complete code, and specific commands for every step.

**Core principles:** DRY. YAGNI. TDD. Frequent commits. Bite-sized tasks.

## Process

1. **Locate design doc** — Read from `docs/plans/` or user-specified path. If multiple design docs exist, ask which one.
2. **Explore codebase** — Read existing code, patterns, configs, CLAUDE.md. Understand conventions before planning.
3. **Write plan** — Follow the task structure below. Save to `docs/plans/YYYY-MM-DD-<feature-name>-plan.md`.
4. **Auto-review** — Dispatch a subagent to run orchestrator:review-plan against the plan. Auto-accept and fix findings that are legitimately breaking or incorrect. Note considerations in a summary to the user.
5. **Revise if needed** — Update plan with any remaining changes the user requests.

Terminal state is the saved (and optionally reviewed) plan. Do not offer execution handoff.

## Forbidden Actions

- **DO NOT call `EnterPlanMode` or `ExitPlanMode`** — This skill manages its own planning flow. Claude's built-in plan mode conflicts with the orchestrator workflow.

## Plan Document Header

Every plan MUST start with:

```markdown
# [Feature Name] Implementation Plan

**Goal:** [One sentence describing what this builds]

**Architecture:** [2-3 sentences about approach]

**Tech Stack:** [Key technologies/libraries]

**Tasks:** [N tasks, estimated M-P minutes total]

---
```

## Task Granularity

Each step is one action (2-5 minutes):
- "Write the failing test" — step
- "Run it to make sure it fails" — step
- "Implement the minimal code to make the test pass" — step
- "Run the tests and make sure they pass" — step
- "Commit" — step

## Task Structure

````markdown
### Task N: [Component Name]

**Files:**
- Create: `exact/path/to/file.py`
- Modify: `exact/path/to/existing.py:123-145`
- Test: `tests/exact/path/to/test.py`

**Step 1: Write the failing test**

```python
def test_specific_behavior():
    result = function(input)
    assert result == expected
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/path/test.py::test_name -v`
Expected: FAIL with "function not defined"

**Step 3: Write minimal implementation**

```python
def function(input):
    return expected
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/path/test.py::test_name -v`
Expected: PASS

**Step 5: Commit**

```bash
git add tests/path/test.py src/path/file.py
git commit -m "feat: add specific feature"
```
````

## Requirements

- **Exact file paths** — Always. Never "add to the appropriate file".
- **Complete code** — Write the actual code in the plan, not "add validation logic".
- **Exact commands** — With expected output so the agent knows what success looks like.
- **TDD order** — Test first, verify failure, implement, verify pass, commit. Every task.
- **Frequent commits** — One commit per task. Small, atomic, reversible.

## Plan Footer

Every plan MUST end with a task summary table. This table is the source of truth for `implement-plan` when creating native tasks with dependency chains.

````markdown
---

## Task Summary

| Task | Subject | Dependencies | Est. |
|------|---------|-------------|------|
| 1 | Component Name | — | 5 min |
| 2 | Other Component | Task 1 | 5 min |
| 3 | Integration | Task 1, 2 | 5 min |
````

## Auto-Review Integration

After saving the plan, dispatch a subagent:

```
Task: Review the implementation plan at docs/plans/<filename>.md
Skill: orchestrator:review-plan
Instructions: Follow the review-plan skill exactly. Present findings report.
```

Handle findings automatically:
- **Critical/Important findings that are clearly wrong** (broken references, incorrect assumptions, logical errors) — Fix immediately without asking.
- **Consider findings** — Note in a summary to the user but do not change the plan.
- **Ambiguous findings** — Present to user for decision.

After auto-review, present a summary: "Review complete. Fixed N issues, noted M considerations. Here's what changed and what was noted: ..."

## Common Mistakes

- **Vague steps** — "Add error handling" is not a step. "Add try/except around the API call that raises ConnectionError, return None on failure" is a step.
- **Missing test steps** — Every task needs a failing test first. No exceptions.
- **Wrong file paths** — Verify paths exist in the codebase before referencing them.
- **Over-scoping tasks** — If a task takes more than 5 minutes to describe, split it.
- **Forgetting commit steps** — Every task ends with a commit.
