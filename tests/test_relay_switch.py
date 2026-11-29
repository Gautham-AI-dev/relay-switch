#!/usr/bin/env python3
"""Zero-dependency self-verification test suite for RelaySwitch v1.1.0."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "relay_switch.py"


class TestRelaySwitch(unittest.TestCase):
    def _run(self, *args):
        return subprocess.run(
            [sys.executable, "-I", str(SCRIPT), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_init_creates_templates_without_overwriting(self):
        with tempfile.TemporaryDirectory() as td:
            res = self._run("init", td)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertEqual(sorted(json.loads(res.stdout)["created"]), ["AGENTS.md", "STATUS.md"])
            res2 = self._run("init", td)
            self.assertEqual(res2.returncode, 0)
            self.assertEqual(json.loads(res2.stdout)["created"], [])

    def test_validate_rejects_unfilled_template_placeholders(self):
        with tempfile.TemporaryDirectory() as td:
            self._run("init", td)
            res = self._run("validate", str(Path(td) / "STATUS.md"))
            self.assertEqual(res.returncode, 1)
            data = json.loads(res.stdout)
            self.assertFalse(data["ok"])
            self.assertIn("Goal", data["missing_or_placeholder"])

    def test_render_and_validate_roundtrip_passes(self):
        with tempfile.TemporaryDirectory() as td:
            out_md = Path(td) / "STATUS.md"
            r1 = self._run(
                "render", "--project", "demo-app", "--agent", "Claude Code",
                "--goal", "Launch Shop 1", "--branch", "main @ 1234567",
                "--check", "unittest 5/5 pass", "--blocker", "None",
                "--next", "Publish release tag", "--out", str(out_md),
            )
            self.assertEqual(r1.returncode, 0, r1.stderr)
            r2 = self._run("validate", str(out_md))
            self.assertEqual(r2.returncode, 0, r2.stdout)
            self.assertTrue(json.loads(r2.stdout)["ok"])

    def test_validate_missing_file_exits_two(self):
        res = self._run("validate", "/nonexistent_status_file_xyz.md")
        self.assertEqual(res.returncode, 2)

    def test_bash_wrapper_syntax_valid(self):
        sh_path = ROOT / "scripts" / "sync-channel.sh"
        self.assertTrue(sh_path.is_file())
        if sys.platform != "win32":
            r = subprocess.run(["bash", "-n", str(sh_path)], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == "__main__":
    unittest.main()
