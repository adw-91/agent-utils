# agent-utils

Portable Claude Code toolkit — skills, plugins, and MCP configurations.

## Structure

- `skills/` — Standalone skills (symlink or copy to `~/.claude/skills/`)
- `plugins/` — Installable Claude Code plugins
- `mcp/` — MCP server configurations

## Plugins

### orchestrator

Structured development workflow for orchestrated AI development.

**Install:** `claude plugin add ./plugins/orchestrator`

**Commands:**
- `/orchestrator:concept` — Collaborative design from idea to approved spec
- `/orchestrator:generate-plan` — Spec to TDD implementation plan (auto-reviews)
- `/orchestrator:review-plan` — Critical plan evaluation (7-lens review)
- `/orchestrator:implement-plan` — Execute plan with quality gates

**Workflow:** `concept → generate-plan → review-plan → implement-plan`

Each step is self-contained — you control when to move to the next.
