---
title: Put maintenance on a schedule
status: emerging
stage: always
summary: Agents handle dead code, flaky tests and outdated docs every week, in small pull requests.
checked: 2026-12-27
---
## Do this
Pick upkeep that always gets postponed and give each kind its own scheduled agent. One run handles one topic and opens one small pull request, or none. "Nothing to do" is a normal result.

Start with one job. Add the next when you've merged its pull requests for a month without rewriting them.

## Why
- **More code needs more upkeep.** When agents write code faster, dead code and flaky tests build up faster too.
- **It is already in use.** The creator of Claude Code [says he runs weekly routines](https://x.com/bcherny/status/2135821781680509089) for dead code, flaky tests, CI speed and documentation. Anthropic's docs also [describe a weekly documentation check](https://code.claude.com/docs/en/routines) that opens pull requests.
- **The job is well defined.** A flaky test either stops failing or it doesn't, so results are easy to check.

There are no published measurements of the long-term effect, so it stays *Emerging*.

## When not to
Don't schedule open-ended improvement. "Make the code better" produces changes that nobody asked for and somebody has to review.

## What would change this
Data on how many of these pull requests get merged, and whether they reduce later work.
