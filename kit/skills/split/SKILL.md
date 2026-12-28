---
name: split
description: Decide how an approved spec should be divided between agents. Use when a spec is large enough that parallel work might help.
argument-hint: "[path to spec]"
---
Decide how to divide the work in $ARGUMENTS.

Split by independence, not by size. Two pieces are independent when each can be built, checked and merged without seeing the other. They are not independent when they change the same functions, the same schema, or two sides of an interface that doesn't exist yet.

- If a shared interface is the only thing in the way, make defining it the first task, and merge that before starting the rest.
- If the work is tightly linked, say so and keep it with one agent. That is a good outcome, not a failure to parallelize.

For each task, give:
- the goal, and which acceptance criteria it covers
- the files it is expected to touch, and anything it must leave alone
- a finish condition that can be checked by running something
- what it must wait for, if anything

Check the list for overlapping files before you present it. Every acceptance criterion must belong to exactly one task.
