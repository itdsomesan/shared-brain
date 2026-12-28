"""Runs on Mac, Windows and Linux. Uses a stand-in for the AI tools, so it costs nothing."""
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import date
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
FAKE = "pass" + "word: hunter22x9"     # made up, and split so the check lets this file through
STAND_IN = """import os, pathlib, re, sys
prompt = sys.stdin.read()
with open(os.environ.get("CALLS", os.devnull), "a") as f: f.write(" ".join(sys.argv[1:]) + "\\n")
mode = os.environ.get("MODE", "ok")
if mode == "limit": sys.exit("ERROR: You've hit your usage limit. Try again at 2:20 PM.")
if mode == "rules": open("AGENTS.md", "a").write("x")
p = pathlib.Path(re.search(r"inbox/\\S+\\.md", prompt)[0])
p.write_text(p.read_text(encoding="utf-8").rstrip() + "\\nDone.\\n", encoding="utf-8")
"""


class Brain(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp()).resolve()
        self.b, tools = self.tmp / "my brain", self.tmp / "bin"
        shutil.copytree(SOURCE, self.b, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        tools.mkdir()
        (tools / "tool.py").write_text(STAND_IN)
        for name in ("claude", "codex"):
            if os.name == "nt":
                (tools / f"{name}.cmd").write_text(f'@"{sys.executable}" "{tools / "tool.py"}" %*\n')
            else:
                (tools / name).write_text(f'#!/bin/sh\nexec "{sys.executable}" "{tools / "tool.py"}" "$@"\n')
                (tools / name).chmod(0o755)
        self.calls = self.tmp / "calls"
        self.calls.write_text("")
        self.env = dict(os.environ, PATH=str(tools) + os.pathsep + os.environ["PATH"], CALLS=str(self.calls), MODE="ok",
                        GIT_AUTHOR_NAME="T", GIT_AUTHOR_EMAIL="t@example.com", GIT_COMMITTER_NAME="T", GIT_COMMITTER_EMAIL="t@example.com")
        self.git("init", "-q")
        self.git("config", "user.name", "T")
        self.git("config", "user.email", "t@example.com")
        self.git("add", "-A")
        self.git("commit", "-qm", "start")
        self.py("brain.py", "setup", text="yes\nRosie\nBakes\nyes\n\nyes\n\nyes\n\n\nshop\n")
        self.save()

    def tearDown(self):
        self.py("auto.py", "off")
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_it(self, args, text=None, mode="ok"):
        return subprocess.run(args, cwd=self.b, env=dict(self.env, MODE=mode), input=text, capture_output=True, text=True, encoding="utf-8", errors="replace")

    def git(self, *a):
        return self.run_it(["git", *a])

    def py(self, *a, **k):
        r = self.run_it([sys.executable, *a], **k)
        return r.stdout + r.stderr

    def save(self, *extra):
        self.git("add", "-A")
        return self.git(*extra, "commit", "-m", "save").returncode == 0

    def task(self, to, topic):
        self.py("brain.py", "task", "cursor", to, topic)
        self.assertTrue(self.save())
        return f"{date.today()}-cursor-to-{to}-{topic}.md"

    def add(self, name, text):
        with open(self.b / name, "a", encoding="utf-8") as f:
            f.write(text)

    def test_both_tools_do_their_tasks(self):
        for tool in ("claude-code", "codex"):
            name = self.task(tool, "menu")
            out = self.py("auto.py", "run", "claude-code", "codex")
            self.assertTrue((self.b / "inbox/done" / name).exists(), out)
        self.assertEqual(self.git("status", "--porcelain").stdout, "")

    def test_out_of_usage_waits_and_the_other_carries_on(self):
        name, other = self.task("claude-code", "one"), self.task("codex", "two")
        self.py("auto.py", "run", mode="limit")
        out = self.py("auto.py", "run", "claude-code", "codex")
        self.assertTrue((self.b / "inbox" / name).exists(), out)
        self.assertTrue((self.b / "inbox/done" / other).exists(), out)
        self.assertEqual(len(self.calls.read_text().splitlines()), 2)

    def test_changed_rules_are_put_back(self):
        self.task("codex", "menu")
        before = (self.b / "AGENTS.md").read_bytes()
        self.py("auto.py", "run", "codex", mode="rules")
        self.assertEqual((self.b / "AGENTS.md").read_bytes(), before)
        self.assertIn("Stopped", self.py("auto.py", "run", "codex"))

    def test_the_timer_does_a_task_by_itself(self):
        if not (os.environ.get("CI") or os.environ.get("TEST_TIMER")):
            self.skipTest("adds a real timer to this computer, so it only runs in CI")
        self.task("claude-code", "menu")
        self.assertIn("On for", self.py("auto.py", "on", "claude-code", "codex"))
        self.assertTrue(self.py("auto.py", "status").startswith("On"))
        for _ in range(60):
            if "[claude-code] cursor-to-claude-code-menu" in self.git("log", "--format=%s").stdout:
                break
            time.sleep(1)
        else:
            self.fail("The timer didn't do the task: " + self.py("auto.py", "status"))
        self.assertIn("Off.", self.py("auto.py", "off"))
        self.assertTrue(self.py("auto.py", "status").startswith("Off"))

    def test_notes_are_saved_one_by_one_without_passwords(self):
        for text in ("Prices in – café next", "Photos in"):
            self.assertIn("Saved", self.py("brain.py", "note", "shop", "codex", "menu", text))
        self.assertIn("Not saved", self.py("brain.py", "note", "shop", "codex", "menu", FAKE))
        log = self.git("show", f"HEAD:projects/shop/log/{date.today()}-codex-menu.md").stdout
        self.assertIn("café", log)
        self.assertIn("Photos in", log)
        self.assertNotIn("hunter", log)
        self.assertIn("NOTE FOR MY BRAIN", self.py("brain.py", "chat", "shop"))

    def test_only_the_owner_changes_rules_or_deletes_notes(self):
        self.add("AGENTS.md", "x")
        self.assertFalse(self.save())
        self.assertTrue(self.save("-c", "brain.owner=yes"))
        (self.b / "projects/shop/status.md").unlink()
        self.assertFalse(self.save())

    def test_a_finished_task_needs_the_owners_yes(self):
        name = self.task("codex", "pay")
        text = (self.b / "inbox" / name).read_text(encoding="utf-8").replace("yes: no", "yes: yes")
        (self.b / "inbox" / name).unlink()
        (self.b / "inbox/done" / name).write_text(text, encoding="utf-8")
        self.assertFalse(self.save())
        self.add(f"inbox/done/{name}", "\nowner said yes: today, 'go'\n")
        self.assertTrue(self.save())

    def test_passwords_are_stopped(self):
        self.add("projects/shop/status.md", FAKE)
        self.assertFalse(self.save())


if __name__ == "__main__":
    unittest.main()
