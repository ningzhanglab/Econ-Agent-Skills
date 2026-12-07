# 2026-12-07 — Study Handouts: a Lecture Built Around Its Own Example

- **Date:** 2026-12-07
- **Component:** `econ-learn` (`tasks/study.md`)
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The [main-example rule](2026-12-07-study-labels-errors-main-example.md) switches away from the main example only when it lacks a feature. The user asked what happens when a lecture is mainly about one example and the main example also fits. Under that rule the main example would stay and the lecture's own example, which the course teaches and may test, would be sidelined.

## Changes made

- In `study.md` Plan step 4: when a lecture is built around its own example (most of its derivations, figures or results rest on it), that example leads the chapter even if the main one fits; the main example appears in one short paragraph for comparison, and the roadmap names both. When the lecture's example is incidental, the main example stays and the lecture's is pointed to in one line.
- Pinned phrase added in `tests/test_shared_and_defaults.py`.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Step 4 reread |
| Automated structural validation | See commit | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Not run | No handout generated with this rule yet |
| GitHub Actions or other CI | See commit | |

## Known limitations

- "Built around" is a judgment; the test given (most derivations, figures or results rest on the example) may be borderline for a lecture split between two examples.

## Follow-up

- Check the rule in the next generated guide (v7).
