# 2026-12-07 — econ-learn: Whole-Skill Review, Conflicts and Repetition Fixed

- **Date:** 2026-12-07
- **Component:** `econ-learn`
- **Change type:** Fixed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

After a day of changes to the `study` and `explain` pages, the user asked for a full reread of `econ-learn` for verbosity and anything inappropriate. The reread (SKILL.md, all task pages and guides; templates and examples skimmed) found seven conflicts or stale phrases and nine repetitions. The user asked to fix all of them.

## Changes made

Conflicts and stale wording:

1. `study.md` "Write each step": the hand example is "a tiny case: from the main example, or a few illustrative numbers" (was "the running example", which contradicted the new hand-example Default).
2. `guides/reading-sources.md`: a handout's error in the lecture follows Study's rule (corrected form, mark, Notes check), not "restore the source's version".
3. `SKILL.md` "Three labels": in a handout or study guide the labels are shown by layout.
4. `study.md`: the order exceptions (a proof starts from its assumptions) apply inside a chapter, so they no longer clash with "no chapter opens with a formula or a theorem".
5. `study.md` Coverage: a Figure Index only when it helps or the student asks, matching the indexes Default.
6. `check.md`: the stale "the Why page" pointer now names Explain.
7. "Handbook" (undefined) becomes "study guide or handbook" in the routing table and study page, and "study guide" in Figures.

Repetition:

8. `SKILL.md` said three times that a quick step needs no other page; once now (in the mode table).
9. `course.md` repeated the indexes Default from `SKILL.md`; removed.
10. `study.md` step 1 dropped its "when shortening" sentence (the Length Default and the newcomer check say it).
11. "Check-yourself questions test the idea" moved into the check-yourself bullet.
12. "No chapter opens with a formula or a theorem" moved to the Order Default, for both depths; removed from the detailed-handout bullet.
13. `study.md` Plan step 4 (main example) split into sub-points; figures became step 5. No text removed.
14. `solve.md` "Course rules" Default removed (the Course integrity rules section covers it).
15. `guides/time-series.md`: the generic "Start from the real learning task" section and the restated source and labeling rules removed; domain checks, traps and the note on earlier generated materials kept.
16. `guides/figures.md`: the opening paragraph that restated How to teach is one sentence.

## Files affected

`skills/econ-learn/SKILL.md`, `tasks/study.md`, `tasks/check.md`, `tasks/course.md`, `tasks/solve.md`, `guides/reading-sources.md`, `guides/figures.md`, `guides/time-series.md`; generated `link/`; `CHANGELOG.md`.

## Behavior and compatibility

No preference or guarantee changed. Rules that contradicted each other now agree, and several are stated once.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Touched sections reread |
| Automated structural validation | Pass | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Not run | Editorial consistency fixes |
| GitHub Actions or other CI | See commit | |

## Known limitations

- Templates and examples were skimmed, not reviewed line by line.
