---
title: Run independent tasks in parallel, keep linked work together
status: standard
stage: split
summary: Separate tasks go to parallel cloud agents. Tightly linked work stays with one.
checked: 2026-12-27
---
## Do this
Split a spec by independence, not by size. Give each independent task its own agent, checkout and branch, and run them at the same time in the cloud. If two tasks meet at an interface that doesn't exist yet, build and merge the interface first.

Keep work with one agent when the pieces change the same functions, the same schema or both sides of one contract.

## Why
- **Coordination is where agents fail.** In [CooperBench](https://arxiv.org/abs/2601.13295), over 600 tasks gave two agents compatible features that touched overlapping code. Success dropped by about 30% on average compared with one agent building both.
- **Splitting one build among subagents gives mixed results.** [A study of whole-program tasks](https://arxiv.org/pdf/2611.33893) measured gains of about 1–5 points on randomly drawn tasks. Gains were larger on one benchmark's hard tasks. On one tightly coupled project, the multi-agent version ended 20 points lower because agents broke code that others relied on.
- **Separate tasks are different.** Nothing needs coordinating. The creator of Claude Code [says he does 95% of his work](https://x.com/bcherny/status/2135821781680509089) in Projects, where [each cloud thread works on its own branch](https://code.claude.com/docs/en/claude-projects.md). That shows the approach is in use, not that it works better. In our judgment, the limit then becomes how quickly results can be checked.

## When not to
Don't start more agents than you can review properly. Finished work that nobody has checked isn't progress.

## Lighter setup
Parallel sessions share one usage limit. On a small plan, run two or three at a time, or use local worktrees one after another. The rule for splitting stays the same.

## What would change this
Agents that coordinate on overlapping code as reliably as one agent working alone.
