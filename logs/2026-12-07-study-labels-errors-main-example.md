# 2026-12-07 — Study Handouts: Labels by Layout, Corrected Errors Marked, One Main Example

- **Date:** 2026-12-07
- **Component:** `econ-learn` (`tasks/study.md`, one pointer in `SKILL.md`)
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The user read a nine-lecture study guide ("v6") made with the [previous study change](2026-12-07-study-readable-for-newcomers.md) and found three problems: source labels too dense, so the text read in fragments; suspected lecture errors in colored text inside the body, interrupting reading; and no rule for when one running example cannot cover all lectures (v6 switched to other course examples in chapters 6–9, which the user judged right).

## Changes made

- **Labels by layout, explained once:** one sentence at the start of the document gives the convention: unmarked text follows the lecture, a derivation box holds what is derived, an Aside box holds additions (textbook variants, outside results, analogies, illustrative numbers). No other source labels in the text. Replaces "label at the switches".
- **Errors in the lecture (user's decision):** the text uses the corrected form with a footnote mark beside it, no colored text. Each chapter ends with a Notes check listing the lecture's form, the correction and the reason. The text mentions it only when it would confuse the reader. Only a checked correction (by derivation or by the source elsewhere) goes in the text; when unsure, the lecture's form stays and is listed as a question.
- **One main example:** carried through as many chapters as it fits; switched only when it lacks a feature a chapter needs, preferring a course example, with one sentence on what it lacks and what the new one adds, and a return to it when it fits again. The multi-lecture roadmap lists each chapter's example. The "Several lectures" Default now says "one main example".
- `SKILL.md`: the "inconsistent source is shown as written" rule points to the handout rule.
- Pins updated in `tests/test_shared_and_defaults.py`.

## Decision on guarantee 1

The shared guarantee says a suspected error is "flagged beside the original, not silently fixed". The repository's review proposed keeping the lecture's form in the text with a footnote. The user decided that a handout's text uses the correct form, marked. The correction is not silent (footnote mark beside it, original and reason in the chapter's Notes check), and the "only when checked" condition keeps an uncertain reading from replacing the lecture. Answers in chat and other modes are unchanged.

## Files affected

- `skills/econ-learn/tasks/study.md`, `skills/econ-learn/SKILL.md`
- `tests/test_shared_and_defaults.py`; generated `link/`; `CHANGELOG.md`

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | `study.md` reread |
| Automated structural validation | See commit | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Not run | v6 was read by the user in another chat; no v7 generated here |
| GitHub Actions or other CI | See commit | |

## Known limitations and risks

- A wrong correction judged "checked" would reach the reader as the main form; the Notes check keeps the lecture's form visible.
- The notes templates have no derivation, Aside or Notes check environment; the agent builds them in each file.

## Follow-up

- Generate v7 and compare its readability with v6 and v3.1.
