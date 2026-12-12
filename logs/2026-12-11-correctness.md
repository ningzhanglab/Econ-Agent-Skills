# 2026-12-11 — Teaching assumptions and verification fixes

- **Date:** 2026-12-11
- **Component:** econ-learn, econ-research and evaluation checks
- **Change type:** Fixed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation and changes

A review found overgeneralized claims in six subject guides, a misleading Solow illustration and four reproducible checking errors.

- In `skills/econ-learn/guides/`, qualify claims about extrema, stationarity and forecasts, Euler conditions, mixing, returns, IV and OLS. In `examples/study-step-example.md`, distinguish capital growth from the change in levels.
- In `read_docx_math.py` and `reading-sources.md`, preserve explicit bar positions, follow [Word's omitted-position convention](https://learn.microsoft.com/en-us/openspecs/office_standards/ms-oi29500/36d53a31-5670-44a1-b0d7-6b9e8a79b3f0) and mark unsupported structures for visual inspection.
- In `skills/econ-research/scripts/verify_references.py`, compare the leading family field in comma-separated names or the final surname tokens in natural order.
- In `tests/behavioral_evals.py`, flag some guesses following an acknowledgment of missing evidence and answers given in words. Remove the stale case count in AGENTS.md. Regenerate link editions without changing routing or preferences.

## Evidence and limitations

- Four new regression tests failed on the old helpers and passed after the fixes. They cover Word bars, surname position, guessed equations and unsolicited corrections. The revised Solow example was checked numerically at capital levels 0.25, 1 and 4.
- After adding this record to resolve a missing changelog target, all checks passed locally (generated files, structure, 120 unit tests and whitespace).
- Live Crossref, Word rendering, GitHub Actions and new model comparisons on course material were not run during the review. No independent model runner was available. These checks establish no general change in teaching quality.

## Follow-up

Inspect ambiguous names and mathematical layouts manually. Pattern checks can miss paraphrases or flag acceptable answers. Compare real replies with the prior version and no skill before changing the workflow.
