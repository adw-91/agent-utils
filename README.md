# agent-utils

Portable Claude Code toolkit — skills, plugins, and MCP configurations. Primarily for my own use but free for anyone to use.

## Structure

- `plugins/` — Installable Claude Code plugins
- `skills/` — Standalone skills (symlink or copy to `~/.claude/skills/`)
- `hooks/` — Reusable hook scripts for quality gates
- `mcp/` — MCP server configurations

## Plugins

### orchestrator

Structured development workflow. Inspired by and developed from superpowers by Jesse Vincent (https://github.com/obra/superpowers)

**Workflow:**
- `/design` — Collaborative design from idea to approved spec (scales from full project to single feature)
- `/generate-plan` — Turn approved design into implementation plan with acceptance criteria
- `/review-plan` — Critical plan evaluation (4-lens review)
- `/implement-plan` — Execute plan with TDD, code review, and worktree-isolated parallelism

**Supporting:** `/tdd`, `/systematic-debugging`

**Agent:** `code-reviewer` — Senior engineer code review (dispatch via Task tool)

```
/design → /generate-plan → /review-plan → /implement-plan
```

Plans define behavior and acceptance criteria. Implementing agents write the code (TDD).

## Standalone Skills

Skills in `skills/` — copy or symlink to `~/.claude/skills/` for global availability:

- **`/dotnet-scaffold`** — Interactive .NET solution scaffolding with projects, references, packages, git commits
- **`/port-to <language>`** — Port code from any language to any target with analysis/research subagents and feature parity verification (e.g., `/port-to rust`, `/port-to node.js`)

## Hooks

Reusable hook scripts in `hooks/`:

- **`cargo-pre-push.py`** — Blocks `git push` in Rust projects unless `cargo fmt --check` and `cargo clippy -- -D warnings` pass. Configure in project `.claude/settings.local.json` or `~/.claude/settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python \"C:/Users/<you>/Documents/Code/agent-utils/hooks/cargo-pre-push.py\""
          }
        ]
      }
    ]
  }
}
```
