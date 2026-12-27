# AI Development Playbook

How to build software with AI agents, from ticket to production. Start a new project from it, or use it as a reference in an existing one. It is reviewed weekly against new tools, guidance and research.

## The model

One engineer directs many agents. Independent tasks run in parallel in the cloud, each in its own checkout. Every agent proves its own work, and people focus on intent and risk.

## From ticket to production

| Stage | How it's done |
|---|---|
| **[Shape](workflow/1-shape.md)** | An agent interviews you until it can write the spec. The build starts in a fresh session, from that spec. |
| **[Split](workflow/2-split.md)** | Separate tasks run as parallel cloud agents. Tightly linked work stays with one. |
| **[Build](workflow/3-build.md)** | Agents run unattended towards a written finish condition, in auto mode inside a sandbox. |
| **[Prove](workflow/4-prove.md)** | The agent runs the real application and attaches evidence. It can't edit the tests that judge it. |
| **[Review](workflow/5-review.md)** | A fresh agent looks for bugs and gaps against the spec. A second model joins for risky changes, and human review scales with risk. |
| **[QA](workflow/6-qa.md)** | Agents test staging against the spec and try to break it. A person signs off. |
| **[Release](workflow/7-release.md)** | An agent looks after the pull request and runs smoke checks after deployment. |

This is a default, not a rulebook. The [workflow](workflow/README.md) says what to skip for small changes and what to add for risky ones.

## Practices

Each page covers what to do, the evidence, when not to do it, and what would change the advice.

<!-- practices:start -->
| Practice | In short | Stage | Status |
|---|---|---|---|
| [Let the agent interview you, then build in a fresh session](practices/interview-to-spec.md) | The agent asks until it could write the spec. A new session builds from the file. | Shape | Emerging |
| [Run independent tasks in parallel, keep linked work together](practices/parallel-by-independence.md) | Separate tasks go to parallel cloud agents. Tightly linked work stays with one. | Split | Standard |
| [Give every unattended run a finish condition](practices/finish-condition.md) | Something other than the agent decides when the work is done. | Build | Standard |
| [Replace approval prompts with a classifier inside a sandbox](practices/contained-autonomy.md) | Auto mode judges each action. The sandbox limits what a wrong judgment can do. | Build | Standard |
| [Accept evidence, not claims](practices/evidence-over-claims.md) | The agent runs the real application and attaches what it saw for each criterion. | Prove | Standard |
| [Lock the tests that judge the work](practices/locked-acceptance-tests.md) | Agents may add tests, but can't change an acceptance test once it is committed. | Prove | Emerging |
| [Add a second model for risky changes](practices/second-model-for-risk.md) | Models from different vendors miss different bugs, so use both where a miss is costly. | Review | Emerging |
| [Spend human review where the risk is](practices/review-by-risk.md) | Mechanical changes merge on green checks. Money, data and logins get more eyes. | Review | Standard |
| [Use AI review to find bugs, never to certify](practices/review-finds-bugs.md) | A reviewer with fresh context reports problems. "No findings" approves nothing. | Review | Standard |
| [Enforce hard rules at the merge, not only in the editor](practices/enforce-at-merge.md) | Hooks give fast feedback, but some cloud agents never run them. The merge check always applies. | Always on | Standard |
| [Give optimization a number and a guardrail](practices/optimize-to-a-number.md) | Set a target the agent can measure, plus the numbers that must not get worse. | Always on | Emerging |
| [Put maintenance on a schedule](practices/scheduled-maintenance.md) | Agents handle dead code, flaky tests and outdated docs every week, in small pull requests. | Always on | Emerging |
| [Remove instructions as models improve](practices/shrink-the-setup.md) | Each new model is a reason to delete rules, not only to add features. | Always on | Emerging |
| [Write down decisions, not descriptions](practices/decisions-not-descriptions.md) | Context files hold what the code can't show. Overviews only add cost. | Always on | Standard |
<!-- practices:end -->

**Standard** means independent research, published production results, or documented behaviour anyone can check. **Emerging** means promising, but supported only by advice or practitioner reports so far. Advice that has stopped being true moves to [Retired](practices/retired.md).

## Use it

**In a project.** Install the kit, a Claude Code plugin with the skills, agents and merge guard used in the workflow:

```bash
claude plugin marketplace add MishaArc/ai-development-playbook
claude plugin install playbook@ai-development-playbook
```

Then run `/playbook:setup` inside the project. It adds principle files, a spec template and a check that keeps agents from changing the tests that judge them.

Cloud threads don't see plugins installed on your machine. To use the kit there, [enable it for your claude.ai account](https://code.claude.com/docs/en/claude-projects.md).

**As a reference.** Read the practice you need. They stand on their own and mostly apply to any coding agent.

## See it applied

[Protected files](examples/protected-files/README.md) follows the kit's own merge guard from spec to evidence.

## How it stays current

Every week a scheduled agent reads a [short list of sources](review/sources.md), re-checks the three practices that have gone longest without a check, and opens one pull request. A person decides what gets merged. The [prompt](review/weekly.md) sets the bar for changes, and the [changelog](CHANGELOG.md) records them.
