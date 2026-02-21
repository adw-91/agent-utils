---
name: implement-plan
description: Use when an implementation plan exists and is ready for execution — orchestrates task-by-task implementation with TDD, code review, and worktree-isolated parallelism
---

# Implement Plan

Execute an implementation plan with quality gates at every step.

Never use EnterPlanMode/ExitPlanMode.

## Execution Modes

Present the choice to the user:
- **Subagent-driven** — Fresh subagent per task, code review after each. Optionally pause for user review every N tasks. Best for most plans.
- **Parallel (worktree-isolated)** — Dispatch tasks in parallel, each in its own git worktree. Best for large plans (10+) with independent tasks.

Independent tasks + large plan → parallel. Otherwise → subagent-driven.

## Step 1: Setup

1. **Read the plan** — Load plan file, review critically. Raise concerns before starting.
2. **Branch** — If in a `claude --worktree` session, skip (worktree has its own branch). Otherwise: `git checkout -b feature/<plan-name>`.
3. **Create native tasks** — For each task in the Task Summary table, `TaskCreate` with the full task text (behavior, acceptance criteria, file paths) as description.
4. **Set dependencies** — `TaskUpdate` with `addBlockedBy` per the plan's dependency column.

## Step 2: Execute

### Subagent-Driven

For each task (`TaskList` → next unblocked pending):

1. `TaskUpdate` status: `in_progress`
2. **Dispatch implementer** — Provide full task description + CLAUDE.md conventions. Instruct: follow TDD (orchestrator:tdd), translate acceptance criteria into failing tests, implement, verify, commit.
3. **Verify** — Run the project's test/build command fresh. Read output. Evidence before claims.
4. **Dispatch code-reviewer agent** — Review against acceptance criteria.
5. If issues found → dispatch fix subagent → re-review.
6. `TaskUpdate` status: `completed`. Next task.

### Parallel (Worktree-Isolated)

Each subagent gets its own repo copy via `isolation: "worktree"` on the Task tool.

1. `TaskList` → all unblocked pending tasks (batch 4-5 at a time)
2. `TaskUpdate` all to `in_progress`
3. Dispatch each with `isolation: "worktree"` + full task description + TDD instructions
4. As subagents return, merge worktree branches into feature branch:
   ```bash
   git checkout <feature-branch>
   git merge <worktree-branch> --no-edit
   ```
5. **Verify integration** — Run full test suite on merged branch.
6. `TaskUpdate` all to `completed`.
7. If tests fail after merge → invoke orchestrator:systematic-debugging.

Fallback: if not a git repo, use subagent-driven mode.

## Step 3: Completion

1. Run full test suite. Read output.
2. Present options: merge locally, push + create PR, keep branch, or discard (confirm first).

## Verification

No completion claims without fresh evidence.

| Claim | Requires | Not Sufficient |
|-------|----------|----------------|
| Tests pass | Fresh output: 0 failures | Previous run, "should pass" |
| Build succeeds | Fresh output: exit 0 | Linter passing |
| Bug fixed | Reproduction test passes | "Code changed, assumed fixed" |
| Task complete | All acceptance criteria verified | Agent reports "done" |

## Escalation

Tests fail repeatedly or verification fails 3x on the same issue:

1. **STOP.** Do not guess at fixes.
2. Invoke orchestrator:systematic-debugging (four phases: investigate, pattern-match, hypothesize, implement).
3. If 3+ debugging attempts fail → flag to user. Likely a design problem.

## Rules

- Every task: TDD red-green-refactor. No exceptions.
- Always branch. Never implement on main/master without consent.
- Blockers → stop and escalate. Don't force through.
- Code review after every task (subagent) or every pause point (user-reviewed).
- Parallel → always use `isolation: "worktree"`.
- Verify before claiming. Run the command. Read the output. Then claim.
- Full test suite before presenting completion options.
- Never force-push or delete branches without confirmation.
