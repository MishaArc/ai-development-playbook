---
title: Use AI review to find bugs, never to certify
status: standard
stage: review
summary: A reviewer with fresh context reports problems. "No findings" approves nothing.
checked: 2026-12-27
---
## Do this
Have an agent that didn't write the change compare the diff with the spec. Give it the spec, the diff and the review rules, and nothing about how the work was done. Treat each finding as a lead to confirm.

Don't read an empty review as approval. Tests, evidence and people decide whether a change is ready.

## Why
- **It finds real problems.** [Anthropic reports](https://claude.dev/blog/our-prs-doubled-every-45-days/) that its automated review caught close to 80% of the real incidents in its evaluation set.
- **It is poor at telling right from wrong.** When [ten models reviewed implementations known to be correct or incorrect](https://arxiv.org/pdf/2611.02207), lenient models accepted 77–95% of the wrong ones and strict models rejected 41–58% of the correct ones.

These results fit together. Anthropic combines review with other signals, including a security scan and risk classifiers. The study used review as the only check.

## When not to
Don't ask for general feedback. A reviewer told to find something will find something, and fixing every remark adds code nobody needed.

## What would change this
Reviewers that separate correct from incorrect changes reliably on independent benchmarks.
