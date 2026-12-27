---
title: Accept evidence, not claims
status: standard
stage: prove
summary: The agent runs the real application and attaches what it saw for each criterion.
checked: 2026-12-27
---
## Do this
Ask for the command and its output, or a screenshot, for every acceptance criterion. The agent has to start the real application and use it the way a person or another system would. Anything it couldn't check is listed as not checked.

Do this before the next task builds on the result, not at the end of the week.

## Why
- **Unverified mistakes multiply.** [In a study of chained requests](https://arxiv.org/pdf/2611.02207), a request built on undetected broken code failed about twice as often. Once code had been verified, agents built on it almost as well as on human code.
- **Passing tests can hide a missing feature.** [Research on mocks written by agents](https://arxiv.org/pdf/2610.14629) found that they are often shaped to make a test pass, without behaving like the real dependency.
- **It makes review possible.** Reading evidence takes less time than repeating the check, and for a run nobody watched it is the only record.

## When not to
For changes with no behaviour to observe, such as comments or renames, passing checks are enough.

## What would change this
Nothing likely. The way evidence is collected will keep changing.
