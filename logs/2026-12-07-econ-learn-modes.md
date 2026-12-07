# 2026-12-07 — econ-learn Routes by Mode; a Check Page; Handout Fixes

- **Date:** 2026-12-07
- **Component:** `econ-learn`, `econ-present`, `shared` (template, file delivery), link editions, tests
- **Change type:** Changed / Added
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

A review of the two handout changes ([Teach, not summarize](2026-12-07-handouts-teach-not-summarize.md), [One connected guide](2026-12-07-handouts-one-connected-guide.md)) found that most remaining problems came from structure, not from the handout rules themselves:

- `SKILL.md` stated rules for every request that fit only one kind: "answer first" contradicted the handout's question-first roadmap, and the practice-question Default needed an exception for a guide's check-yourself answers.
- The skill's description never said "handout" or "study guide", so a request in those words might not load the skill, and `econ-present` also offers a handout.
- Both notes templates pushed a summary layout: the shared English one was a homework skeleton (Introduction / Main Discussion / Part (a) / Conclusion) and the Chinese one split "model and derivation" from "intuition", which the handout page forbids.
- No page covered the student's own work: checking a homework answer, "is my understanding right?", course code, or "quiz me".
- The handout page repeated rules held elsewhere (economic meaning, tiny examples, figure reading, Homework labeling) and used only one course's examples.
- A single-lecture handout had no check-yourself questions after the second change.

The user proposed regrouping the skill by direction (homework, questions, handouts, teaching) and accepted a classification by what the student wants to take away. The user's decisions: `check` points out errors and does not correct until asked; coding problem sets are `solve`; record the modes in DESIGN_V2; one PR. The user noted that the shared link, not a zip install, is the default way the skills are used, so the mode names became the route names. The first mode was drafted as `understand` and renamed `explain` at the user's suggestion: like `solve` and `check` it names what the agent does, it matches how students phrase the request, and it is not confused with `study`.

## Changes made

- **Modes.** `econ-learn/SKILL.md` routes by five modes: `explain`, `solve`, `check`, `study`, `course`, each with what the student wants, the page to open and when it is finished. "Answer first" is now the `explain` mode's opening; the global teaching habits keep diagnosis, economic meaning, visuals and checking intuition. The practice-question, handout-reader and teach-from-zero Defaults moved to their pages. The description names all modes, including handouts, study guides, checking work and quizzes.
- **Renamed task pages:** `term-or-screenshot` → `explain-term`, `explain` → `explain-why`, `derive` → `explain-derive`, `paper` → `explain-paper`, `cross-lecture` → `explain-connect`, `homework-exam` → `solve`, `whole-lecture` → `study`. Content is unchanged except as listed here.
- **New `tasks/check.md`:** errors, not corrections (place, kind and reason for each error; no corrected step until asked); verdict first; the instructor's method is the reference and another valid method is not an error; a carried-forward error is not counted twice; "is my understanding right?" splits the claims; code is judged by running it, not rewritten; "quiz me" asks one Professor-constructed question at a time; graded work follows the integrity rules. `explain-why`'s "No quiz" became "No unrequested quiz".
- **`solve.md`:** a coding step (the course's language, numbers only from a run); exam preparation moved: the written review to `study`, practice questions to `check`.
- **`study.md` (handout fixes):** a Default that the document opens with the question; plan by naming the task the reader will be able to do, then the storyline; the five-part step order is a default, with a proof starting from its assumptions and a mechanism possibly from its picture; shortening keeps the hand-worked steps and the conditions; numbers only where the material has a numerical case; check-yourself questions are variants that change one parameter or assumption, in every handout (before the recap in a single handout, at each chapter's end in a guide), answers after all of a chapter's questions; the newcomer check adds solving one variant from the text alone; the roadmap doubles as the table of contents; teaching from zero in chat goes one step per turn; the exam-review section moved here from the homework page. Removed as duplicates: closing with the economic meaning (in `SKILL.md`), telling the reader what to look at in a figure (in the Figures guide), the Homework notation-mapping and origin-labeling rules (in `solve.md`), and the whole-course sentence that restated the Several-lectures Default. Terminology is now chapter and step; the comparison and course examples no longer name one course's models.
- **`econ-present`:** the article handout is a prose version of the talk; a handout or study guide for learning is `econ-learn` (also in its description).
- **Templates:** the shared English template (copied into `econ-learn`, `econ-present` and `econ-write`) and the Chinese notes template now have a neutral body; the section structure comes from the task.
- **Shared file delivery:** the figure-placement rule applies to documents; slides place figures by frame.
- **Link editions:** the routes `term`, `paper`, `homework` and `lecture` fold into `explain` (which now covers every one-point question), `solve`, `check` and `study`; `course` is unchanged. Nine routes in all instead of ten.
- **Tests:** pinned phrases moved with their rules and added for `check` and `study`; route names updated in the link tests, behavioral case E07 and the manual route evaluation (two new cases); two manual professor cases added (61: checking an answer; 62: a study guide a newcomer can use).
- **Docs:** DESIGN_V2 amendment; README capabilities, examples and task list.

**Correction to [Teach, not summarize](2026-12-07-handouts-teach-not-summarize.md):** its Known limitations quote "Being complete does not mean writing more"; that sentence was removed before that change merged and does not appear in the page.

## Files affected

- `skills/econ-learn/SKILL.md`, all of `skills/econ-learn/tasks/` (renames, `check.md` new), the six field guides (links only), `templates/simple-notes-cn.tex`
- `skills/econ-present/SKILL.md`
- `shared/templates/simple-handout.tex`, `shared/deliver-file.md` and their generated copies
- `tools/build_link_editions.py` and the regenerated `link/`
- `tests/test_shared_and_defaults.py`, `tests/test_link_editions.py`, `tests/test_professor_contracts.py`, `tests/behavioral_evals.py`, `tests/link-route-evaluation.md`, `tests/professor-evaluation.md`
- `DESIGN_V2.md`, `README.md`, `CHANGELOG.md`; link repairs in `DESIGN_V1.md` and older CHANGELOG entries

## Behavior and compatibility

- Replies following a link page now start with `Skill: explain`, `solve`, `check` or `study` instead of `term`, `paper`, `homework` or `lecture`; `explain` keeps its name with a wider scope.
- **The one-link setup needs no change. The longer router block must be re-pasted**; the old route addresses no longer exist.
- "Is my answer right?" now gets errors located and explained without a corrected solution until the student asks.
- A single-lecture handout now has check-yourself questions.
- `SKILL.md` grew from about 2,090 to 2,190 words: the mode table added more than the moved rules removed.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Re-read the changed pages and links |
| Automated structural validation | Pass | `python3 tools/check_all.py`: build, structural validation, unit tests and whitespace all pass |
| Templates compile | Pass | English template with `latexmk -pdf`, Chinese with `latexmk -xelatex` |
| Real slide / domain evaluation | Not run at commit time | Run afterwards: see [the evaluation log](2026-12-07-econ-learn-modes-evaluation.md) |
| GitHub Actions or other CI | See PR | Runs on the pull request |

## Known limitations and risks

- The mode boundary between `check` and `econ-analysis` for a derivation of unclear origin relies on the message: course work goes to `check`, the student's research to `econ-analysis`.
- The `explain` route bundles five pages; it fits the route budget, but a reader that truncates long pages would reach the paper and connect pages last.
- The handout rules still rest on one course's comparison of two guides.

## Follow-up

Run one real request per mode with these pages, the previous main and no skill, on material from two different kinds of course (for example time series and macro theory), and record the result. Decide then whether the `explain` pages should merge.
