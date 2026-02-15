# agent-utils

Portable Claude Code toolkit — skills, plugins, and MCP configurations. Primarily for my own use but free for anyone to use.

## Structure

- `skills/` — Standalone skills (symlink or copy to `~/.claude/skills/`)
- `plugins/` — Installable Claude Code plugins
- `mcp/` — MCP server configurations

## Plugins

### orchestrator

Structured development workflow for orchestrated AI development. Inspired by and developed from superpowers by Jesse Vincent (https://github.com/obra/superpowers)

**Commands:**
- `/design` — Collaborative design from idea to approved spec
- `/generate-plan` — Spec to TDD implementation plan (auto-reviews)
- `/review-plan` — Critical plan evaluation (7-lens review)
- `/implement-plan` — Execute plan with quality gates

**Workflow:** `design → generate-plan → review-plan → implement-plan`

Each step is self-contained — you control when to move to the next.
