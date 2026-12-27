# Retired practices

Good advice once, not anymore. Kept here so that nobody has to rediscover why.

| Practice | Why it was dropped | Retired |
|---|---|---|
| Write "think harder" or "be thorough" | Effort is a setting now. The words only nudge within it. | 2026-12-27 |
| Use IMPORTANT and capital letters for key rules | Current models follow plain wording and tend to over-apply shouted rules. Put hard rules in code. | 2026-12-27 |
| Describe architecture and file layout in `CLAUDE.md` | Agents read the code themselves. See [decisions, not descriptions](decisions-not-descriptions.md). | 2026-12-27 |
| Use subagents to save context | Context windows are large and compact themselves. Subagents are still useful for parallel work and independent review. | 2026-12-27 |
| Tell the agent to keep going and not be lazy | A [finish condition](finish-condition.md) does this properly. | 2026-12-27 |

Source for all five: [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices), section "What you can stop doing".
