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
2. **Check for existing .tasks.json** — If a `.tasks.json` file exists alongside the plan file (same directory, name derived as `<plan-filename>.tasks.json`), offer to resume: "Found N remaining tasks from a previous session. Resume from where you left off?" If yes, recreate native tasks for incomplete items only and skip to Step 2. If no, start fresh.
3. **Create feature branch** — `git checkout -b feature/<plan-name>` from current branch. If already on a feature branch, confirm with user.
4. **Create native tasks** — For each task in the plan (use the Task Summary table if present), call `TaskCreate` with:
   - `subject`: "Task N: [Component Name]" (from plan heading)
   - `description`: The full task text from the plan (all steps, file paths, code, commands)
   - `activeForm`: "Implementing [Component Name]"
5. **Set dependencies** — Call `TaskUpdate` with `addBlockedBy` to enforce sequential ordering. Task 2 is blocked by Task 1, Task 3 by Task 2, etc. For tasks marked as independent in the plan's Task Summary table (no dependencies listed), skip dependency setup.
6. **Persist tasks** — Write task state to `<plan-filename>.tasks.json` in the same directory as the plan file (see Task Persistence section).

### Step 2: Execute Tasks

#### Subagent-Driven Mode

For each task (use `TaskList` to find the next unblocked pending task):

1. **Mark task in progress** — `TaskUpdate` with `status: "in_progress"`
2. **Dispatch implementer subagent** — Provide full task text from the task description, relevant context, and project conventions. The subagent should:
   - Follow TDD (orchestrator:tdd): write failing test, verify failure, implement, verify pass
   - Self-review before returning
   - Commit on completion
3. **If subagent asks questions** — Answer clearly, provide additional context, re-dispatch.
4. **Dispatch code review subagent** — Use the `code-reviewer` agent. Review the implementation against the task spec. Check for:
   - Spec compliance (did it build what was asked?)
   - Code quality (bugs, logic errors, missed edge cases)
5. **If review finds issues** — Dispatch fix subagent with specific instructions. Re-review after fix.
6. **Mark task complete** — `TaskUpdate` with `status: "completed"`. Update `.tasks.json`.
7. **Next task** — `TaskList` to find next unblocked pending task. Repeat.

#### Batch Mode

1. Use `TaskList` to identify next 3 unblocked pending tasks
2. Mark all 3 as `in_progress` via `TaskUpdate`
3. Execute sequentially (following TDD for each)
4. Mark each `completed` via `TaskUpdate` as it finishes. Update `.tasks.json`.
5. Report what was implemented with verification output
6. Wait for user feedback
7. Apply changes if needed
8. `TaskList` for next batch. Repeat until complete.

#### Parallel Mode

1. Use `TaskList` to identify all unblocked pending tasks
2. Group by independence (no shared files or dependencies)
3. Mark all tasks in the group as `in_progress` via `TaskUpdate`
4. Dispatch one subagent per independent task
5. Each subagent follows TDD, commits on completion
6. As agents return, mark tasks `completed` via `TaskUpdate`. Update `.tasks.json`.
7. Check for conflicts between parallel changes
8. Run full test suite to verify integration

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

## Task Persistence

Tasks are persisted to a `.tasks.json` file for session resumption. The file lives alongside the plan file with a derived name: if the plan is `docs/plans/2026-02-21-feature-plan.md`, the tasks file is `docs/plans/2026-02-21-feature-plan.tasks.json`.

### Writing .tasks.json

After creating tasks (Step 1) and after every task status change, write the current state:

```json
{
  "planFile": "docs/plans/YYYY-MM-DD-feature-plan.md",
  "branch": "feature/plan-name",
  "tasks": [
    {
      "id": "1",
      "subject": "Task 1: Component Name",
      "status": "completed"
    },
    {
      "id": "2",
      "subject": "Task 2: Component Name",
      "status": "in_progress"
    }
  ],
  "lastUpdated": "2026-02-21T10:30:00Z"
}
```

### Resuming from .tasks.json

Handled in Step 1 item 2. When resuming, only create native tasks for items not yet `completed` — this avoids duplicating tasks that already finished in a prior session.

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
