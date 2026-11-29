#!/usr/bin/env python3
"""RelaySwitch (relay_switch.py) — Cross-OS Dual-Agent Handoff CLI (vibeaitools.pro)."""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import re
import subprocess
import sys
from pathlib import Path

REQUIRED_FIELDS = [
    ("Goal", r"^- \*\*Goal:\*\*\s*(.+)$"),
    ("Branch / HEAD", r"^- \*\*Branch / HEAD:\*\*\s*(.+)$"),
    ("Last Passing Check", r"^- \*\*Last Passing Check:\*\*\s*(.+)$"),
    ("Blocker", r"^- \*\*Blocker:\*\*\s*(.+)$"),
    ("Exact Next Step", r"^- \*\*Exact Next Step:\*\*\s*(.+)$"),
]
PLACEHOLDER_RE = re.compile(r"^`?<[^>]+>`?$")


def _git_branch_head(repo: Path) -> str:
    try:
        br = subprocess.check_output(["git", "-C", str(repo), "branch", "--show-current"], text=True, stderr=subprocess.DEVNULL).strip()
        sha = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "--short", "HEAD"], text=True, stderr=subprocess.DEVNULL).strip()
        return f"{br or 'detached'} @ {sha}" if sha else "uncommitted"
    except Exception:
        return "not-a-git-repo"


def cmd_init(target: Path, force: bool = False) -> int:
    if not target.is_dir():
        sys.stderr.write(f"ERROR: directory not found: {target}\n")
        return 2
    tpl_dir = Path(__file__).resolve().parent.parent / "templates"
    now = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    created = []
    for src_name, dst_name in [("AGENTS.template.md", "AGENTS.md"), ("STATUS.template.md", "STATUS.md")]:
        dst = target / dst_name
        if dst.exists() and not force:
            continue
        txt = (tpl_dir / src_name).read_text(encoding="utf-8")
        txt = (
            txt.replace("<PROJECT_NAME>", target.name)
            .replace("<PROJECT_PATH>", str(target))
            .replace("<YYYY-MM-DD HH:mm>", now)
            .replace("<branch-name @ commit-sha>", _git_branch_head(target))
        )
        dst.write_text(txt, encoding="utf-8", newline="\n")
        created.append(dst_name)
    print(json.dumps({"ok": True, "target": str(target), "created": created}))
    return 0


def validate_status_text(text: str) -> tuple[bool, list[str]]:
    missing: list[str] = []
    lines = text.splitlines()
    for label, pattern in REQUIRED_FIELDS:
        rx = re.compile(pattern)
        found = None
        for line in lines:
            m = rx.match(line.strip())
            if m:
                found = m.group(1).strip()
                break
        if not found or PLACEHOLDER_RE.match(found):
            missing.append(label)
    return (len(missing) == 0), missing


def cmd_validate(status_file: Path) -> int:
    if not status_file.is_file():
        sys.stderr.write(f"ERROR: status file not found: {status_file}\n")
        return 2
    ok, missing = validate_status_text(status_file.read_text(encoding="utf-8"))
    print(json.dumps({"ok": ok, "file": str(status_file), "missing_or_placeholder": missing}))
    return 0 if ok else 1


def cmd_render(args: argparse.Namespace) -> int:
    now = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    md = (
        f"# {args.project} — Dual-Agent Handoff (`STATUS.md`)\n\n"
        f"- **Last Active Agent:** `{args.agent}`\n"
        f"- **Last Updated:** `{now}`\n\n"
        f"## 1. Handoff Snapshot\n\n"
        f"- **Goal:** {args.goal}\n"
        f"- **Branch / HEAD:** `{args.branch}`\n"
        f"- **Last Passing Check:** `{args.check}`\n"
        f"- **Blocker:** {args.blocker}\n"
        f"- **Exact Next Step:** {args.next}\n"
    )
    ok, missing = validate_status_text(md)
    if not ok:
        print(json.dumps({"ok": False, "missing_or_placeholder": missing}))
        return 1
    if args.out:
        Path(args.out).write_text(md, encoding="utf-8", newline="\n")
        print(json.dumps({"ok": True, "written": args.out}))
    else:
        print(md)
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="RelaySwitch — Cross-Agent 5-Field Handoff CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Initialize AGENTS.md and STATUS.md in a project")
    p_init.add_argument("target", help="Project directory path")
    p_init.add_argument("--force", action="store_true", help="Overwrite existing AGENTS.md / STATUS.md")

    p_val = sub.add_parser("validate", help="Validate 5 mandatory handoff fields in STATUS.md")
    p_val.add_argument("status_file", help="Path to STATUS.md")

    p_ren = sub.add_parser("render", help="Render a validated 5-field STATUS.md")
    p_ren.add_argument("--project", required=True)
    p_ren.add_argument("--agent", required=True)
    p_ren.add_argument("--goal", required=True)
    p_ren.add_argument("--branch", required=True)
    p_ren.add_argument("--check", required=True)
    p_ren.add_argument("--blocker", default="None")
    p_ren.add_argument("--next", required=True)
    p_ren.add_argument("--out", default="")

    args = p.parse_args(argv)
    if args.cmd == "init":
        return cmd_init(Path(args.target), force=args.force)
    if args.cmd == "validate":
        return cmd_validate(Path(args.status_file))
    return cmd_render(args)


if __name__ == "__main__":
    sys.exit(main())
