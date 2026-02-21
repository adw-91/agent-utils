---
name: tdd
description: Use when implementing any feature or bugfix, before writing implementation code — enforces red-green-refactor discipline
---

# Test-Driven Development

Write the test first. Watch it fail. Write minimal code to pass.

**Core principle:** If you didn't watch the test fail, you don't know if it tests the right thing.

## The Iron Law

```
NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
```

Write code before the test? Delete it. Start over. No exceptions:
- Don't keep it as "reference"
- Don't "adapt" it while writing tests
- Delete means delete

## Red-Green-Refactor

Cycle: RED (write failing test) → verify it fails correctly → GREEN (minimal code to pass) → verify all tests pass → REFACTOR (clean up, keep tests green) → next test.

If verification fails at any step, go back: wrong failure → fix test; tests don't pass → fix code; refactor breaks tests → undo refactor.

### RED — Write Failing Test

One minimal test showing what should happen:
- One behavior per test
- Clear name describing the behavior
- Real code, not mocks (unless unavoidable)

### Verify RED — Watch It Fail

**Mandatory. Never skip.**

Confirm: test fails (not errors), failure is expected, fails because feature is missing.

Test passes immediately? You're testing existing behavior. Fix the test.

### GREEN — Minimal Code

Simplest code to pass the test. Don't add features, refactor other code, or "improve" beyond the test.

### Verify GREEN — Watch It Pass

**Mandatory.** Confirm: test passes, other tests still pass, output is clean.

### REFACTOR — Clean Up

After green only: remove duplication, improve names, extract helpers. Keep tests green. Don't add behavior.

## Working with Implementation Plans

When implementing a task from an orchestrator plan, the plan provides **acceptance criteria** — not code. Your job:

1. Translate each acceptance criterion into a failing test (RED)
2. Implement the minimal code to pass (GREEN)
3. Clean up (REFACTOR)
4. Repeat for the next criterion

The acceptance criteria ARE your test cases. Don't invent tests beyond what the criteria require.

## When to Use

**Always:** New features, bug fixes, refactoring, behavior changes.

**Exceptions (ask user first):** Throwaway prototypes, generated code, configuration files.

## Rules

- Code before test → delete code, start over.
- Test passes immediately → you're testing existing behavior, fix the test.
- Can't explain why test failed → understand before proceeding.
- "Just this once" / "keep as reference" / "this is different" → no. Delete and restart with TDD.
- "Too simple to test" → simple code breaks. Test takes 30 seconds.
- "I'll test after" → tests passing immediately prove nothing.
- "Already manually tested" → no record, can't re-run. Not systematic.
- "Need to explore first" → fine. Throw away exploration, start with TDD.
