---
name: review
description: Review a finished branch against its spec with reviewers that didn't write it. Use after the work has been proven and before a person looks at it.
argument-hint: "[path to spec] [base branch]"
---
Review the current branch against the spec. Arguments: $ARGUMENTS. Use the default branch if no base is given.

1. Save the full diff against the base branch to a temporary file outside the repository, so that reviewers can also see deletions.
2. Start the `spec-reviewer` agent with only the spec path, the diff path and `REVIEW.md`. Don't tell it how the work was done or that you think it is finished.
3. If the spec is marked high risk, also get a review from a model by a different vendor, using the command in `REVIEW.md`. Give it the same three inputs. If no command is set up, say so in the summary.
4. Confirm each finding by reproducing it or tracing it in the code. Fix the real ones and add a test for each. List the ones you rejected, with the reason.

Reviewers look for problems. They don't approve. A review without findings is not evidence that the change is correct, so never report it that way. Say what still needs a person's decision, based on the risk level.
