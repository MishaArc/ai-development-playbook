# 7. Release

**In:** an approved change
**Out:** the change in production, with a known way back

An agent looks after the pull request until it merges: it fixes failing checks, answers comments and resolves conflicts. The pipeline deploys, not the agent. Afterwards an agent runs smoke checks and compares errors and latency with the time before the release.

Know how to roll back before you deploy. If something looks wrong, roll back first and investigate second.

**Person decides:** when to release high-risk changes, and whether to roll back when the signals are unclear.

**Practices**
- [Spend human review where the risk is](../practices/review-by-risk.md)
- [Put maintenance on a schedule](../practices/scheduled-maintenance.md)

**In Claude Code:** `/autofix-pr` to look after a pull request, and scheduled tasks for checks after deployment
