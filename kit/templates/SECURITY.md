# Security principles

## What we protect, and from whom

## Risk levels
The level decides how much human review a change gets.

| Level | Applies to | Review by a person |
|---|---|---|
| High | Money, user data, login, credentials, migrations, startup path | Two. Working alone: read every line yourself |
| Normal | Everything else that changes behaviour | One |
| Low | Docs, comments, test-only and mechanical changes | None, if all checks pass |

## Lines agents must not cross
Each line here also needs something that enforces it, such as a permission,
a hook or a merge check. A sentence in a file is only a request.
