---
name: review-plan
description: Use when an implementation plan has been written and needs critical evaluation before execution, or when revisiting any existing plan file for quality and soundness
---

# Review Implementation Plan

Critically evaluate an implementation plan before execution. Find what was missed, assumed, or will break.

Never use EnterPlanMode/ExitPlanMode.

## Process

1. **Load the plan** — User specifies file, or find the plan in `docs/plans/`. If multiple, ask.
2. **Gather context** — Read files referenced in the plan (paths, configs, imports). Actively verify claims — if the plan says "modify `src/auth.py:45-60`", read that file and confirm. Do not speculatively explore the whole codebase.
3. **Run review lenses** — Apply each lens below. Use evidence from step 2. Do not duplicate findings across lenses.
4. **Categorize and present** — Group by severity. Show findings report.
5. **User decides** — Which findings to act on.
6. **Revise plan** — Update with agreed changes.

Terminal state is the revised plan. Do not write review metadata into the plan.

## Review Lenses

| Lens | Ask yourself |
|------|-------------|
| **Unverified claims** | What does the plan state as fact about the codebase, APIs, external systems, or dependencies without verification? Read the files, confirm the APIs. Flag what you cannot confirm. |
| **Executor clarity** | Could an implementing agent interpret any task two ways? Would they get stuck, need to guess, or need to ask? Are acceptance criteria specific and testable? Are file paths exact? |
| **Logical flow** | Are tasks in the right order? Does any task depend on something not yet done? Are error cases and rollback paths covered where they matter? |
| **Scope & YAGNI** | Is anything over-engineered? Features, abstractions, or future-proofing not needed for the stated goal? |

## Severity

| Level | Meaning | Example |
|-------|---------|---------|
| **Critical** | Will cause failure or wrong results | Plan assumes a column that doesn't exist; task 3 depends on task 5's output |
| **Important** | Significant gap, address before execution | Ambiguous task implementable two incompatible ways; missing error handling for likely failure |
| **Consider** | Improvement, not blocking | Could simplify an abstraction; potential edge case |

## Findings Format

```markdown
## Plan Review: <filename>

### Critical (N)
1. **[Lens]** <description> — <evidence>

### Important (N)
1. **[Lens]** <description> — <evidence>

### Consider (N)
1. **[Lens]** <description> — <evidence>

---
No findings above "Consider" = "Plan looks solid, ready for execution."
```

## Rules

- Verify before flagging. If the plan references a file, read it before calling it an assumption.
- Don't rubber-stamp. Even strong plans have "Consider" items.
- Don't duplicate across lenses — report under the most specific one.
- Review the plan as a document, not the code quality of examples in it.
- Flagging things you could verify but didn't is not a finding — read the file first.
