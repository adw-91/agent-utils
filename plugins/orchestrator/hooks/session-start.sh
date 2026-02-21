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
