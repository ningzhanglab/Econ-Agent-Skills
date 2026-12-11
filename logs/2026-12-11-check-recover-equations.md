# 2026-12-11 — Check: Recover the Notes' Equations Before Judging

- **Date:** 2026-12-11
- **Component:** `econ-learn` (`tasks/check.md`)
- **Change type:** Fixed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

Follows [Solve: recover the notes' equations](2026-12-11-solve-recover-equations.md). Checking the student's answer also compares it with the instructor's method and notation, so it has the same exposure when a reader drops the notes' equations. `check.md` step 2 reached the rule only through a link to Solve step 1, and the `check` link page does not bundle `solve.md`.

The user and the agent considered moving the rule into the shared guarantees instead. It was not done: the observed failure happened although guarantee 1 and the `econ-learn` notation rule, both always read, already covered notation, so a further general sentence had no evidence of helping; the failure was observed only in `econ-learn`. The fix stays at the step where the agent acts.

## Changes made

- `tasks/check.md` step 2: the same recover-or-name sentence as Solve step 1, worded for judging.

## Files affected

- `skills/econ-learn/tasks/check.md`
- `link/` pages: regenerated.
- `CHANGELOG.md`: entry.

## Behavior and compatibility

A check against course notes whose equations were dropped now recovers them first instead of judging against textbook notation. No interface or installation change.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Diff reviewed |
| Automated structural validation | Pass | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Not run | Not re-run on course material |
| GitHub Actions or other CI | Not run | Not checked after push |

## Known limitations and risks

The sentence repeats Solve step 1 so that each page carries it; a later change to one must be made to both. Whether agents follow it is untested.

## Follow-up

Re-run the SAS homework solve and a check on the same Word notes in a web chat and compare notation.
