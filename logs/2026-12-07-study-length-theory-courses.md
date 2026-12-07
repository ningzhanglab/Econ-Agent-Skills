# 2026-12-07 — econ-learn study: Length Without a Pattern; Theory Courses

- **Date:** 2026-12-07
- **Component:** `econ-learn` (`tasks/study.md`)
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The user asked whether the new Length Default ("give each idea room for its picture and its hand example; a lecture often takes a few pages") set a fixed pattern, and how a purely theoretical course would be handled. Read literally, it implied a picture and a hand example for every idea and a page count per lecture. For a theory course, "derivations are short or left out" could drop the reasoning of a proof, which there is the content, and the main-question example was data-flavored.

## Changes made

1. Length: "no upper limit, for a lecture or a whole course. Do not compress to save space: give each idea the room it needs to be understood."
2. Depth: "In a theory course the idea of a proof is part of the big idea: say in words why it works, with the full proof in a derivation box or the detailed handout."
3. Main question example adds *when does an equilibrium exist, and what does it look like?*
4. Two phrases pinned.

## Files affected

`skills/econ-learn/tasks/study.md`, `tests/test_shared_and_defaults.py`, generated `link/`, `CHANGELOG.md`.

## Behavior and compatibility

Looser; no new requirement.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| Automated structural validation | Pass | `python3 tools/check_all.py` |
| Real handout | Not run | Not regenerated |

## Known limitations and next steps

None.
