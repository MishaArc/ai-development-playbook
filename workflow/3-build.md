# 3. Build

**In:** one task with a finish condition
**Out:** a branch where the finish condition holds

Start a fresh session for each task, in the cloud or a sandbox. Describe the outcome, name anything it must leave alone, and leave the steps to the agent. It works until the checks pass, or stops and explains what is in the way.

Look at the first few minutes, then leave. If you've corrected the same thing twice, start over with a better prompt instead of correcting it a third time.

**Person decides:** nothing, unless the agent is stuck.

**Practices**
- [Give every unattended run a finish condition](../practices/finish-condition.md)
- [Replace approval prompts with a classifier inside a sandbox](../practices/contained-autonomy.md)

**In Claude Code:** `/goal`, auto mode, and Projects or `claude --cloud` for parallel sessions
