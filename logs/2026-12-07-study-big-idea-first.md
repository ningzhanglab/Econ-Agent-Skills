# 2026-12-07 — Study Handouts: the Big Idea First, by Default

- **Date:** 2026-12-07
- **Component:** `econ-learn` (`tasks/study.md`)
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The user compared three nine-lecture study guides for one time-series course: v3.1 (made before the recent study changes) and v7 and v8 (made with them). Read by the agent in this session (opening chapters as rendered pages, the rest as extracted text):

| | v3.1 | v7 | v8 |
| --- | --- | --- | --- |
| Pages / words | 31 / ~10,500 | 36 / ~17,800 | 36 / ~17,100 |
| Figures | 26 | 12 | 14 |

v7 and v8 followed the lecture closely, with full derivations and a Notes check that found real slips, but were denser and some chapters opened with formulas (v8 Note 2 starts from the linear-process representation and its sums). v3.1 built each idea from a problem, a tiny hand example and a picture before the formula. The user asked to make the v3.1 style the default for handouts: understand the big idea first, without much emphasis on deriving formulas.

## Changes made

- New Default **Depth: the big idea first.** The reader should know what each idea is for, how it works and when it applies; each step keeps only the formulas needed to state the idea and do the target task, explained in words; derivations are short or left out, and full ones come in a detailed handout or on request. No chapter opens with a formula or a theorem.
- New Default **Pictures and hand examples: generous.** A figure for each core idea where one can show it, a tiny hand-checkable case, short paragraphs.
- "Write each step" gives the formula with "only the steps the reader needs to use it" instead of every intermediate step a newcomer could not fill in.
- Check-yourself questions test the idea, not a derivation the text left out.
- The user then placed v7/v8 as the medium level: the **detailed handout** (on request, and the default for a written exam review) follows the lecture's formulas and derivations closely, writes out the key derivations, works the course's own numbers by hand and adds a second example for the hardest ideas, but each chapter still opens with the problem and the idea. The exam-preparation bullet points a written review to it.
- Fidelity rules are unchanged: the lecture's notation, the labels by layout and the Notes check stay.

## Files affected

- `skills/econ-learn/tasks/study.md`
- `tests/test_shared_and_defaults.py` (two pinned phrases); generated `link/`; `CHANGELOG.md`

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | `study.md` reread |
| Automated structural validation | See commit | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Partial | v3.1, v7 and v8 read and compared as above; no guide made with this change yet |
| GitHub Actions or other CI | See commit | |

## Known limitations and risks

- A gist-first handout may leave out a derivation the course examines; the student asks for a detailed handout for exam depth.
- The comparison is one course, one reader, three versions.

## Follow-up

- Generate v9 with this page and compare it with v3.1 and v8 on readability and fidelity.
