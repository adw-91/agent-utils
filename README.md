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
- `/plan-project` - Plan a project in stages
- `/plan-stage` — Collaboratively turn project plan stages into implementation plans
- `/generate-plan` — (Called automatically after stage plan) Spec to TDD implementation plan 
- `/review-plan` — (Called automatically after generate plan) Critical plan evaluation (7-lens review)
- `/implement-plan` — Execute plan with quality gates

**Workflow:** 

```
/plan-project
## for each stage:
    → plan-stage
    → implement-plan
```

