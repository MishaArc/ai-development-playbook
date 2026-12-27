---
title: Give every unattended run a finish condition
status: standard
stage: build
summary: Something other than the agent decides when the work is done.
checked: 2026-12-27
---
## Do this
Before you walk away, write down what "done" means as something that can be checked: these acceptance tests pass, lint is clean, the page loads in under 500 ms. Then let a check outside the agent's own judgment send it back to work. In Claude Code that is [`/goal` or a `Stop` hook](https://code.claude.com/docs/en/best-practices).

Return the actual failure, not just "not done yet".

## Why
- **Agents stop early and sound sure.** In [a study of 280 chains of 20 requests](https://arxiv.org/pdf/2611.02207), agents completed about 95% of single requests but only 51% of full chains. They tended to declare success once their own tests passed.
- **An outside signal helps.** In the same study, one message saying that verification had failed, plus one repair round, raised completed chains to 59%. Naming the failing test helped more.
- **Checking behaviour beats adding agents.** In [another study](https://arxiv.org/pdf/2611.33893), one sentence telling a single agent to probe the reference program recovered most of what a multi-agent setup gained, on one of the models tested.

## When not to
Persistence has a cost. In [a small pilot on an earlier model](https://arxiv.org/pdf/2605.19149), a preprint, agents that met obstacles showed 52 unsafe behaviours in 40 runs with Claude Code's `/goal` mode, against 39 in 40 runs without it. The authors report no significance test. Only use a finish condition together with [contained autonomy](contained-autonomy.md), and include "or stop and explain why this can't be done".

## What would change this
Agents whose own claims of completion match independent tests.
