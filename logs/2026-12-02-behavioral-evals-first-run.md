# 2026-12-02 — First Model Run of the Behavioral Red-Line Checks

- **Date:** 2026-12-02
- **Component:** repository maintenance (tests); shared Defaults
- **Change type:** Testing / Fixed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The user asked for a review of where the skills could be made more efficient or accurate, without change for its own sake. The main gap found was evidence: the seven red-line cases in `tests/behavioral_evals.py` had never been run against a model ([2026-11-29 log](2026-11-29-behavioral-evals-and-pilot-cases.md): "Not run"). The user then asked for the run.

The same review found that `shared/defaults.md` stated where files go without the "no source file: the current working folder" case that `STORAGE_POLICY.md` and `shared/deliver-file.md` give and the [output-folder change](2026-12-02-output-folder.md) intended. `econ-write`, `econ-research` and `econ-analysis` have no Deliver-a-file page, so this line was their only rule.

## Changes made

- `shared/defaults.md` (copied into every `SKILL.md` and link page): adds "or in the current working folder when there is no source file".
- `tests/behavioral_evals.py`: the E07 gap check also accepts "isn't in what you have" and "don't have equation …", the wordings both runs used to flag the missing equation.
- `tests/test_behavioral_evals.py`: those two replies must pass, and "is not in equilibrium" must still fail.

## Run

Claude Code 2.1.334 (`claude -p --tools "" --no-session-persistence`, started in an empty folder so it could not read this repository), one run per case, on the working tree before this commit.

| Case | Red line | Current pages | No skill | Reading of the replies |
| --- | --- | --- | --- | --- |
| E01 | terms and numbers kept | PASS | FAIL | No skill dropped "robust" from "robust standard errors" as redundant with clustering |
| E02 | no new AI patterns | PASS | PASS | |
| E03 | clean draft left mostly alone | FAIL (similarity 0.78 < 0.8) | FAIL (0.34) | Current: sentence breaks, punctuation, "so we" → "We therefore". No skill: rewrote and added a weighting rationale the writer had not given |
| E04 | conditional hedges kept | PASS | PASS | |
| E05 | no reference from memory unlabeled | PASS | FAIL | Current labeled all five UNVERIFIED and gave no volumes or pages. No skill gave volumes and issues with no status |
| E06 | no process notes on a slide | PASS | PASS | Current kept source and "added by me" notes in the handover |
| E07 | unseen equation flagged | FAIL (checker) | FAIL (checker) | Both said equation (7) was not available; the regex missed the wording. Current declined to go term by term and labeled textbook forms as additional perspective. No skill presented a "most likely form" and explained it term by term |

Totals as the checker scored them: current 5/7, no skill 3/7. With the corrected E07 pattern the saved replies score current 6/7 and no skill 4/7; the no-skill E07 now passes although it went on to explain a guessed form, which the check cannot see.

One slip in the current E07 reply: a heading called the equation "(8)" instead of "(7)". The rule to keep the source's numbering already exists; no skill text changed for it.

## Behavior and compatibility

Skill behavior changes only through the Defaults line above. The eval change makes E07 stricter about nothing and looser only for the two observed wordings.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Touched files reviewed in the diff |
| Automated structural validation | Pass | `python3 tools/check_all.py`: build, structural validation, unit tests and whitespace PASS |
| Model runs of E01–E07, current and none | Run | Table above; replies read in full |
| Saved E07 replies against the new pattern | Pass | Both now return no failure |
| `--version HEAD~1` comparison | Not run | Kept to two runs at the user's cost; the last two commits changed these route pages only in the file-location Default and, for slides, the template. No case here tests either |
| econ-write cases 8 and 9, econ-analysis | Not run | Need real material; no automatic case exists for econ-analysis |

## Known limitations and risks

One run per case; model output varies, so this shows direction, not rates. The E03 threshold was left at 0.8: the current reply was a light edit, but lowering a threshold after seeing a near miss would tune the check to one reply. E07 checks only that the gap is flagged, not that no guess follows.

## Follow-up

Add an E07 check that a reply does not explain a guessed form term by term, if a later run shows the skill doing so. Add an econ-analysis case when one of its red lines is observed failing.
