# 2026-11-29 — Own-Research Pilot: Proof Review and Simulation Reproduction

- **Date:** 2026-11-29
- **Component:** own-research pilot (`tests/own-research-pilot.md`), toward a proposed `econ-analysis` skill
- **Change type:** Testing
- **Status:** Implemented (pilot runs recorded)
- **Related commit / PR:** See Git history for this change

## Motivation

The user agreed to a fifth skill, `econ-analysis`, provided the pilot first passes a proof review and the reproduction of an estimate or simulation. The user offered one of their own unpublished proposals as material.

## Changes made

- Recorded both runs in `tests/own-research-pilot.md`, describing the material only by type. No proposal text, title, parameter or result enters the repository.

## What was run

- **Proof review:** three appendix proofs rederived by hand; closed-form numbers in the text recomputed; statements checked against proofs and against the main-text remarks.
- **Reproduction:** the simulation script was copied to a scratch folder and rerun; its output and figure data were compared byte for byte with the saved files; draft numbers were traced to output lines; three numbers the script does not print were computed directly; the main result was rerun at three time steps.

## Outcome

- Proof review: all algebra held. Five problems found, none breaking a result: an appendix sketch overclaiming relative to its remark, an unproved sentence inside a proposition, two conditions stated only in proofs, and an appendix numerical check without a script.
- Reproduction: byte-identical output; all printed numbers in the draft match; one unprinted number off in the second decimal; time-step convergence holds.

## Behavior and compatibility

No skill changed.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| Proof review on real material | Pass | Findings reported to the user in chat with file locations |
| Simulation reproduction | Pass | `diff` of rerun output and figure data against saved files: identical |
| Handoff to `econ-write` | Not run | Not part of this session |
| Public CRRA and NSW reproduction cases | Not run | Superseded for now by the runs on real material |
| Automated structural validation | Pass | `python3 tools/check_all.py`: all four steps PASS |

## Known limitations and risks

One proposal, run by the maintainer agent without an installed skill, so this shows what the procedure catches, not that a skill makes an agent do it. The proposal is quantitative theory; an applied regression on microdata has not been tested.

## Follow-up

Build `econ-analysis` with the changes agreed in chat (number provenance, no benchmark from memory, core rules in `SKILL.md`, a boundary with `econ-learn`), with consistency checks (statement against proof, text against output) in its task pages. Then run it on new material against no skill.
