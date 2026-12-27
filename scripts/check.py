#!/usr/bin/env python3
"""Check that the playbook is consistent. Use --fix to rebuild the README table.

Checks practice metadata and sections, links between files, and that every
practice is used by the workflow or marked as always on.
"""
from __future__ import annotations

import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGES = ["shape", "split", "build", "prove", "review", "qa", "release", "always"]
STATUSES = ["standard", "emerging"]
KEYS = ["title", "status", "stage", "summary", "checked"]
SECTIONS = ["Do this", "Why", "When not to", "What would change this"]
START, END = "<!-- practices:start -->", "<!-- practices:end -->"
STALE_DAYS = 60


def read_practice(path: Path) -> tuple[dict[str, str], str]:
    match = re.match(r"---\n(.*?)\n---\n(.*)", path.read_text(), re.S)
    if not match:
        raise ValueError("no frontmatter")
    pairs = (line.split(":", 1) for line in match[1].splitlines())
    return {k.strip(): v.strip() for k, v in pairs}, match[2]


def practice_errors(meta: dict[str, str], body: str) -> list[str]:
    errors = [f"missing '{k}'" for k in KEYS if not meta.get(k)]
    if errors:
        return errors
    if meta["status"] not in STATUSES:
        errors.append(f"unknown status '{meta['status']}'")
    if meta["stage"] not in STAGES:
        errors.append(f"unknown stage '{meta['stage']}'")
    try:
        if dt.date.fromisoformat(meta["checked"]) > dt.date.today() + dt.timedelta(days=1):
            errors.append("checked date is in the future")
    except ValueError:
        errors.append(f"bad date '{meta['checked']}'")
    headings = re.findall(r"^## (.+)$", body, re.M)
    errors += [f"missing section '{s}'" for s in SECTIONS if s not in headings]
    why = body.split("## Why", 1)[-1].split("\n## ", 1)[0]
    if "](http" not in why:
        errors.append("no source linked under 'Why'")
    return errors


def broken_links(path: Path) -> list[str]:
    links = re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", path.read_text())
    local = [link for link in links if "://" not in link]
    return [f"broken link {link}" for link in local if not (path.parent / link).exists()]


def table(practices: dict[Path, dict[str, str]]) -> str:
    rows = ["| Practice | In short | Stage | Status |", "|---|---|---|---|"]
    ordered = sorted(practices.items(), key=lambda p: (STAGES.index(p[1]["stage"]), p[1]["title"]))
    for path, meta in ordered:
        stage = "Always on" if meta["stage"] == "always" else meta["stage"].capitalize()
        rows.append(
            f"| [{meta['title']}](practices/{path.name}) | {meta['summary']} "
            f"| {stage} | {meta['status'].capitalize()} |"
        )
    return "\n".join(rows)


def main() -> int:
    errors: list[str] = []
    practices: dict[Path, dict[str, str]] = {}
    for path in sorted((ROOT / "practices").glob("*.md")):
        if path.name == "retired.md":
            continue
        try:
            meta, body = read_practice(path)
        except ValueError as error:
            errors.append(f"{path.name}: {error}")
            continue
        found = practice_errors(meta, body)
        errors += [f"{path.name}: {e}" for e in found]
        if not found:
            practices[path] = meta

    workflow = "".join(p.read_text() for p in (ROOT / "workflow").glob("*.md"))
    for path, meta in practices.items():
        if meta["stage"] != "always" and path.name not in workflow:
            errors.append(f"{path.name}: not used in any workflow stage")

    readme = ROOT / "README.md"
    text = readme.read_text()
    if START not in text or END not in text:
        errors.append("README.md: practice table markers are missing")
    elif not errors:
        before, rest = text.split(START, 1)
        after = rest.split(END, 1)[1]
        wanted = f"{before}{START}\n{table(practices)}\n{END}{after}"
        if wanted != text:
            if "--fix" in sys.argv:
                readme.write_text(wanted)
                print("README.md table rebuilt")
            else:
                errors.append("README.md: practice table is out of date, run with --fix")

    for path in sorted(ROOT.rglob("*.md")):
        if ".git" not in path.relative_to(ROOT).parts:
            errors += [f"{path.relative_to(ROOT)}: {e}" for e in broken_links(path)]

    limit = dt.date.today() - dt.timedelta(days=STALE_DAYS)
    for path, meta in practices.items():
        if dt.date.fromisoformat(meta["checked"]) < limit:
            print(f"warning: {path.name} was last checked {meta['checked']}")

    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    print(f"{len(practices)} practices checked, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
