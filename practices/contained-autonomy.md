---
title: Replace approval prompts with a classifier inside a sandbox
status: standard
stage: build
summary: Auto mode judges each action. The sandbox limits what a wrong judgment can do.
checked: 2026-12-28
---
## Do this
Stop approving commands one by one. Let a classifier review each action, and run the agent where a mistake can't spread: a cloud session or local sandbox with limited network access, no production credentials, and one branch it can push to.

The two layers do different jobs. The classifier catches many bad actions. The sandbox limits the damage from the ones it misses.

Name what the agent may touch and what it must leave alone before you walk away. Unclear scope is where the classifier is weakest, and there will be no prompt at which to add it later.

## Why
- **People stop reading prompts.** [Anthropic tested this](https://claude.com/blog/auto-mode-default-in-claude-code) by swapping one prompt for a clearly dangerous command. The 1,053 paid testers caught it 13.6% of the time. Auto mode caught 89%.
- **89% is not a security boundary.** Roughly one in nine still got through. Anthropic's own [guide](https://code.claude.com/docs/en/best-practices) says that rules with no exceptions belong in deny rules or hooks.
- **It does much worse when the scope is unclear.** [An independent stress test](https://arxiv.org/abs/2604.04978) used DevOps tasks that left the exact target or risk open. Auto mode let through 81% of the actions that went too far. Part of that was file edits inside the project, which skipped the classifier, but it also let through 70% of the overreaching actions it did check. Anthropic's [documentation](https://code.claude.com/docs/en/permission-modes.md) now says that sessions with server-side review check those edits too.
- **Prompts also collected requirements.** In [a study of public Claude Code sessions](https://arxiv.org/abs/2612.36092), most refusals with a typed reply redirected the work, and 88% of those redirections asked for something the developer hadn't said before. Only 5% of all typed replies mentioned a danger. Auto mode removes that moment, so the scope has to be written down first.

The 89% comes from the vendor, in a test environment with one clearly dangerous command per session. The stress test is a preprint on one model, reflects auto mode as of April 2026, and was built to be hard. Neither number predicts what you will see.

## When not to
If a task needs production access, run that step yourself, or put it behind a deployment pipeline with its own approval.

## What would change this
Independent tests in which the classifier holds up on unclear tasks, or in which people catch far more than it does.
