# 2026-12-07 — econ-learn study: More Figures, Tables and Examples; Loose Structure

- **Date:** 2026-12-07
- **Component:** `econ-learn` (`tasks/study.md`)
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The user asked for more figures, tables and examples in handouts and for a check of any structure still fixed. Handouts made after the Figures guide left the bundle had far fewer figures; the guide is bundled again, and this states the preference in the page itself.

## Changes made

- Depth Default: "Use figures, tables and worked examples generously: wherever one would make an idea clearer, include it (from the course where it has one, otherwise drawn, tabulated or worked for the handout)". Pinned.
- Plan step 5 plans figures, tables and examples: a picture per mechanism, a table where things are compared, a worked case for each idea a reader would otherwise take on faith.
- Loosened fixed pieces found in a reread: the opening orients the reader ("for example" the steps as questions) instead of a set roadmap form; the multi-lecture map "often helps"; the recap's limitation "where one matters"; the main example "where it fits"; the detailed handout's second example "where an idea is hard"; teaching from zero "usually" one step per turn, without a fixed variant question.
- Kept, as the user's own choices: no chapter opens with a formula, labels by layout, the Notes check only when there is a correction, one connected guide.

## Files affected

`skills/econ-learn/tasks/study.md`, `tests/test_shared_and_defaults.py`, generated `link/`, `CHANGELOG.md`.

## Behavior and compatibility

More visuals by default; no new required section.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| Automated structural validation | Pass | `python3 tools/check_all.py` |
| Real handout | Not run | The user chose not to test further |

## Known limitations and next steps

None.
