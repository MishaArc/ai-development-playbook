---
name: qa
description: Test a deployed staging build against its spec and try to break it. Use after a change reaches staging and before it is released.
argument-hint: "[path to spec] [staging URL]"
disable-model-invocation: true
---
Test staging. Arguments: $ARGUMENTS.

Confirm first that the address is staging and that the build contains the change. If you can't confirm both, stop.

Start the `breaker` agent with the spec and the address. While it works, walk through each acceptance criterion yourself, then the neighbouring features this change could have affected.

Report to the person who signs off:
- each criterion, with what you saw
- each problem, with exact steps to reproduce it and how bad it is
- what you did not test

Recommend releasing or not, and leave the decision to them.
