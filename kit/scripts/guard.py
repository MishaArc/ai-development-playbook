#!/usr/bin/env python3
"""Stop agents from changing the files that judge their work.

    guard.py hook              Claude Code PreToolUse hook, reads the tool call on stdin
    guard.py diff BASE HEAD    merge check, compares two commits

Patterns live in .claude/protected-paths, one per line. New files are allowed,
and a file is locked once it has been committed. Exit code 2 means "blocked".
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys

CONFIG = ".claude/protected-paths"


def git(cwd: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", "-C", cwd, *args], capture_output=True, text=True)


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


def load_patterns(cwd: str, commit: str) -> list[re.Pattern[str]] | None:
    """Read the committed list, so an uncommitted edit to it changes nothing."""
    shown = git(cwd, "show", f"{commit}:{CONFIG}")
    if shown.returncode != 0:
        return None
    lines = (line.strip() for line in shown.stdout.splitlines())
    patterns = [line for line in lines if line and not line.startswith("#")]
    return [to_regex(p) for p in [CONFIG, *patterns]]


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
        return 0
    root = os.path.realpath(top.stdout.strip())
    patterns = load_patterns(root, "HEAD")
    if patterns is None:
        return 0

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
    patterns = load_patterns(".", base)
    if patterns is None:
        print(f"{CONFIG} not found at {base}", file=sys.stderr)
        return 2
    diff = git(".", "diff", "--name-status", "--no-renames", "-z", f"{base}...{head}")
    if diff.returncode != 0:
        print(diff.stderr.strip(), file=sys.stderr)
        return 2
    fields = diff.stdout.split("\0")[:-1]
    changes = zip(fields[::2], fields[1::2])
    blocked = [(s, p) for s, p in changes if s != "A" and is_protected(p, patterns)]
    for status, path in blocked:
        print(f"{'deleted' if status == 'D' else 'changed'}: {path}", file=sys.stderr)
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
