#!/usr/bin/env python3
"""Stop agents from changing the files that judge their work.

    guard.py hook              Claude Code PreToolUse hook, reads the tool call on stdin
    guard.py diff BASE HEAD    merge check, compares two commits

Patterns live in .claude/protected-paths, one per line. New files are allowed,
and a file is locked once it has been committed. A line that starts with
"closed:" also refuses new files at merge. Exit code 2 means "blocked".
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys

CONFIG = ".claude/protected-paths"
CLOSED = "closed:"


def git(cwd: str, *args: str) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "LC_ALL": "C"}  # run_hook reads git's error message
    return subprocess.run(["git", "-C", cwd, *args], capture_output=True, text=True, env=env)


def to_regex(pattern: str) -> re.Pattern[str]:
    """Translate a path pattern: * stays inside a folder, ** crosses folders."""
    if pattern.endswith("/"):
        pattern += "**"
    pattern = pattern.lstrip("/")
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out, i = out + "(?:.*/)?", i + 3
        elif pattern.startswith("**", i):
            out, i = out + ".*", i + 2
        elif pattern[i] == "*":
            out, i = out + "[^/]*", i + 1
        elif pattern[i] == "?":
            out, i = out + "[^/]", i + 1
        else:
            out, i = out + re.escape(pattern[i]), i + 1
    return re.compile(out + r"\Z")


def load_patterns(
    cwd: str, commit: str
) -> tuple[list[re.Pattern[str]], list[re.Pattern[str]]] | None:
    """Return all patterns, and the closed ones among them.

    Reads the committed list, so an uncommitted edit to it changes nothing.
    """
    shown = git(cwd, "show", f"{commit}:{CONFIG}")
    if shown.returncode != 0:
        return None
    lines = (line.strip() for line in shown.stdout.splitlines())
    patterns = [line for line in lines if line and not line.startswith("#")]
    closed = [p.removeprefix(CLOSED).strip() for p in patterns if p.startswith(CLOSED)]
    locked = [p for p in patterns if not p.startswith(CLOSED)]
    return [to_regex(p) for p in [CONFIG, *locked, *closed]], [to_regex(p) for p in closed]


def is_protected(path: str, patterns: list[re.Pattern[str]]) -> bool:
    return any(p.match(path) for p in patterns)


def existing_parent(path: str) -> str:
    folder = os.path.dirname(path)
    while not os.path.isdir(folder):
        folder = os.path.dirname(folder)
    return folder


def run_hook() -> int:
    event = json.load(sys.stdin)
    tool_input = event.get("tool_input") or {}
    target = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not target:
        return 0
    target = os.path.abspath(os.path.join(event.get("cwd") or os.getcwd(), target))

    # Use the checkout that holds the file, which may be a worktree.
    top = git(existing_parent(target), "rev-parse", "--show-toplevel")
    if top.returncode != 0:
        if "not a git repository" in top.stderr:
            return 0
        print(f"The guard can't read this repository: {top.stderr.strip()}", file=sys.stderr)
        return 2
    root = os.path.realpath(top.stdout.strip())
    loaded = load_patterns(root, "HEAD")
    if loaded is None:
        return 0
    patterns, _ = loaded

    # Check the path as named and where it really points, in case of a symlink.
    named = os.path.join(os.path.realpath(existing_parent(target)), os.path.basename(target))
    for candidate in {named, os.path.realpath(target)}:
        path = os.path.relpath(candidate, root).replace(os.sep, "/")
        committed = git(root, "cat-file", "-e", f"HEAD:{path}").returncode == 0
        if committed and is_protected(path, patterns):
            print(
                f"{path} is protected because it judges this work. Fix the code instead. "
                "If the file itself is wrong, stop and explain why to the person.",
                file=sys.stderr,
            )
            return 2
    return 0


def run_diff(base: str, head: str) -> int:
    loaded = load_patterns(".", base)
    if loaded is None:
        print(f"{CONFIG} not found at {base}", file=sys.stderr)
        return 2
    patterns, closed = loaded
    # Compare the base with the merged result. BASE...HEAD looks at one merge base
    # only, so a branch that has several could hide a reverted file.
    merged = git(".", "merge-tree", "--write-tree", "--no-messages", base, head)
    if merged.returncode != 0:
        reason = merged.stderr.strip() or "The branch conflicts with its base. Resolve that first."
        print(reason, file=sys.stderr)
        return 2
    tree = merged.stdout.strip()
    diff = git(".", "diff", "--name-status", "--no-renames", "-z", base, tree)
    if diff.returncode != 0:
        print(diff.stderr.strip(), file=sys.stderr)
        return 2
    fields = diff.stdout.split("\0")[:-1]
    changes = zip(fields[::2], fields[1::2])
    blocked = [(s, p) for s, p in changes if is_protected(p, closed if s == "A" else patterns)]
    words = {"A": "added", "D": "deleted"}
    for status, path in blocked:
        print(f"{words.get(status, 'changed')}: {path}", file=sys.stderr)
    if blocked:
        print("Protected files changed. A person must approve this.", file=sys.stderr)
        return 2
    print("No protected files changed.")
    return 0


def main(argv: list[str]) -> int:
    if argv == ["hook"]:
        return run_hook()
    if len(argv) == 3 and argv[0] == "diff":
        return run_diff(argv[1], argv[2])
    print(__doc__, file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
