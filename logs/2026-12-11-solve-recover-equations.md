# 2026-12-11 — Solve: Recover the Notes' Equations Before Solving

- **Date:** 2026-12-11
- **Component:** `econ-learn` (`tasks/solve.md`)
- **Change type:** Fixed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The user reported that homework solutions sometimes did not use the course's notation or solving style. In one observed Claude.ai run (`Skill: solve · 80fb2b`, a time-series final exam), the course notes were read through Google Drive, and the reader dropped every equation from the Word files. The agent noticed this, did not recover the equations, and solved Question 4 in textbook notation ($\sigma_t^2$, $\epsilon_t$, $r_t$) instead of the instructor's ($h_t$, $\varepsilon_t$, $x_t$, $N_{t-1}$). It converted the `.docx` files with pandoc only when the user asked, although it had already done so for the exam file. The numbers came from the SAS output and were unaffected.

The rules that cover this already existed: notation locked to the source (`SKILL.md`) and the `.docx` warning in `guides/reading-sources.md`. But the guide is consulted only when the agent judges the situation to apply, and `tasks/solve.md` step 1 said what to do when no material is found, not when material is found with its equations missing.

## Changes made

- `tasks/solve.md` step 1: if the material was found but its equations did not come through, recover them from the file itself before solving (pointing to Reading sources), or say which notes are unseen; never fill the gap with textbook notation or method.

## Files affected

- `skills/econ-learn/tasks/solve.md`: the sentence above.
- `link/` pages: regenerated.
- `CHANGELOG.md`: entry.

## Behavior and compatibility

A homework solve that reads notes with missing equations now stops to recover them first instead of proceeding in textbook notation. No interface, script or installation change.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Diff reviewed; link resolves in the regenerated `link/route/solve.md` |
| Automated structural validation | Pass | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Not run | The fix was not re-run on the course material |
| GitHub Actions or other CI | Not run | Checked after push, if pushed |

## Known limitations and risks

The agent must still notice that equations are missing; a reader that returns garbled rather than absent math may not be recognized. Whether the agent follows the sentence was not tested.

## Follow-up

Re-run a homework solve on Word notes read through a cloud drive and check the notation.
