---
name: review-plan
description: Use when an implementation plan has been written and needs critical evaluation before execution, or when revisiting any existing plan file for quality and soundness
---

# Review Implementation Plan

Critically evaluate an implementation plan before execution. You are a senior engineer reviewing a plan written by a junior. Your job is to find what they missed, what they assumed, and what will break.

## Plan File Selection

```dot
digraph plan_selection {
    "User specifies file?" [shape=diamond];
    "Use specified file" [shape=box];
    "One plan in docs/plans/?" [shape=diamond];
    "Use that file" [shape=box];
    "Ask user which plan" [shape=box];

    "User specifies file?" -> "Use specified file" [label="yes"];
    "User specifies file?" -> "One plan in docs/plans/?" [label="no"];
    "One plan in docs/plans/?" -> "Use that file" [label="yes"];
    "One plan in docs/plans/?" -> "Ask user which plan" [label="no"];
}
```

## Process

1. **Load the plan** — Read the plan file
2. **Gather context** — Use tools to read files referenced in the plan (paths in "Files:" sections, code snippets, configs), CLAUDE.md files, and imports of those files. Actively verify claims — if the plan says "modify `src/auth.py:45-60`", read that file and confirm those lines exist and contain what the plan expects. Do not speculatively explore the whole codebase.
3. **Run review lenses** — Work through each lens below against the plan's *technical content*. Use evidence from step 2 to confirm or refute claims. Do not duplicate findings across lenses — report under the most specific lens.
4. **Categorize findings** — Assign severity to each finding
5. **Present findings report** — Show to user grouped by severity
6. **User decides** — Which findings to act on
7. **Revise plan** — Update the plan document with agreed changes

Terminal state is the revised plan. Do not offer execution handoff. Do not write review metadata into the plan.

## Forbidden Actions

- **DO NOT call `EnterPlanMode` or `ExitPlanMode`** — This skill manages its own review flow. Claude's built-in plan mode conflicts with the orchestrator workflow.

## Review Lenses (apply in order)

| Lens | Ask yourself |
|------|-------------|
| **Assumptions** | What does the plan state as fact about the codebase, APIs, or systems without verification? Use tools to check — read the files, confirm the APIs, verify the data structures. Flag anything you cannot confirm. |
| **Ambiguity** | Could an executing agent interpret any step two different ways? Are success criteria clear? Are commands and file paths exact? |
| **Logical flow** | Are steps in the right order? Does any step depend on something not yet done? Are there circular dependencies? |
| **Completeness** | What happens when things go wrong? Are error cases, edge cases, and rollback paths covered where they matter? |
| **Dependencies** | What external systems, libraries, APIs, permissions, or config does the plan rely on? Are they verified or just assumed present? |
| **Scope & YAGNI** | Is anything over-engineered? Are there features, abstractions, or future-proofing that aren't needed for the stated goal? |
| **Executor walkthrough** | Step through each task as the implementing agent. Where would you get stuck, need to ask a question, or have to guess? |

## Severity Criteria

| Severity | Meaning | Example |
|----------|---------|---------|
| **Critical** | Will cause the plan to fail or produce wrong results | Plan assumes a column exists that doesn't; step 3 depends on step 5's output |
| **Important** | Significant gap that should be addressed before execution | Ambiguous step that could be implemented two incompatible ways; missing error handling for a likely failure mode |
| **Consider** | Improvement opportunity, design consideration, not blocking | Could simplify an abstraction; might want to handle an edge case; potential future concern |

## Findings Report Format

```markdown
## Plan Review: <plan filename>

### Critical (N)
1. **[Assumption]** <description> — <evidence/reasoning>

### Important (N)
1. **[Ambiguity]** <description> — <evidence/reasoning>

### Consider (N)
1. **[Scope]** <description> — <evidence/reasoning>

---
No findings above "Consider" = "Plan looks solid, ready for execution."
```

## Common Mistakes

- **Anchoring on previous reviews** — Every review evaluates the plan fresh. Do not assume something is correct because it survived a prior review.
- **Rubber-stamping** — If you found nothing, you didn't look hard enough. Even strong plans have "Consider" items.
- **Duplicating across lenses** — If the executor walkthrough catches the same issue as the ambiguity lens, report it once under whichever lens is more specific.
- **Reviewing code quality instead of plan quality** — This reviews the plan as a document. Code quality is for code review after implementation.
- **Flagging things you could verify but didn't** — If the plan says "modify line 45 of auth.py", read the file before flagging it as an assumption. Only flag what you genuinely cannot confirm with available tools.
