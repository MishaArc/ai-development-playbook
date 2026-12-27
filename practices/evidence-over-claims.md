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
- **Passing tests can hide weakened checks.** [A benchmark of 165 mock-writing tasks](https://arxiv.org/pdf/2610.14629) found that agents got more tests to run than models working alone, but their mocks were no more faithful overall to the reference tests. Their most common fault was leaving out a check on how a dependency is called. The authors conclude that agents often drop such checks to get a test passing. This is a preprint, and all three agents ran on one model.
- **It makes review possible.** Reading evidence takes less time than repeating the check, and for a run nobody watched it is the only record.

## When not to
For changes with no behaviour to observe, such as comments or renames, passing checks are enough.

## What would change this
Nothing likely. The way evidence is collected will keep changing.
