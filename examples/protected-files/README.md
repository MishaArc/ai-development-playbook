# Example: protected files

The kit's [merge guard](../../kit/scripts/guard.py) stops agents from changing the tests that judge them. It is small, but it has a clear way to go wrong: a guard that quietly lets things through is worse than none.

- [Spec](spec.md): what it has to do, and what it leaves out
- [Evidence](evidence.md): what happened when it ran, including two weak tests it exposed
- [Tests](../../tests/test_guard.py): 21 cases against real git repositories

## What it shows
**Proving the tests, not only the code.** All tests passed at first. Then the guard was broken on purpose in eight ways, and two of the breaks went unnoticed. A passing suite had been hiding gaps in exactly the cases that matter.

**Attacking it, not only testing it.** A separate review then found four ways past the guard that every test had missed. The [evidence](evidence.md#independent-review) lists them.

## Not done yet
- The spec was written together with the code, not approved first. The next example should start from a merged spec.
- On GitHub, a label added by hand and a rule that makes the check required are [still to be tried](evidence.md#on-github).
