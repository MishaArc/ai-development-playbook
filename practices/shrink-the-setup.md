---
title: Remove instructions as models improve
status: emerging
stage: always
summary: Each new model is a reason to delete rules, not only to add features.
checked: 2026-12-27
---
## Do this
When you move to a new model, take instructions out and see what breaks. Remove a rule, run a few representative tasks, and restore the rule only if results get worse. Do the same for skills, hooks and this playbook.

Every instruction needs a reason to stay. "It has always been there" isn't one.

## Why
- **Old workarounds become noise.** [Anthropic's guide](https://code.claude.com/docs/en/best-practices) now has a list of its own earlier advice to drop, including capitalized warnings and architecture notes.
- **The vendor does it too.** Anthropic [removed over 80% of Claude Code's system prompt](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/) for models like Opus 5 and reports no measurable loss on its own coding evaluations. The head of Claude Code [says more was cut for Opus 5.5](https://lexfridman.com/boris-cherny-katelyn-lesse-transcript/). These are the vendor's own figures.
- **Extra context isn't free.** [Context files raised cost by more than 20%](https://arxiv.org/abs/2602.11988) in one study without improving results in general.

## When not to
Leave hard rules alone. A smarter model doesn't remove the reason for a [merge check](enforce-at-merge.md).

## What would change this
New models that need more guidance than the ones they replace.
