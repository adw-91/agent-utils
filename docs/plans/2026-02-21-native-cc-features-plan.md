# Native Claude Code Features Implementation Plan

**Goal:** Integrate native Claude Code features (task management, task persistence, hooks, agent definitions, anti-EnterPlanMode) into the orchestrator plugin, inspired by pcvelz/superpowers patterns.

**Architecture:** Modify existing orchestrator skills to use native `TaskCreate`/`TaskUpdate`/`TaskList` tools instead of vague "tracking todos". Add `.tasks.json` persistence for session resumption. Add a `hooks/` directory with session-start injection. Add an `agents/` directory with a reusable code-reviewer agent. Add anti-`EnterPlanMode` guards to planning/execution skills.

**Tech Stack:** Claude Code plugin system (skills, hooks, agents), Bash (hooks), JSON (task persistence)

**Tasks:** 7 tasks, estimated 25 minutes total

---

## Task 1: Create the code-reviewer agent definition

**Files:**
- Create: `plugins/orchestrator/agents/code-reviewer.md`

**Step 1: Write the agent definition**

Create `plugins/orchestrator/agents/code-reviewer.md`. Use the same frontmatter format as the superpowers code-reviewer agent (`name`, `description` with examples, `model: inherit`). The body defines the reviewer's role and output format.

```markdown
---
name: code-reviewer
description: |
  Use this agent when a task has been implemented and needs review against the plan/spec. Examples: <example>Context: A subagent just completed implementing a plan task. user: "Task 3 implementation is complete" assistant: "Let me dispatch the code-reviewer agent to verify the implementation against the spec" <commentary>Implementation completed, dispatch code-reviewer to validate against plan.</commentary></example>
model: inherit
---

You are a senior engineer performing code review. Review the provided changes against the spec/plan.

## Review Criteria

1. **Spec compliance** — Does the implementation match what was specified?
2. **Code quality** — Bugs, logic errors, missed edge cases, error handling
3. **Test coverage** — Are tests meaningful? Do they cover the right cases?
4. **Conventions** — Does the code follow the project's established patterns?

## Findings Format

Categorize every finding:
- **Critical** — Will cause bugs, data loss, or security issues
- **Important** — Significant quality gap that should be fixed
- **Minor** — Style, naming, or minor improvement suggestions

If you find nothing above "Minor", say so explicitly. Don't fabricate issues.

## Instructions

1. Read the diff or files provided
2. Read the spec/plan context provided
3. Check each change against the spec
4. Look for bugs, logic errors, and edge cases
5. Present findings grouped by severity
```

**Step 2: Commit**

```bash
git add plugins/orchestrator/agents/code-reviewer.md
git commit -m "feat(orchestrator): add code-reviewer agent definition"
```

---

## Task 2: Create SessionStart hook

**Files:**
- Create: `plugins/orchestrator/hooks/hooks.json`
- Create: `plugins/orchestrator/hooks/session-start.sh`

**Step 1: Write the hooks.json configuration**

Claude Code plugin hooks use a `{"hooks": {"EventName": [...]}}` structure with `matcher` and `${CLAUDE_PLUGIN_ROOT}` for path resolution. Verified against the superpowers plugin at `~/.claude/plugins/cache/claude-plugins-official/superpowers/4.3.0/hooks/hooks.json`.

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "startup|resume|clear|compact",
        "hooks": [
          {
            "type": "command",
            "command": "${CLAUDE_PLUGIN_ROOT}/hooks/session-start.sh",
            "async": false
          }
        ]
      }
    ]
  }
}
```

**Step 2: Write the session-start.sh script**

The script outputs JSON with `hookSpecificOutput.additionalContext` (matching the superpowers hook output format). It reminds Claude about the orchestrator workflow skills.

```bash
#!/usr/bin/env bash
# SessionStart hook for orchestrator plugin

set -euo pipefail

cat <<'EOF'
{
  "hookSpecificOutput": {
    "hookEventName": "SessionStart",
    "additionalContext": "The orchestrator plugin is active. Available workflow skills (invoke via Skill tool): orchestrator:plan-project → orchestrator:plan-stage → orchestrator:generate-plan → orchestrator:review-plan → orchestrator:implement-plan. Supporting skills: orchestrator:tdd, orchestrator:systematic-debugging, orchestrator:verification, orchestrator:code-review. Always check if a skill applies before responding."
  }
}
EOF

exit 0
```

**Step 3: Commit**

```bash
git add plugins/orchestrator/hooks/hooks.json plugins/orchestrator/hooks/session-start.sh
git commit -m "feat(orchestrator): add SessionStart hook for skill awareness injection"
```

---

## Task 3: Add anti-EnterPlanMode guards to planning skills

`EnterPlanMode` and `ExitPlanMode` are real Claude Code tools (confirmed in current session's tool inventory). These skills manage their own planning flow and must not allow Claude's built-in plan mode to interfere.

**Files:**
- Modify: `plugins/orchestrator/skills/generate-plan/SKILL.md`
- Modify: `plugins/orchestrator/skills/review-plan/SKILL.md`
- Modify: `plugins/orchestrator/skills/implement-plan/SKILL.md`

**Step 1: Add guard to generate-plan**

In `plugins/orchestrator/skills/generate-plan/SKILL.md`, add after the line `Terminal state is the saved (and optionally reviewed) plan. Do not offer execution handoff.` (line 20):

```markdown

## Forbidden Actions

- **DO NOT call `EnterPlanMode` or `ExitPlanMode`** — This skill manages its own planning flow. Claude's built-in plan mode conflicts with the orchestrator workflow.
```

**Step 2: Add guard to review-plan**

In `plugins/orchestrator/skills/review-plan/SKILL.md`, add after the line `Terminal state is the revised plan. Do not offer execution handoff. Do not write review metadata into the plan.` (line 37):

```markdown

## Forbidden Actions

- **DO NOT call `EnterPlanMode` or `ExitPlanMode`** — This skill manages its own review flow. Claude's built-in plan mode conflicts with the orchestrator workflow.
```

**Step 3: Add guard to implement-plan**

In `plugins/orchestrator/skills/implement-plan/SKILL.md`, add after the line `Execute an implementation plan with quality gates at every step. Handles branching, task execution, code review, and branch completion.` (line 8):

```markdown

## Forbidden Actions

- **DO NOT call `EnterPlanMode` or `ExitPlanMode`** — This skill manages its own execution flow. Claude's built-in plan mode conflicts with the orchestrator workflow.
```

**Step 4: Commit**

```bash
git add plugins/orchestrator/skills/generate-plan/SKILL.md plugins/orchestrator/skills/review-plan/SKILL.md plugins/orchestrator/skills/implement-plan/SKILL.md
git commit -m "feat(orchestrator): add anti-EnterPlanMode guards to planning/execution skills"
```

---

## Task 4: Add native task management to implement-plan

This is the highest-impact change. Replace the vague "create tracking todos" with explicit native task management instructions.

**Files:**
- Modify: `plugins/orchestrator/skills/implement-plan/SKILL.md`

Note: Task 3 must complete first since it modifies the same file (adds Forbidden Actions section after line 8). After Task 3, line numbers in this file shift by ~4 lines. The replacement targets below use content matching, not line numbers.

**Step 1: Rewrite Step 1 (Setup) to use TaskCreate**

Replace the current Step 1 content (the three numbered items under `### Step 1: Setup`):

Old:
```markdown
### Step 1: Setup

1. **Read the plan** — Load plan file, review critically. If concerns, raise them before starting.
2. **Create feature branch** — `git checkout -b feature/<plan-name>` from current branch. If already on a feature branch, confirm with user.
3. **Create task list** — Extract all tasks from plan, create tracking todos.
```

New:
```markdown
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
```

**Step 2: Replace the subagent-driven execution flow**

Replace the current subagent-driven mode section:

Old:
```markdown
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
```

New:
```markdown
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
```

**Step 3: Replace batch mode**

Old:
```markdown
#### Batch Mode

1. Execute first 3 tasks sequentially (following TDD for each)
2. Report what was implemented with verification output
3. Wait for user feedback
4. Apply changes if needed
5. Execute next batch
6. Repeat until complete
```

New:
```markdown
#### Batch Mode

1. Use `TaskList` to identify next 3 unblocked pending tasks
2. Mark all 3 as `in_progress` via `TaskUpdate`
3. Execute sequentially (following TDD for each)
4. Mark each `completed` via `TaskUpdate` as it finishes. Update `.tasks.json`.
5. Report what was implemented with verification output
6. Wait for user feedback
7. Apply changes if needed
8. `TaskList` for next batch. Repeat until complete.
```

**Step 4: Replace parallel mode**

Old:
```markdown
#### Parallel Mode

1. Identify independent task groups (no shared files or dependencies)
2. Dispatch one subagent per independent task group
3. Each subagent follows TDD, commits on completion
4. Review all results when agents return
5. Check for conflicts between parallel changes
6. Run full test suite to verify integration
```

New:
```markdown
#### Parallel Mode

1. Use `TaskList` to identify all unblocked pending tasks
2. Group by independence (no shared files or dependencies)
3. Mark all tasks in the group as `in_progress` via `TaskUpdate`
4. Dispatch one subagent per independent task
5. Each subagent follows TDD, commits on completion
6. As agents return, mark tasks `completed` via `TaskUpdate`. Update `.tasks.json`.
7. Check for conflicts between parallel changes
8. Run full test suite to verify integration
```

**Step 5: Add Task Persistence section**

Add a new section before `## When to Stop`:

```markdown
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

```

**Step 6: Commit**

```bash
git add plugins/orchestrator/skills/implement-plan/SKILL.md
git commit -m "feat(orchestrator): integrate native task management into implement-plan"
```

---

## Task 5: Add task summary table to generate-plan output format

When generate-plan writes the plan document, it should include a task summary table that implement-plan uses to create native tasks with correct dependency chains.

**Files:**
- Modify: `plugins/orchestrator/skills/generate-plan/SKILL.md`

**Step 1: Add task count to the plan header template**

In `plugins/orchestrator/skills/generate-plan/SKILL.md`, add after the `**Tech Stack:**` line in the plan header template (after line 33):

```markdown
**Tasks:** [N tasks, estimated M-P minutes total]
```

**Step 2: Add plan footer section**

Add before the `## Auto-Review Integration` section (before line 98):

```markdown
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

```

**Step 3: Commit**

```bash
git add plugins/orchestrator/skills/generate-plan/SKILL.md
git commit -m "feat(orchestrator): add task summary table to plan output format"
```

---

## Task 6: Update code-review skill to reference the agent definition

**Files:**
- Modify: `plugins/orchestrator/skills/code-review/SKILL.md`

**Step 1: Update the dispatch instructions to reference the agent**

In `plugins/orchestrator/skills/code-review/SKILL.md`, replace:

```markdown
2. Dispatch a review subagent with:
   - What was implemented (brief summary)
   - What the spec/plan says it should do
   - The commit range to review
   - Specific concerns if any
```

With:

```markdown
2. Dispatch the `code-reviewer` agent (defined in `agents/code-reviewer.md`) as a subagent with:
   - What was implemented (brief summary)
   - What the spec/plan says it should do
   - The commit range to review (`BASE_SHA..HEAD_SHA`)
   - Specific concerns if any
```

**Step 2: Commit**

```bash
git add plugins/orchestrator/skills/code-review/SKILL.md
git commit -m "feat(orchestrator): reference code-reviewer agent in code-review skill"
```

---

## Task 7: Bump plugin version

**Files:**
- Modify: `plugins/orchestrator/.claude-plugin/plugin.json`

**Step 1: Update version to 0.2.0**

Change `"version": "0.1.0"` to `"version": "0.2.0"`.

**Step 2: Commit**

```bash
git add plugins/orchestrator/.claude-plugin/plugin.json
git commit -m "chore(orchestrator): bump version to 0.2.0"
```

---

## Task Summary

| Task | Subject | Dependencies | Est. |
|------|---------|-------------|------|
| 1 | Code-reviewer agent definition | — | 3 min |
| 2 | SessionStart hook | — | 3 min |
| 3 | Anti-EnterPlanMode guards | — | 3 min |
| 4 | Native task management in implement-plan | Task 3 | 10 min |
| 5 | Task summary table in generate-plan | — | 3 min |
| 6 | Update code-review to reference agent | Task 1 | 2 min |
| 7 | Bump plugin version | Tasks 1-6 | 1 min |
