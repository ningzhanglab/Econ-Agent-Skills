# 2026-12-07 — econ-learn study: Four More Fixed Forms Loosened

- **Date:** 2026-12-07
- **Component:** `econ-learn` (`tasks/study.md`)
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The user asked what else in the handout rules could be loosened. A reread of `study.md` and the pages bundled with it found four places that still fixed a form; the user asked to loosen them.

## Changes made

1. Several lectures: "usually one chapter per lecture (a short lecture may join its neighbor, a long one may take two)" (was one chapter per lecture).
2. Terms: defined at first use "briefly and in plain words" (was "in one plain sentence").
3. Check-yourself questions: "in whatever form suits the material (change a parameter or an assumption and ask what changes and why; judge, compare or explain)" (was each changing one parameter or assumption, answers after all of them).
4. Planning: the task sentence, storyline and per-step misconception note merged into one "Think through the storyline" step, stated as the agent's own preparation that does not appear in the document.

Kept: the user's own preferences and the guarantees (pages read reported in chat, exact notation, nothing invented); checking whether a course has exams before exam preparation; figure placement.

## Files affected

`skills/econ-learn/tasks/study.md`, `tests/test_shared_and_defaults.py` (three pins reworded), generated `link/`, `CHANGELOG.md`.

## Behavior and compatibility

No new requirement; three fixed forms become defaults and the planning is shorter.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| Automated structural validation | Pass | `python3 tools/check_all.py` |
| Real handout | Not run | The user chose not to test further |

## Known limitations and next steps

None.
