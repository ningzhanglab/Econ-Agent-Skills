# 2026-12-07 — econ-learn study: Room per Idea, a Concrete Main Question, Leftovers Removed

- **Date:** 2026-12-07
- **Component:** `econ-learn` (`tasks/study.md`, `SKILL.md`, templates, example), `shared/deliver-file.md`, README, DESIGN_V2
- **Change type:** Changed / Fixed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The user generated a new nine-lecture handout with the loosened rules and compared it with the earlier handout they preferred. The new one was accurate (conditions kept, real slips corrected, figures from course data) but compressed: 18 pages against 31, 12 figures against 29, and about twice the share of formula lines. Its main question was abstract, the main dataset appeared only from chapter 3, and the intervention chapter again used made-up numbers although the course applies its main dataset to an intervention. The preferred handout had been made under "usually a few pages per lecture" and opened with a concrete question about the main dataset that the first five chapters answered.

## Changes made

1. Length Default: "no upper limit, for a lecture or a whole course. Give each idea room for its picture and its hand example rather than compressing; a lecture often takes a few pages." (was "no target").
2. Main example: "pose the guide's question about it in concrete terms (for example, *what will this series do next, and how sure can we be?*), so later chapters come back to answer it."
3. Leftovers found in a review of everything the study route bundles:
   - `shared/deliver-file.md` Compile step 2 still asked for a formula-by-formula re-check; a study guide or learning handout now quotes formulas as written without it.
   - `SKILL.md`: "a rigorous short answer can be better than a five-page note" is scoped to a question, so it no longer pushes a study guide to compress.
   - Both notes templates' comments listed illustrative numbers and analogies under `aside`; now "off the storyline (textbook variant, outside result)", as in `study.md`.
   - The gist-first example no longer prescribes where check-yourself answers go.
   - README and DESIGN_V2 described the old finish line (practice variants solvable from the text alone); updated.
4. Pins updated: the Length phrase, the main-question phrase, the capitalized switch phrase.

## Files affected

`skills/econ-learn/tasks/study.md`, `skills/econ-learn/SKILL.md`, `skills/econ-learn/templates/simple-notes.tex`, `simple-notes-cn.tex`, `skills/econ-learn/examples/study-step-example.md`, `shared/deliver-file.md` (and its generated copies), `README.md`, `DESIGN_V2.md`, `tests/test_shared_and_defaults.py`, generated `link/`, `CHANGELOG.md`.

## Behavior and compatibility

Study guides should be longer and less compressed by default; `econ-present` keeps the formula re-check for its documents.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| Automated structural validation | Pass | `python3 tools/check_all.py` |
| Real handout | Not run | Not regenerated after this change |

## Known limitations and next steps

- One handout per version; the compression may also depend on the prompt and model.
