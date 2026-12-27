"""Tests for kit/scripts/guard.py, run against real temporary git repositories."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "kit" / "scripts" / "guard.py"
CONFIG = ".claude/protected-paths"


class GuardTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Path(self._tmp.name) / "repo"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "test@example.com")
        self.git("config", "user.name", "Test")
        self.write(CONFIG, "# comment\ntests/acceptance/\n*.lock\nclosed: ci/\nclosed: tests/acceptance/**/conftest.py\n")
        self.write("tests/acceptance/test_login.py", "assert True\n")
        self.write("tests/unit/test_login.py", "assert True\n")
        self.write("src/app.py", "x = 1\n")
        self.write("deps.lock", "a==1\n")
        self.write("ci/check.yml", "on: push\n")
        self.commit("base")

    def git(self, *args, cwd=None, date=None):
        env = {**os.environ, "GIT_COMMITTER_DATE": date} if date else None
        return subprocess.run(
            ["git", *args], cwd=cwd or self.repo, check=True, capture_output=True, text=True, env=env
        ).stdout.strip()

    def write(self, path, text):
        file = self.repo / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text)

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)

    def hook(self, path, key="file_path", tool="Edit", **env):
        event = {"cwd": str(self.repo), "tool_name": tool, "tool_input": {key: str(path)}}
        return subprocess.run(
            [sys.executable, str(GUARD), "hook"],
            input=json.dumps(event), capture_output=True, text=True, cwd=self.repo,
            env={**os.environ, **env},
        )

    def diff(self, base="main", head="HEAD"):
        return subprocess.run(
            [sys.executable, str(GUARD), "diff", base, head],
            capture_output=True, text=True, cwd=self.repo,
        )

    # Hook

    def test_hook_blocks_committed_protected_file(self):
        result = self.hook(self.repo / "tests/acceptance/test_login.py")
        self.assertEqual(result.returncode, 2)
        self.assertIn("tests/acceptance/test_login.py is protected", result.stderr)

    def test_hook_allows_ordinary_code_and_unit_tests(self):
        for path in ("src/app.py", "tests/unit/test_login.py"):
            self.assertEqual(self.hook(self.repo / path).returncode, 0, path)

    def test_hook_allows_drafting_a_new_protected_file_until_commit(self):
        path = self.repo / "tests/acceptance/new/test_signup.py"
        self.assertEqual(self.hook(path, tool="Write").returncode, 0)
        self.write("tests/acceptance/new/test_signup.py", "draft\n")
        self.assertEqual(self.hook(path).returncode, 0)
        self.commit("lock")
        self.assertEqual(self.hook(path).returncode, 2)

    def test_hook_blocks_relative_and_dotted_paths(self):
        for path in ("tests/acceptance/test_login.py", "src/../tests/acceptance/test_login.py"):
            self.assertEqual(self.hook(path).returncode, 2, path)

    def test_hook_blocks_symlink_to_protected_file(self):
        os.symlink("../tests/acceptance/test_login.py", self.repo / "src/link.py")
        self.assertEqual(self.hook(self.repo / "src/link.py").returncode, 2)

    def test_hook_protects_its_own_config_and_ignores_uncommitted_edits(self):
        self.assertEqual(self.hook(self.repo / CONFIG).returncode, 2)
        self.write(CONFIG, "")
        self.assertEqual(self.hook(self.repo / "tests/acceptance/test_login.py").returncode, 2)

    def test_hook_covers_notebooks(self):
        self.write("tests/acceptance/check.ipynb", "{}")
        self.commit("notebook")
        path = self.repo / "tests/acceptance/check.ipynb"
        self.assertEqual(self.hook(path, "notebook_path", "NotebookEdit").returncode, 2)

    def test_hook_works_in_a_worktree(self):
        tree = Path(self._tmp.name) / "tree"
        self.git("worktree", "add", "-q", str(tree), "-b", "task")
        self.assertEqual(self.hook(tree / "tests/acceptance/test_login.py").returncode, 2)

    def test_hook_does_nothing_without_config_or_git(self):
        outside = Path(self._tmp.name) / "notes.txt"
        self.assertEqual(self.hook(outside).returncode, 0)
        self.git("rm", "-q", CONFIG)
        self.git("commit", "-q", "-m", "no config")
        self.assertEqual(self.hook(self.repo / "tests/acceptance/test_login.py").returncode, 0)

    def test_hook_blocks_when_git_refuses_the_repository(self):
        path = self.repo / "tests/acceptance/test_login.py"
        result = self.hook(path, GIT_TEST_ASSUME_DIFFERENT_OWNER="1")
        self.assertEqual(result.returncode, 2)
        self.assertIn("can't read this repository", result.stderr)

    # Merge check

    def test_diff_allows_code_and_new_protected_files(self):
        self.git("checkout", "-q", "-b", "task")
        self.write("src/app.py", "x = 2\n")
        self.write("tests/acceptance/test_more.py", "assert True\n")
        self.commit("work")
        self.assertEqual(self.diff().returncode, 0)

    def test_diff_blocks_edit_delete_and_rename(self):
        steps = {
            "edit": lambda: self.write("tests/acceptance/test_login.py", "pass\n"),
            "delete": lambda: self.git("rm", "-q", "tests/acceptance/test_login.py"),
            "rename": lambda: self.git("mv", "tests/acceptance/test_login.py", "src/old.py"),
        }
        for name, change in steps.items():
            with self.subTest(name):
                self.git("checkout", "-q", "-B", name, "main")
                change()
                self.commit(name)
                result = self.diff()
                self.assertEqual(result.returncode, 2)
                self.assertIn("tests/acceptance/test_login.py", result.stderr)

    def test_diff_uses_the_base_config(self):
        self.git("checkout", "-q", "-b", "task")
        self.write(CONFIG, "")
        self.write("tests/acceptance/test_login.py", "pass\n")
        self.commit("switch it off")
        result = self.diff()
        self.assertEqual(result.returncode, 2)
        self.assertIn(CONFIG, result.stderr)
        self.assertIn("tests/acceptance/test_login.py", result.stderr)

    def test_diff_sees_protected_edit_next_to_a_rename(self):
        self.git("checkout", "-q", "-b", "task")
        self.git("mv", "src/app.py", "src/main.py")
        self.write("tests/acceptance/test_login.py", "pass\n")
        self.commit("rename and edit")
        result = self.diff()
        self.assertEqual(result.returncode, 2)
        self.assertIn("tests/acceptance/test_login.py", result.stderr)

    def test_diff_ignores_changes_made_on_main_meanwhile(self):
        self.git("checkout", "-q", "-b", "task")
        self.write("src/app.py", "x = 3\n")
        self.commit("work")
        self.git("checkout", "-q", "main")
        self.write("tests/acceptance/test_login.py", "assert 1\n")
        self.commit("approved change")
        self.assertEqual(self.diff("main", "task").returncode, 0)

    def test_diff_blocks_new_files_only_where_closed(self):
        self.git("checkout", "-q", "-b", "task")
        self.write("ci/new.yml", "on: pull_request\n")
        self.write("tests/acceptance/conftest.py", "")
        self.write("tests/acceptance/api/conftest.py", "")
        self.write("tests/acceptance/test_more.py", "assert True\n")
        self.write("tests/unit/conftest.py", "")
        self.commit("work")
        result = self.diff()
        self.assertEqual(result.returncode, 2)
        self.assertEqual(
            [line for line in result.stderr.splitlines() if line.startswith("added")],
            [
                "added: ci/new.yml",
                "added: tests/acceptance/api/conftest.py",
                "added: tests/acceptance/conftest.py",
            ],
        )

    def test_closed_files_are_locked_too(self):
        self.assertEqual(self.hook(self.repo / "ci/check.yml").returncode, 2)
        self.git("checkout", "-q", "-b", "task")
        self.write("ci/check.yml", "on: never\n")
        self.commit("edit")
        self.assertEqual(self.diff().returncode, 2)

    def test_diff_sees_a_revert_hidden_by_a_second_merge_base(self):
        # git lists the newest merge base first, so try both orders.
        for name, side_date in {"older": "2026-01-01T00:00Z", "newer": "2026-03-01T00:00Z"}.items():
            with self.subTest(name):
                main, side, task = f"{name}-main", f"{name}-side", f"{name}-task"
                self.git("checkout", "-q", "-b", side, "main")
                self.write("src/side.py", "y = 1\n")
                self.git("add", "-A")
                self.git("commit", "-q", "-m", "side", date=side_date)
                self.git("checkout", "-q", "-b", main, "main")
                self.write("tests/acceptance/test_login.py", "assert strict\n")
                self.git("add", "-A")
                self.git("commit", "-q", "-m", "approved change", date="2026-02-01T00:00Z")
                approved = self.git("rev-parse", "HEAD")
                self.git("merge", "-q", "--no-ff", "-m", "merge side", side)
                self.git("checkout", "-q", "-b", task, side)
                self.git("merge", "-q", "--no-commit", approved)
                self.git("checkout", "-q", side, "--", "tests/acceptance/test_login.py")
                self.git("commit", "-q", "-m", "merge, but keep the old test")
                self.assertEqual(len(self.git("merge-base", "--all", main, task).split()), 2)
                result = self.diff(main, task)
                self.assertEqual(result.returncode, 2)
                self.assertIn("changed: tests/acceptance/test_login.py", result.stderr)

    def test_diff_fails_loudly_on_a_conflict(self):
        self.git("checkout", "-q", "-b", "task")
        self.write("src/app.py", "x = 2\n")
        self.commit("work")
        self.git("checkout", "-q", "main")
        self.write("src/app.py", "x = 3\n")
        self.commit("other work")
        result = self.diff("main", "task")
        self.assertEqual(result.returncode, 2)
        self.assertIn("conflicts", result.stderr)

    def test_diff_fails_loudly_when_it_cannot_check(self):
        self.assertEqual(self.diff("missing-ref").returncode, 2)

    def test_star_stays_inside_one_folder(self):
        self.write("nested/deps.lock", "a\n")
        self.commit("nested")
        self.assertEqual(self.hook(self.repo / "deps.lock").returncode, 2)
        self.assertEqual(self.hook(self.repo / "nested/deps.lock").returncode, 0)


if __name__ == "__main__":
    unittest.main()
