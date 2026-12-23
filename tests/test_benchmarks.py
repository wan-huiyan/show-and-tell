#!/usr/bin/env python3
"""The benchmark scripts on damaged input, with a stand-in `claude`: no model is called."""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


class Benchmarks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = pathlib.Path(temp.name) / "a copy"
        for folder in ("benchmarks", "references"):
            shutil.copytree(ROOT / folder, self.root / folder, ignore=shutil.ignore_patterns("results", "__pycache__"))
        self.key = self.root / "benchmarks/answer-key.json"

    def script(self, name, **env):
        return subprocess.run([sys.executable, "-B", str(self.root / "benchmarks" / name)],
                              env=dict(os.environ, **env), capture_output=True, text=True, timeout=60)

    def fake_claude(self, body):
        folder = self.root / "bin"
        folder.mkdir()
        (folder / "claude").write_text(f"#!{sys.executable}\n{body}\n")
        (folder / "claude").chmod(0o755)
        return {"PATH": f"{folder}{os.pathsep}{os.environ['PATH']}"}

    def test_the_committed_key_is_valid(self):
        self.assertEqual(self.script("validate.py").returncode, 0)

    def test_a_key_of_the_wrong_shape_could_not_be_checked(self):
        good = json.loads(self.key.read_text())
        no_id = json.loads(self.key.read_text())
        del no_id["01-checkout-button"]["slips"][0]["id"]
        for bad in ([1], {**good, "01-checkout-button": 5}, no_id):
            self.key.write_text(json.dumps(bad))
            r = self.script("validate.py")
            self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
            self.assertIn("could not check", r.stdout)

    def test_a_changed_quote_is_a_mismatch(self):
        self.key.write_text(self.key.read_text().replace("solved 61% of chats", "solved 62% of chats"))
        self.assertEqual(self.script("validate.py").returncode, 1)

    def test_all_ten_calls_are_saved(self):
        env = self.fake_claude("import json; print(json.dumps({'result': 'ok', 'usage': {}}))")
        r = self.script("run.py", **env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(len(list((self.root / "benchmarks/results").glob("*.md"))), 10)

    def test_a_call_that_hangs_is_a_failure_with_nothing_saved(self):
        env = self.fake_claude("import time; time.sleep(30)")
        r = self.script("run.py", BENCHMARK_TIMEOUT="1", **env)
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        self.assertIn("TimeoutExpired", r.stdout)
        self.assertEqual(list((self.root / "benchmarks/results").glob("*.md")), [])


if __name__ == "__main__":
    unittest.main()
