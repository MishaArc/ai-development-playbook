# Workflow

The usual path from ticket to production. It's a default, not a rulebook: each stage exists to produce something the next one needs, so skip a stage when that thing already exists.

| Change | Path |
|---|---|
| Small and clear, such as a typo or an obvious bug | Build → Prove → Review → Release |
| Normal | All seven stages |
| High risk: money, user data, login, migrations | All seven, with a [second model](../practices/second-model-for-risk.md) in review and more human eyes |
| Exploration | Build freely, throw it away, then start at Shape |

## Stages
1. [Shape](1-shape.md): a spec somebody else could build from
2. [Split](2-split.md): tasks that don't need each other
3. [Build](3-build.md): unattended work towards a finish condition
4. [Prove](4-prove.md): evidence from the running application
5. [Review](5-review.md): problems found, and risk decided by people
6. [QA](6-qa.md): staging tested by someone trying to break it
7. [Release](7-release.md): merged, deployed and watched

When a later stage finds a problem, ask which earlier stage should have caught it. If the same answer keeps coming up, change that stage.
