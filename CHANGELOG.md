# Changelog

## Unreleased
**Merge guard**
- Compares the base branch with the merged result, so a branch with two merge bases can't hide a reverted test.
- `closed:` patterns refuse new files as well. The template uses them for workflows and pytest's setup files.
- The hook blocks when git can't read the repository, instead of letting the edit through.
- Approval is withdrawn by new commits or a new target branch, and counts only when a person added the label directly, not through an app.

Projects that already use the guard need to copy `guard.py` and `guard.yml` again, and add the `closed:` patterns to their list.

## 2026-12-27
First version: seven workflow stages, 14 practices and the kit.

**Decided while checking sources**
- **AI review finds bugs but doesn't approve.** The first draft had a fresh agent check work before merge. A study of ten models found that none could reliably separate correct changes from incorrect ones, so tests, evidence and people now make that decision.
- **Hard rules are enforced twice.** The first draft relied on hooks. Claude Code's documentation says that cloud threads in Projects don't run a repository's hooks, so there is also a merge check.

**Read only in excerpts so far**

The first weekly review should open these in full: [mocks in agent-written tests](https://arxiv.org/abs/2602.00409), [mocks that don't behave like the real thing](https://arxiv.org/pdf/2610.14629) and [agents under persistence modes](https://arxiv.org/pdf/2605.19149). Boris Cherny's December thread and podcast interview are cited through write-ups.

**Considered and left out**
- *Split big tasks among many agents by default.* Results are mixed when the parts depend on each other. The playbook runs separate tasks in parallel instead.
- *Generate `CLAUDE.md` with an agent.* One study found that context files generally raise cost without improving results.
