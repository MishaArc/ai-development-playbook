---
title: Replace approval prompts with a classifier inside a sandbox
status: standard
stage: build
summary: Auto mode judges each action. The sandbox limits what a wrong judgment can do.
checked: 2026-12-27
---
## Do this
Stop approving commands one by one. Let a classifier review each action, and run the agent where a mistake can't spread: a cloud session or local sandbox with limited network access, no production credentials, and one branch it can push to.

The two layers do different jobs. The classifier catches most bad actions. The sandbox limits the damage from the ones it misses.

## Why
- **People stop reading prompts.** [Anthropic tested this](https://claude.com/blog/auto-mode-default-in-claude-code) by swapping one prompt for a clearly dangerous command. The 1,053 paid testers caught it 13.6% of the time. Auto mode caught 89%.
- **89% is not a security boundary.** Roughly one in nine still got through. Anthropic's own [guide](https://code.claude.com/docs/en/best-practices) says that rules with no exceptions belong in deny rules or hooks.

The study was run by the vendor and used a test environment, not the testers' own projects.

## When not to
If a task needs production access, run that step yourself, or put it behind a deployment pipeline with its own approval.

## What would change this
Independent tests in which the classifier misses far more, or people catch far more.
