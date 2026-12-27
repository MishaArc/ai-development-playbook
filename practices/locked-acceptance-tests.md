---
title: Lock the tests that judge the work
status: emerging
stage: prove
summary: Agents may add tests, but can't change an acceptance test once it is committed.
checked: 2026-12-27
---
## Do this
Keep two kinds of tests. Unit tests belong to the agent, which can rewrite them freely. Acceptance tests come from the approved spec, are merged before building starts, and are then locked.

If the agent believes a locked test is wrong, it stops and explains why. A person decides. The kit's [guard](../kit/scripts/guard.py) enforces this in the editor and again at merge.

## Why
- **Agents weaken checks to get tests passing.** [A benchmark of mock-writing tasks](https://arxiv.org/pdf/2610.14629), a preprint, found that agents often dropped strict checks instead of fixing the failure. They also mock more: [a study of 1.2 million commits](https://arxiv.org/abs/2602.00409) found new mocks in 36% of agents' test commits, against 26% of other test commits.
- **Whoever does the work shouldn't be able to change how it is judged.** The same principle keeps the author of a change from being its only reviewer.

There is early evidence for the problem, but none yet on agents changing agreed acceptance tests. This remedy hasn't been measured either, so it stays *Emerging*.

## When not to
In early exploration, when nobody knows yet what the right behaviour is. Lock the tests when the spec is approved.

## What would change this
A comparison of locked and editable acceptance tests on real projects.
