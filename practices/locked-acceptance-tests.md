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
- **Agents write tests that are easier to pass.** [An analysis of 1.2 million commits](https://arxiv.org/abs/2602.00409) found that agents added mocks in 36% of their test commits, against 26% for other commits.
- **Whoever does the work shouldn't be able to change how it is judged.** The same principle keeps the author of a change from being its only reviewer.

The problem is well documented. This particular remedy hasn't been measured, so it stays *Emerging*.

## When not to
In early exploration, when nobody knows yet what the right behaviour is. Lock the tests when the spec is approved.

## What would change this
A comparison of locked and editable acceptance tests on real projects.
