---
title: Add a second model for risky changes
status: emerging
stage: review
summary: Models from different vendors miss different bugs, so use both where a miss is costly.
checked: 2026-12-27
---
## Do this
For high-risk changes, run two reviews: one by the usual model in a fresh session, and one by a strong model from another vendor. Combine the findings and confirm each one.

## Why
- **Two different reviewers cover more.** [In 900 review sessions with planted errors](https://arxiv.org/abs/2610.01471), one same-model and one cross-model review found 56.7% of errors. Two same-model reviews found 42.7%.
- **The second model must be strong.** In the same study, a lightweight model from another vendor did no better than the same model reviewing again.

The study is a single preprint with 30 artifacts. It couldn't tell whether the gain came from using a *different* model or simply a *better* one.

## When not to
For a single review, a fresh session of the same model did about as well. Save the second model for changes where a missed bug is expensive.

## Lighter setup
Without a second vendor, run a second fresh review and give it one specific risk to look for.

## What would change this
A replication that separates how different the model is from how strong it is.
