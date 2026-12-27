---
name: prove
description: Show that finished work does what its spec says by running the real application and collecting evidence. Use before opening a pull request.
argument-hint: "[path to spec]"
---
Prove that the current change meets $ARGUMENTS.

Run the real application, not only the tests. For each acceptance criterion, do what a user or a calling system would do and record what happened.

Then look for what your own tests would miss. Try the inputs, orders of events and failures that the implementation doesn't seem to expect. If you find a problem, fix it and start over from the first criterion.

Write the result as a table for the pull request description:

| Criterion | What was run | What happened | Result |
|---|---|---|---|

Paste real output or attach a screenshot. Mark anything you could not check as **not checked** and say why. Never describe an expected result as an observed one.
