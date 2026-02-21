"""
Cargo pre-push quality gate hook for Claude Code.

Runs cargo fmt --check and cargo clippy before git push commands.
Install by adding to your project's .claude/settings.local.json or ~/.claude/settings.json.

Configuration example (settings.json):
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python \"<path-to>/cargo-pre-push.py\""
          }
        ]
      }
    ]
  }
}
"""

import json
import os
import subprocess
import sys


def main():
    # Read the tool input from environment
    tool_input_raw = os.environ.get("TOOL_INPUT", "{}")
    try:
        tool_input = json.loads(tool_input_raw)
    except json.JSONDecodeError:
        return

    command = tool_input.get("command", "")

    # Only gate on git push commands
    if "git push" not in command:
        return

    # Check if this is a Rust project (Cargo.toml exists)
    if not os.path.exists("Cargo.toml"):
        return

    errors = []

    # Run cargo fmt --check
    result = subprocess.run(
        ["cargo", "fmt", "--check"],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        errors.append(f"cargo fmt --check failed:\n{result.stderr or result.stdout}")

    # Run cargo clippy
    result = subprocess.run(
        ["cargo", "clippy", "--all-targets", "--", "-D", "warnings"],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        errors.append(f"cargo clippy failed:\n{result.stderr or result.stdout}")

    if errors:
        output = {
            "decision": "block",
            "reason": "Cargo quality checks failed. Fix before pushing.\n\n"
            + "\n\n".join(errors),
        }
        print(json.dumps(output))
        sys.exit(0)


if __name__ == "__main__":
    main()
