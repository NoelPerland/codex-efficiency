import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.target = self.home / "AGENTS.md"

    def invoke(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("defaults.py")), *args],
            env={**os.environ, "CODEX_HOME": str(self.home)},
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout

    def test_preview_then_install_twice(self):
        self.invoke()
        self.assertFalse(self.target.exists())
        self.invoke("--apply")
        original = self.target.read_bytes()
        self.assertIn(b"codex-efficiency:begin", original)
        self.assertIn("Already configured", self.invoke("--apply"))
        self.assertEqual(self.target.read_bytes(), original)
        self.assertFalse(list(self.home.glob("*.bak-*")))

    def test_backup_and_update(self):
        original = b"custom\r\n<!-- codex-efficiency:begin -->old<!-- codex-efficiency:end -->\r\ntail"
        self.target.write_bytes(original)
        self.invoke("--apply")
        updated = self.target.read_bytes()
        self.assertTrue(updated.startswith(b"custom\r\n") and updated.endswith(b"\r\ntail"))
        self.assertNotIn(b"-->old", updated)
        backup, = self.home.glob("*.bak-*")
        self.target.write_bytes(backup.read_bytes())
        self.assertEqual(self.target.read_bytes(), original)

    def test_reject_incomplete_block(self):
        original = b"custom\n<!-- codex-efficiency:begin -->"
        self.target.write_bytes(original)
        self.invoke("--apply", success=False)
        self.assertEqual(self.target.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
