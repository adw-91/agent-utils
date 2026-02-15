---
name: systematic-debugging
description: Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes
---

# Systematic Debugging

Random fixes waste time and create new bugs.

**Core principle:** ALWAYS find root cause before attempting fixes.

## The Iron Law

```
NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST
```

If you haven't completed Phase 1, you cannot propose fixes.

## The Four Phases

### Phase 1: Root Cause Investigation

**BEFORE attempting ANY fix:**

1. **Read error messages carefully** — Stack traces, line numbers, error codes. They often contain the answer.
2. **Reproduce consistently** — Can you trigger it reliably? If not, gather more data — don't guess.
3. **Check recent changes** — Git diff, recent commits, new dependencies, config changes.
4. **Gather evidence in multi-component systems** — Log what enters and exits each component boundary. Run once to see WHERE it breaks, then investigate that specific component.
5. **Trace data flow** — Where does the bad value originate? Trace backward through the call stack to the source. Fix at source, not at symptom.

### Phase 2: Pattern Analysis

1. **Find working examples** — Locate similar working code in the same codebase.
2. **Compare against references** — Read reference implementations completely, not skimming.
3. **Identify differences** — List every difference between working and broken, however small.

### Phase 3: Hypothesis and Testing

1. **Form single hypothesis** — "I think X is the root cause because Y." Be specific.
2. **Test minimally** — Smallest possible change. One variable at a time.
3. **Verify** — Did it work? Yes → Phase 4. No → new hypothesis. Don't stack fixes.

### Phase 4: Implementation

1. **Create failing test** — Reproduce the bug in an automated test. Use TDD skill.
2. **Implement single fix** — Address the root cause. ONE change. No "while I'm here" improvements.
3. **Verify** — Test passes, no regressions.
4. **If 3+ fixes have failed** — STOP. Question the architecture. Discuss with user before attempting more fixes. This is likely a design problem, not a code problem.

## Red Flags — STOP and Follow Process

- "Quick fix for now, investigate later"
- "Just try changing X and see"
- "I don't fully understand but this might work"
- Proposing solutions before tracing data flow
- Each fix reveals a new problem in a different place

**All of these mean: STOP. Return to Phase 1.**

## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "Issue is simple" | Simple issues have root causes too. |
| "Emergency, no time" | Systematic debugging is FASTER than thrashing. |
| "I see the problem" | Seeing symptoms is not understanding root cause. |
| "One more fix attempt" (after 2+ failures) | 3+ failures = architectural problem. |
