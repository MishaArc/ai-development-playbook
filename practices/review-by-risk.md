---
title: Spend human review where the risk is
status: standard
stage: review
summary: Mechanical changes merge on green checks. Money, data and logins get more eyes.
checked: 2026-12-27
---
## Do this
Write down which parts of the system are expensive to get wrong, and let that decide how much human review a change gets. Start with everything reviewed. Loosen one category at a time, and only while reverts and incidents stay flat.

## Why
- **Equal review for everything doesn't scale.** [Anthropic described its own move](https://claude.dev/blog/our-prs-doubled-every-45-days/) to routing by risk. From June to October 2026, monthly merged changes across its Claude apps and Claude Code rose from about 13,000 to 101,000, while reverts fell from 4.9 to 1.6 per thousand.
- **Simple risk rules worked better.** In the same account, a decision tree with many factors flagged too many safe changes. Describing where the risks are and asking a model did better.
- **People stay on the risky parts.** Changes to billing, user data, security and login still get two reviewers there.

These figures come from one company using its own product. Problems that were fixed forward aren't counted as reverts.

## When not to
Without good tests, monitoring and a quick way to roll back, there is no safe category. Build those first.

## What would change this
Teams reporting more incidents after moving to review by risk.
