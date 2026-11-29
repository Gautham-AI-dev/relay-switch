# RelaySwitch (`relay-switch` v1.1.0)

**Part of `vibeaitools.pro` — Shop 1: Free Tools (`$0` MIT)**

Zero-dependency cross-agent handoff protocol and CLI (`Windows`, `macOS`, `Linux`) for seamless **Claude Code <-> OpenAI Codex <-> Google Antigravity <-> Cursor <-> OpenCode** transitions when usage limits hit mid-task.

## Included Files
- `SKILL.md` — Agent-native skill cartridge.
- `scripts/relay_switch.py` — Cross-OS Python 3.10+ stdlib CLI (`init`, `validate`, `render`).
- `scripts/sync-channel.sh` — macOS/Linux Bash wrapper.
- `scripts/sync-channel.ps1` — Windows PowerShell wrapper.
- `templates/AGENTS.template.md` & `templates/STATUS.template.md` — 5-field handoff contract templates.
- `tests/test_relay_switch.py` — Self-verification test suite (`python -I -m unittest discover -s tests -v`).
