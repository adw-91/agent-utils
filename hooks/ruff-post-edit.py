"""
PostToolUse hook: auto-format and lint Python files with ruff after Edit/Write.

Runs ruff format and ruff check --fix on any .py file after it's edited or written.
Install by adding to your project's .claude/settings.local.json or ~/.claude/settings.json.

Configuration example (settings.json):
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python \"<path-to>/ruff-post-edit.py\""
          }
        ]
      }
    ]
  }
}
"""

import json
import subprocess
import sys


def main():
    data = json.load(sys.stdin)
    file_path = data.get("tool_input", {}).get("file_path", "")
    if not file_path.endswith(".py"):
        return
    subprocess.run([sys.executable, "-m", "ruff", "format", file_path])
    subprocess.run([sys.executable, "-m", "ruff", "check", "--fix", file_path])


if __name__ == "__main__":
    main()
