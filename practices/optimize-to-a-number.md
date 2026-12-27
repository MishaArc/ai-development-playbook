---
title: Give optimization a number and a guardrail
status: emerging
stage: always
summary: Set a target the agent can measure, plus the numbers that must not get worse.
checked: 2026-12-27
---
## Do this
Replace "make it faster" with a target and a command that measures it, such as "the orders page responds in under 500 ms at p95". Add one or two guardrails that may not get worse, like memory use or test coverage. Then let the agent measure, change and measure again until it gets there.

Have it keep a list of what it tried, including what didn't work.

## Why
- **It is an ideal finish condition.** The result is a number, so the agent can judge each attempt without you.
- **It is already in use.** The creator of Claude Code [recommends prompts with a measurable target](https://x.com/bcherny/status/2135821781680509089), such as a page that loads in under 500 ms or 90th percentile CI time under 5 minutes. The guardrail below is this playbook's addition, not his.
- **The guardrail matters as much as the target.** A single number can be reached in ways nobody wants, such as caching stale data.

This rests on practitioner reports, not measurements, so it stays *Emerging*.

## When not to
When the measurement is noisy. Fix the benchmark first, or the agent will chase random variation.

## What would change this
A study of how often agents reach a target by damaging something that wasn't measured.
