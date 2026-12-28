---
title: Add a second model for risky changes
status: emerging
stage: review
summary: Models from different vendors miss different bugs, so use both where a miss is costly.
checked: 2026-12-28
---
## Do this
For high-risk changes, run two reviews: one by the usual model in a fresh session, and one by a strong model from another vendor. Combine the findings and confirm each one.

Let the second model report problems, not rewrite the change. The author fixes what is confirmed.

## Why
- **Two different reviewers cover more.** [In 900 review sessions with planted errors](https://arxiv.org/abs/2610.01471), one same-model and one cross-model review found 56.7% of errors. Two same-model reviews found 42.7%.
- **The second model must be strong.** In the same study, a lightweight model from another vendor did no better than the same model reviewing again.
- **A reviewer that rewrites can do harm.** In [a test on 116 programming tasks](https://arxiv.org/abs/2607.21656), the reviewer returned a final version instead of findings. When Codex reviewed Claude's drafts, it fixed 3 and broke 13. In the other direction, Claude fixed 26 of Codex's drafts and broke 5. The reviewers couldn't run the code.

Both studies are single preprints. The first is thin evidence for code: only 10 of its 30 artifacts were code, the rest were tutorials and presentation scripts, and all were in Korean. It couldn't tell whether the gain came from using a *different* model or simply a *better* one. The second covers one pair of models on self-contained puzzles, and it didn't test whether reporting instead of rewriting avoids the damage.

## When not to
For a single review, the first study found no significant difference between another vendor's strong model and a fresh session of the same one. Save the second model for changes where a missed bug is expensive.

## Lighter setup
Without a second vendor, run a second fresh review and give it one specific risk to look for.

## What would change this
A replication on real code changes that separates how different the model is from how strong it is.
