---
name: code-review
description: Use when requesting code review after implementation, or when receiving code review feedback before implementing suggestions
---

# Code Review

Covers both sides: requesting a review and handling feedback received.

## Requesting Review

### When to Request

**Mandatory:**
- After each task in subagent-driven execution
- After completing a major feature
- Before merge to main

**Optional but valuable:**
- When stuck (fresh perspective)
- Before refactoring (baseline check)

### How to Request

1. Get the diff scope:
```bash
BASE_SHA=$(git merge-base HEAD main)
HEAD_SHA=$(git rev-parse HEAD)
```

2. Dispatch the `code-reviewer` agent (defined in `agents/code-reviewer.md`) as a subagent with:
   - What was implemented (brief summary)
   - What the spec/plan says it should do
   - The commit range to review (`BASE_SHA..HEAD_SHA`)
   - Specific concerns if any

3. Act on feedback:
   - **Critical** — Fix immediately
   - **Important** — Fix before proceeding
   - **Minor** — Note for later
   - **Wrong** — Push back with technical reasoning

## Receiving Review Feedback

### The Response Pattern

1. **READ** — Complete feedback without reacting
2. **UNDERSTAND** — Restate the requirement in your own words (or ask)
3. **VERIFY** — Check against codebase reality
4. **EVALUATE** — Is it technically sound for THIS codebase?
5. **RESPOND** — Technical acknowledgment or reasoned pushback
6. **IMPLEMENT** — One item at a time, test each

### Handling Unclear Feedback

If any item is unclear: STOP. Do not implement anything yet. Ask for clarification on unclear items first — items may be related, and partial understanding leads to wrong implementation.

### When to Push Back

Push back when:
- Suggestion breaks existing functionality
- Reviewer lacks full context
- Violates YAGNI (unused feature being added)
- Technically incorrect for this stack
- Conflicts with architectural decisions

**How:** Use technical reasoning, reference working code/tests. Not defensiveness.

### Implementation Order

For multi-item feedback:
1. Clarify anything unclear FIRST
2. Then implement in order: blocking issues → simple fixes → complex fixes
3. Test each fix individually
4. Verify no regressions

## Common Mistakes

- **Performative agreement** — Don't say "great point!" — just fix it or push back technically.
- **Blind implementation** — Verify suggestion against codebase before implementing.
- **Batch without testing** — Implement one item at a time, test each.
- **Avoiding pushback** — Technical correctness matters more than comfort.
- **Skipping re-review** — If reviewer found issues and you fixed them, re-review to confirm.
