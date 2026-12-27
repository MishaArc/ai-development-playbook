# 5. Review

**In:** a pull request with evidence
**Out:** confirmed findings fixed, and approval that fits the risk

A reviewer that didn't write the code compares it with the spec. High-risk changes also get a strong model from another vendor. The author confirms each finding, fixes the real ones and adds a test for each.

After that, the risk level decides who looks. A person reviewing should spend their time on intent, design and consequences, because agents have already looked for ordinary bugs.

**Person decides:** whether a normal or high-risk change is right for the product.

**Practices**
- [Use AI review to find bugs, never to certify](../practices/review-finds-bugs.md)
- [Add a second model for risky changes](../practices/second-model-for-risk.md)
- [Spend human review where the risk is](../practices/review-by-risk.md)
- [Enforce hard rules at the merge, not only in the editor](../practices/enforce-at-merge.md)

**Kit:** `/playbook:review` and the merge guard
