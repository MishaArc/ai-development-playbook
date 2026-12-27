# Protected files

**Risk:** high. Every project that installs the kit relies on it.

## Problem
An agent that can edit its own acceptance tests can make them pass without doing the work. Asking it not to is only a request, and hooks don't run in every place an agent works.

## Outcome
Committed acceptance tests change only when a person has approved the change.

## Acceptance criteria
1. When an agent edits a committed protected file, the edit is blocked, and the message tells it what to do instead.
2. When an agent edits ordinary code or its own unit tests, nothing gets in the way.
3. New protected files can be drafted freely until they are committed.
4. When a protected file is changed in a way the hook can't see, such as with a shell command, the merge check blocks it.
5. When a change also tries to switch off the guard or its list, it is still blocked.
6. When the merge check can't do its job, it fails instead of passing.
7. Projects that haven't set up the guard are not affected.

## Out of scope
- Judging whether a change to a test is reasonable. A person does that.
- Stopping someone with admin rights to the repository.

## Decisions
- **Locked when committed, not when created.** Otherwise the agent that drafts the acceptance tests couldn't revise them.
- **The base branch is in charge.** The merge check takes its code and its list from the base branch, so a change can't rewrite the rules it is judged by.
- **Some folders refuse new files too.** A new workflow, or a new setup file for the test runner, can change the outcome of a locked test without touching it. The list marks these with `closed:`.
- **The merged result is what counts.** The merge check compares the base branch with the outcome of the merge, not with one earlier commit.
- **Approval covers one version.** New commits or a new target branch withdraw it, and a label added by a workflow or through an app doesn't count.
- **Approval is a label.** It leaves a record on the pull request. An agent that uses a person's own token or browser could add this one too, so teams that need more should also require review from a code owner.
