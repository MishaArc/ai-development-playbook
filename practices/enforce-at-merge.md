---
title: Enforce hard rules at the merge, not only in the editor
status: standard
stage: always
summary: Hooks give fast feedback, but some cloud agents never run them. The merge check always applies.
checked: 2026-12-28
---
## Do this
Sort every rule into one of two groups:
- **Preferences** go in `CLAUDE.md` or a skill, and the model may judge that one doesn't apply.
- **Hard rules** are enforced by code in two places: a hook, so that the agent finds out immediately, and a merge check, so that nothing gets around it.

Take the merge check and its settings from the base branch. Otherwise a change could switch off the check that judges it.

## Why
- **Instructions are requests.** [Anthropic's guide](https://code.claude.com/docs/en/best-practices) is explicit that a written rule may be skipped, however strongly it is worded.
- **Hooks don't run everywhere.** Cloud threads in Claude Code Projects [don't run the hooks or permission rules](https://code.claude.com/docs/en/claude-projects.md) in a repository's settings. A team that moves its agents to the cloud can lose its safeguards without noticing.
- **Hooks see tools, not results.** A hook on file edits [doesn't fire](https://code.claude.com/docs/en/hooks.md) when a shell command changes the same file. A check on the final diff sees both.

## When not to
Don't enforce preferences. Each rule in code will sometimes be wrong and has to be maintained, so keep the list short.

## What would change this
Hooks and permissions that apply in every place an agent can run.
