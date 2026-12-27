# 4. Prove

**In:** a branch the agent believes is finished
**Out:** evidence for each acceptance criterion, in the pull request

The agent starts the real application and goes through the spec one criterion at a time, recording what it ran and what happened. Then it looks for what its own tests would miss. Anything it couldn't check is marked as not checked.

**Person decides:** nothing yet. The evidence is for the next stage.

**Practices**
- [Accept evidence, not claims](../practices/evidence-over-claims.md)
- [Lock the tests that judge the work](../practices/locked-acceptance-tests.md)

**Kit:** `/playbook:prove`
