---
name: relay-switch
description: Cross-agent handoff protocol and CLI for switching between Claude Code, OpenAI Codex, Google Antigravity, Cursor, and OpenCode without losing project state when usage limits hit mid-task.
version: 1.1.0
license: MIT
author: Gautham-AI-dev (vibeaitools.pro)
---

# RelaySwitch (`relay-switch` v1.1.0)

**RelaySwitch** (Shop 1 Free Tool on `vibeaitools.pro`) ensures zero context loss when switching AI coding agents mid-task on Windows, macOS, or Linux.

## Quickstart (60 Seconds, Zero Dependencies)

```bash
python3 scripts/relay_switch.py init /path/to/your/repo
python3 scripts/relay_switch.py validate /path/to/your/repo/STATUS.md
```

## Universal Handoff Prompt (Paste into the Next Agent)

> Pick up from `STATUS.md`. Confirm the active Git branch and working tree (`git status --short --branch`), review staged and unstaged changes, and continue from the Exact Next Step. Update `STATUS.md` after the next verified milestone.
