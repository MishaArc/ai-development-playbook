---
name: shape
description: Turn a ticket or rough idea into a spec with testable acceptance criteria. Use before building anything whose intent isn't already clear.
argument-hint: "[ticket or idea]"
---
Turn this into a spec another agent could build from without asking questions: $ARGUMENTS

Read the relevant code and the principle files in `docs/` first, then interview the person. Ask about what you can't find out yourself: intent, trade-offs, edge cases, what is out of scope. Challenge the request if a smaller or different change would serve the goal better.

Write the result to `specs/<short-name>.md`, following `specs/TEMPLATE.md` if it exists. Every acceptance criterion must be something a test or a person can observe as true or false. Set the risk level using `docs/SECURITY.md`.

Then draft acceptance tests for the criteria in the protected test folder. They should fail now, for the right reason. Prefer real dependencies to mocks.

Stop for approval. Once approved, the spec and its tests get merged on their own, so that every agent building from them starts with the same locked definition of done.
