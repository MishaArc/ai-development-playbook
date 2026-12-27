# 1. Shape

**In:** a ticket or a rough idea
**Out:** an approved spec with acceptance criteria, and acceptance tests that fail for the right reason

An agent reads the code and the project's principles, then interviews you until it could write the spec. It should push back when a smaller change would do. You approve the spec, which is merged together with its acceptance tests. From then on the tests are locked.

Merging first matters for parallel work: cloud agents clone the repository, so they all start from the same definition of done.

**Person decides:** what is worth building, what is out of scope, and the risk level.

**Practices**
- [Let the agent interview you, then build in a fresh session](../practices/interview-to-spec.md)
- [Write down decisions, not descriptions](../practices/decisions-not-descriptions.md)

**Kit:** `/playbook:shape`
