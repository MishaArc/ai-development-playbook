# Changelog

## Unreleased
**Merge guard**
- Compares the base branch with the merged result, so a branch with two merge bases can't hide a reverted test.
- `closed:` patterns refuse new files as well. The template uses them for workflows and pytest's setup files.
- The hook blocks when git can't read the repository, instead of letting the edit through.
- Approval is withdrawn by new commits or a new target branch, and counts only when a person added the label directly, not through an app.

Projects that already use the guard need to copy `guard.py` and `guard.yml` again, and add the `closed:` patterns to their list.

**Source corrections**
- Three papers first read only in excerpts have now been read in full text. The pages on evidence, locked tests and finish conditions say more precisely what they found.
- Boris Cherny's practices now cite his own thread, his podcast transcript and Anthropic's post instead of write-ups. His thread was read through a Thread Reader copy, not on X.
- No status changed.

**Weekly review, 2026-12-28**
- *Contained autonomy* now includes an independent test in which auto mode missed 81% of overreaching actions on unclear tasks, and advises naming the scope before an unattended run. The build stage and the `split` skill now ask for it too.
- *Second model* now says that the reviewer should report problems, not rewrite the change, and is clearer that its main study is thin evidence for code.
- *Enforce at merge* was re-checked without changes. No status changed.

## 2026-12-27
First version: seven workflow stages, 14 practices and the kit.

**Decided while checking sources**
- **AI review finds bugs but doesn't approve.** The first draft had a fresh agent check work before merge. A study of ten models found that none could reliably separate correct changes from incorrect ones, so tests, evidence and people now make that decision.
- **Hard rules are enforced twice.** The first draft relied on hooks. Claude Code's documentation says that cloud threads in Projects don't run a repository's hooks, so there is also a merge check.

**Considered and left out**
- *Split big tasks among many agents by default.* Results are mixed when the parts depend on each other. The playbook runs separate tasks in parallel instead.
- *Generate `CLAUDE.md` with an agent.* One study found that context files generally raise cost without improving results.
