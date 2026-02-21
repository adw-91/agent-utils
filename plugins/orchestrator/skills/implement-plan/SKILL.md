---
name: implement-plan
description: Use when an implementation plan exists and is ready for execution — orchestrates task-by-task implementation with TDD, code review, and branch management
---

# Implement Plan

Execute an implementation plan with quality gates at every step. Handles branching, task execution, code review, and branch completion.

## Forbidden Actions

- **DO NOT call `EnterPlanMode` or `ExitPlanMode`** — This skill manages its own execution flow. Claude's built-in plan mode conflicts with the orchestrator workflow.

## Execution Mode Selection

```dot
digraph mode_selection {
    "Tasks mostly independent?" [shape=diamond];
    "Large plan (10+ tasks)?" [shape=diamond];
    "Subagent-driven" [shape=box];
    "Batch execution" [shape=box];
    "Parallel subagents" [shape=box];

    "Tasks mostly independent?" -> "Large plan (10+ tasks)?" [label="yes"];
    "Tasks mostly independent?" -> "Subagent-driven" [label="no - sequential"];
    "Large plan (10+ tasks)?" -> "Parallel subagents" [label="yes"];
    "Large plan (10+ tasks)?" -> "Subagent-driven" [label="no"];
}
```

Present the choice to the user:
- **Subagent-driven** — Fresh subagent per task, code review after each. Best for most plans.
- **Batch execution** — Execute 3 tasks, pause for user review, continue. Best for when user wants more control.
- **Parallel subagents** — Dispatch independent tasks in parallel. Best for large plans with independent tasks.

## Process

### Step 1: Setup

1. **Read the plan** — Load plan file, review critically. If concerns, raise them before starting.
2. **Create feature branch** — `git checkout -b feature/<plan-name>` from current branch. If already on a feature branch, confirm with user.
3. **Create task list** — Extract all tasks from plan, create tracking todos.

### Step 2: Execute Tasks

#### Subagent-Driven Mode

For each task:

1. **Dispatch implementer subagent** — Provide full task text, relevant context, and project conventions. The subagent should:
   - Follow TDD (orchestrator:tdd): write failing test, verify failure, implement, verify pass
   - Self-review before returning
   - Commit on completion
2. **If subagent asks questions** — Answer clearly, provide additional context, re-dispatch.
3. **Dispatch code review subagent** — Review the implementation against the task spec. Check for:
   - Spec compliance (did it build what was asked?)
   - Code quality (bugs, logic errors, missed edge cases)
4. **If review finds issues** — Dispatch fix subagent with specific instructions. Re-review after fix.
5. **Mark task complete** — Move to next task.

#### Batch Mode

1. Execute first 3 tasks sequentially (following TDD for each)
2. Report what was implemented with verification output
3. Wait for user feedback
4. Apply changes if needed
5. Execute next batch
6. Repeat until complete

#### Parallel Mode

1. Identify independent task groups (no shared files or dependencies)
2. Dispatch one subagent per independent task group
3. Each subagent follows TDD, commits on completion
4. Review all results when agents return
5. Check for conflicts between parallel changes
6. Run full test suite to verify integration

### Step 3: Completion

When all tasks are done:

1. **Run full test suite** — Verify everything passes on the feature branch.
2. **Present options:**

```
All tasks complete. Tests passing. What would you like to do?

1. Merge to <base-branch> locally
2. Push and create a Pull Request
3. Keep the branch as-is
4. Discard this work
```

3. **Execute chosen option:**

**Merge locally:**
```bash
git checkout <base-branch>
git merge <feature-branch>
# Run tests on merged result
git branch -d <feature-branch>
```

**Push and create PR:**
```bash
git push -u origin <feature-branch>
gh pr create --title "<title>" --body "<summary>"
```

**Keep as-is:** Report branch name, done.

**Discard:** Confirm with user first, then:
```bash
git checkout <base-branch>
git branch -D <feature-branch>
```

## When to Stop

**STOP executing immediately when:**
- Blocker mid-task (missing dependency, unclear instruction, test fails repeatedly)
- Plan has gaps that prevent continuing
- Verification fails after 3 attempts on the same issue

Ask for clarification rather than guessing. Do not force through blockers.

## Quality Gates

Every task must pass these gates before moving on:
- Tests written first and verified to fail (TDD red)
- Implementation verified to pass tests (TDD green)
- No other tests broken
- Code review passed (subagent mode) or user approved (batch mode)
- Committed to feature branch

## Common Mistakes

- **Skipping TDD** — Every task needs red-green-refactor. No exceptions.
- **Not branching** — Always create a feature branch. Never implement directly on main/master.
- **Forcing through blockers** — Stop and ask. Guessing compounds errors.
- **Skipping code review** — Review after every task (subagent mode) or every batch (batch mode).
- **Parallel on shared files** — If two tasks touch the same file, they cannot run in parallel.
- **No final test run** — Always run the full test suite before presenting completion options.

## Red Flags

**Never:**
- Implement on main/master without explicit user consent
- Skip test verification steps
- Proceed with failing tests
- Trust subagent success claims without checking (use orchestrator:verification)
- Force-push or destructive git operations without asking
- Delete branches without confirmation
