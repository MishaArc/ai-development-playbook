---
name: setup
description: Set up the current repository to follow the playbook. Adds principle files, a spec template, protected paths and a merge check.
disable-model-invocation: true
---
Set up this repository using the templates in `${CLAUDE_PLUGIN_ROOT}/templates/`.

1. Read the repository first. Note what already exists. Never overwrite a file; propose additions to it instead.
2. Copy these into place:
   - `PRODUCT.md`, `DESIGN.md`, `SECURITY.md` to `docs/`
   - `REVIEW.md` to the root
   - `spec.md` to `specs/TEMPLATE.md`
   - `protected-paths` to `.claude/protected-paths`
   - `guard.yml` to `.github/workflows/guard.yml`
   - `${CLAUDE_PLUGIN_ROOT}/scripts/guard.py` to `.github/guard.py`
3. Interview the person to fill in the principle files. Ask only what the code can't tell you, and delete every section that ends up empty.
4. Match `.claude/protected-paths` to where this project keeps its acceptance tests. Add the setup and config files its test runner loads as `closed:` patterns, because a new one can change what a locked test does.
5. If there is no `CLAUDE.md`, write one with only the commands to run and check the project, plus any trap you found that the code doesn't explain. Skip architecture and file layout.

Finish by listing what the person has to do on GitHub: create the `protected-change-approved` label, make the `Protected files` check required on the main branch, and block direct pushes to it. In a public repository they also have to allow `pull_request_target` for this workflow in an Actions policy, because GitHub blocks it by default. The hook needs Claude Code 2.1.295 or later to block an edit when the guard itself crashes.
