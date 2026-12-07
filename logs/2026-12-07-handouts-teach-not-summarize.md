# 2026-12-07 — Handouts and Study Guides Teach, Not Summarize

- **Date:** 2026-12-07
- **Component:** `econ-learn`, `shared` (file delivery, copied into every skill)
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The user reported that handouts made with the skills are hard and overview-style: someone new to the topic cannot follow them. On a recent multi-lecture study guide the user named three problems: it is hard to understand without background, its sections do not connect, and some graphs are not placed next to the text about them. "It is for understanding, not for summarizing."

Inspection of that guide (text only, not reproduced here because it is private course material) showed the patterns behind it: every term written as a "plain meaning, formula, example" entry, a figure for one section referred to from a much earlier one, figures floated by LaTeX away from their discussion, and no sentence linking one section to the next.

The existing `whole-lecture.md` already asked for a narrative and for figures "integrated with equations", but only as a design check, it named no reader, and a course-wide study guide could be read as a `course.md` task, which is about mapping material, not teaching it.

## Changes made

- `econ-learn/SKILL.md`: a Default that written notes, handouts and study guides assume a reader meeting the topic for the first time and aim at understanding; the route table sends handouts and study guides, single- or multi-lecture, to Whole lecture.
- `econ-learn/tasks/whole-lecture.md`: a "Reader" Default; the old "Build the lesson" section and its design check are replaced by "Write for understanding", whose backbone is a sequence of steps with connecting parts. It has four parts: plan the steps before writing (anchor in the source, write the storyline as a chain of steps, note what each step needs, choose one running example and the figures); write each step (question, concrete case, formal statement, meaning; define terms at first use; keep equations, words and figures together; each figure beside its explanation); connect the steps (roadmap, a connecting passage between steps, a recap that connects); and check as the newcomer. The Default "each block opens with its main result, then derives it" was removed: stating every result first is what made the guides read as hard overviews. The opening roadmap now says where the document is heading. "Teaching from zero" points to the new section instead of restating it.
- The user said their points were ideas, not a specification, and asked for whatever works best overall. A first draft added seven separate rules beside the existing design check; the final version merges both into one procedure, so the page is no longer than needed and no two passages say the same thing.
- After review, the user worried the rules would make handouts overly detailed, with an example after every term. A proportionality step was added: only the few core ideas on the storyline get the question, case, formal statement and meaning treatment, sharing the running example; a supporting term gets a one-line definition; length follows the source. The opening roadmap poses the steps as questions and says what the reader will be able to do, and results are kept for the closing recap. The newcomer check also asks what is longer than needed.
- A final read-through removed repetition left by the incremental edits (the length point stated four times, the supporting-term rule twice, a block-heading Default that overlapped the roadmap) and said that asking for a detailed handout counts as asking for practice questions, so it agrees with the skill's practice-question Default.
- At the user's request the page was then tightened from about 1,450 to about 980 words (603 before this change): the procedure is written as short imperative steps, the proportion rules are merged into planning and term definitions, and the Homework section is condensed. Dropped as low-value: "the most instructive order may begin with a picture", explaining each part of a formula, the example's closing sentence, and from Homework, that several lectures may build toward one problem set and the note to explain an exercise's prerequisites.
- The user then set the governing principle: "the job is to make someone understand, not to write a book". It now opens the section, with the instruction that brevity wins over any rule that adds length without understanding, and the length Default became "usually a few pages per lecture" instead of "no fixed length".
- The user asked what happens when someone wants a detailed handout or wants to learn a whole course, and asked that it reuse the skill's existing handout construction. "Teaching from zero" became "More depth, teaching from zero, or a whole course": the same steps and storyline, with more per step for a detailed handout (every derivation written out, a second example for the hardest ideas, check-yourself questions with answers at the back), and for a whole course a one-page Course Map from the existing template followed by one handout per lecture, each recalling what the previous one gave. No parallel rule set was added.
- The user asked why a handout request sometimes does not follow the learn skill's handout method. The index row that serves `whole-lecture.md` said "A whole lecture, notes, linking lectures, or another file" and never named a handout or study guide, so a "key terms study guide" could be routed to the term page and a course-wide guide to the course page, neither of which bundles the handout method. Fixed in `tools/build_link_editions.py` (the lecture row now reads "A lecture, notes, a handout or study guide, linking lectures, or another file"; the course row "Mapping a course, or a study log") and with one pointer line each in `term-or-screenshot.md` and `homework-exam.md`. The earlier STAT516 guide did reach the lecture page; it was written under the old rules.
- `econ-learn/tasks/course.md`: a study guide spanning the course is written by Whole lecture; Course only maps the material.
- `shared/deliver-file.md`: in TeX, place each figure right after its paragraph with `[H]` or `[!htbp]`, and confirm in the rendered pages that it landed on that page or the next.
- `econ-learn/templates/simple-notes-cn.tex`: the comment mentions `float` alongside `graphicx`.
- `tests/test_shared_and_defaults.py`: pins the new preference phrases.

## Files affected

- `skills/econ-learn/SKILL.md`, `skills/econ-learn/tasks/whole-lecture.md`, `skills/econ-learn/tasks/course.md`, `skills/econ-learn/templates/simple-notes-cn.tex`
- `shared/deliver-file.md` and its generated copies in each skill's `tasks/deliver-file.md`
- `link/` pages regenerated by `tools/build_all.py`
- `tests/test_shared_and_defaults.py`, `CHANGELOG.md`

## Behavior and compatibility

Requested notes, handouts and study guides should read as a lesson for a newcomer: questions before formulas, terms defined where they appear, worked steps, explicit transitions and figures beside their text. Chat answers are unchanged; they already follow "answer first, then build understanding". No interface, folder or format default changed. Link-edition users get the change on the next fetch with no re-paste.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Re-read the changed pages and links |
| Automated structural validation | Pass | `python3 tools/check_all.py`: build, structural validation, unit tests and whitespace all pass |
| Real slide / domain evaluation | Not run | No regenerated study guide yet; the next guide the user asks for is the first test |
| GitHub Actions or other CI | Pass | `structural-validation` passed on the pull request's commits |

## Known limitations and risks

The rules make documents longer when a newcomer needs more steps; "Being complete does not mean writing more" asks the agent to drop terms off the main thread rather than pad. Figure placement is checked by looking at rendered pages, which a host without page rendering cannot do.

## Follow-up

Regenerate one study guide from the same course with the new pages, the previous pages and no skill, and compare readability for a newcomer, section links and figure placement.
