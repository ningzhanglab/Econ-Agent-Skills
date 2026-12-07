# 2026-12-07 — Study Handouts: Readable for a Newcomer Under the Guarantees

- **Date:** 2026-12-07
- **Component:** `econ-learn` (`tasks/study.md`), link editions
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

In another chat the user generated a handout ("v5") with the current `study` page and found it harder for a newcomer than an earlier version ("v3.1"). That chat's diagnosis: the source-fidelity rules pull the handout toward reproducing the lecture; the running example was a constructed model rather than the course's own data; the check-yourself rule pushes more derivation into the text; and the study route page is long (about 6,100 words). It proposed five changes. This repository's review kept the direction but corrected two points: the 6,100 words are the bundled route page (`study.md` itself is about 1,430 words), and moving suspected source errors to an appendix would break guarantee 1 (an error is flagged beside the original). The user asked to apply the revised version.

## Changes made

- **Guarantees versus teaching:** a paragraph in "Write for understanding": the guarantees decide what is said (exact symbols and conditions, nothing invented), not how it is taught; order, examples and depth follow the study page.
- **Running example:** prefer one the course already uses (its dataset, software output or worked example); construct one only when the course has none, labeled illustrative.
- **Labels in a document:** at the switches between source, derivation and addition, not every sentence. A suspected source error gets a short note beside the expression; a longer discussion may follow at the end of the chapter.
- **Derivation boxes:** longer algebra goes in a marked derivation box right after the step; the text keeps the steps a newcomer needs. The check-yourself test now accepts steps found in the text or its derivation box; a detailed handout writes long derivations in boxes.
- **Route page:** the `study` route links the Figures and Reading sources guides instead of bundling them (moved to `LINKED_ONLY`). The route page drops from about 6,100 to 5,100 words.
- Pinned phrases added in `tests/test_shared_and_defaults.py`; the link test now checks only the field guides on the `solve` route.

## Files affected

- `skills/econ-learn/tasks/study.md`
- `tools/build_link_editions.py` and the generated `link/`
- `tests/test_shared_and_defaults.py`, `tests/test_link_editions.py`
- `CHANGELOG.md`

## Behavior and compatibility

Handouts should read more like teaching: fewer inline labels, the course's own example where one exists, long algebra set apart. Fidelity rules are unchanged. A web chat on the `study` route opens the two guides by link when it needs them, which can mean one or two more fetches. The route address is unchanged.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | `study.md` reread; guarantees in `SKILL.md` unchanged |
| Automated structural validation | See commit | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Not run | The v6 handout and its blind comparison with v3.1 and v5 were not run in this session; the course material and the earlier versions are in the other chat |
| GitHub Actions or other CI | See commit | |

## Known limitations and risks

- One handout comparison (v5 against v3.1) motivates the change; the diagnosis is the other chat's reading, not a controlled test.
- Linking the guides may lead a web chat to skip the formula re-read in Reading sources; `SKILL.md` keeps the short warning about the textbook form.

## Follow-up

- Generate v6 from zero with this page and grade it blind against v3.1 and v5; record the result here as a new log.
