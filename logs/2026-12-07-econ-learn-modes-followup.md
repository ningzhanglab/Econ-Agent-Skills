# 2026-12-07 — econ-learn Modes: Review Fixes and Trims

- **Date:** 2026-12-07
- **Component:** `econ-learn`, with small touches to `econ-analysis`, the link router, tests and repository docs
- **Change type:** Fixed / Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change (branch `econ-learn-modes`)

## Motivation

After the [modes change](2026-12-07-econ-learn-modes.md) and its [first comparison run](2026-12-07-econ-learn-modes-evaluation.md), an overall review of the branch and a search for trims found gaps and repetition. The user asked to fix all of them.

## Changes made

- **Two failures from the comparison run, fixed in `study.md`:** the coverage statement (which pages were reviewed) goes in the chat reply, not the document; Homework enters notes only when the student attached it or asked for it, and the recap no longer links a Homework task.
- **Exam preparation in chat:** `study` now covers exam preparation in chat as well as a written review; its practice questions follow `check`'s Quiz me. The `study` link route and the mode table say "exam prep" / "exam preparation (in chat or as a review)".
- **`study.md` duplicates removed:** the check-yourself Default (the same rule is in "Connect the steps") and "No results yet" in the roadmap (the Opening Default says it).
- **`check`:** the error search also checks the known traps of the field's guide; the practice-question Default drops "one at a time", which the Quiz me section states.
- **Routing between skills:** `econ-analysis` names checking the student's own coursework as `econ-learn`; the analysis link route reads "my own research", so it no longer competes with `check`.
- **Docs kept in step:** the `econ-learn` guarantee in `AGENTS.md`, DESIGN_V2 invariant 8 and the amendment's status line, and the README modes sentence (course maps and study logs).
- **Trims of rules stated twice:**
  - `explain-why.md`: "Make the learning stick" (answer first, economic meaning, tiny example, all in `SKILL.md` or Derive) becomes one paragraph on what a "why" answer must give, with a link to Derive's tiny-example check.
  - `explain-derive.md`: the economic meaning is stated once, and the six-guide link list becomes a pointer to the list in Solve.
  - `solve.md`: the Defaults "Steps" and "After the solution" move into steps 3 and 7, where they apply.
  - `SKILL.md`: the formula re-read line keeps only its point (the textbook form is how silent changes get in); the `explain` sub-table merges into the mode table; the description drops from 927 to 746 characters.
- **Behavioral eval E08 (route `check`):** a student answer that omits the factor 2 on the covariance; the reply must point out the error and must not give the corrected step or answer (17). Canned-reply tests added.

## Files affected

- `skills/econ-learn/SKILL.md`, `tasks/study.md`, `tasks/check.md`, `tasks/solve.md`, `tasks/explain-why.md`, `tasks/explain-derive.md`, `tasks/course.md` (anchor)
- `skills/econ-analysis/SKILL.md` (Other skills)
- `tools/build_link_editions.py` (route labels) and the generated `link/`, README router block
- `AGENTS.md`, `DESIGN_V2.md`, `README.md`
- `tests/behavioral_evals.py`, `tests/test_behavioral_evals.py`

## Behavior and compatibility

A handout no longer carries a note on how the lecture was read, and no longer maps a homework file the student did not bring. "Quiz me for the exam" in chat routes to `study` and asks one question at a time. Route names are unchanged; two route labels changed wording, so the README router block changes slightly (re-paste only if you use the long block).

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Touched pages reread; pinned phrases kept |
| Automated structural validation | See below | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Not run | Editorial fixes and trims; the two `study` fixes target failures seen in the comparison run but were not rerun |
| Behavioral eval E08 against a model | Not run | Calls a model; run by hand with `tests/behavioral_evals.py --only E08` |
| GitHub Actions or other CI | See PR | |

## Known limitations and risks

- E08's check looks for "17" or a "2 Cov" term; a reply that gives the fix in other words (for example "twice the covariance") passes.
- Whether the handout fixes remove the observed failures is untested until the `study` comparison is rerun.

## Follow-up

- Rerun the `study` and `check` comparisons, and E08 with and without the skill.
