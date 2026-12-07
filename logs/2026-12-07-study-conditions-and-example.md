# 2026-12-07 — econ-learn study: Conditions Kept, the Course's Own Application, a Gist-First Example

- **Date:** 2026-12-07
- **Component:** `econ-learn` (`tasks/study.md`, `examples/`)
- **Change type:** Fixed / Added
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The user generated a handout for a time-series course with the big-idea-first rules and compared it with the earlier handout they preferred. Three problems, observed in the generated document (no course material is stored here):

1. A representation theorem lost a condition the result needs ("purely nondeterministic"). Earlier detailed handouts kept it. The cause was this repository: the whole-skill review trimmed "keep ... the conditions the result needs" from the step rule.
2. The handout switched to a constructed example for interventions although the course applies its own main dataset to an intervention. The rule said "prefer a course example" but not "check whether the main example already covers the topic in the course".
3. The style stayed formula-dense, with few pictures of the idea and no tiny hand examples, though the Defaults asked for the opposite. More abstract rules were unlikely to help; a concrete calibration example was proposed instead.

The user asked to apply all three fixes.

## Changes made

1. `study.md` Depth Default: "Simplify the wording, never the result: every condition the result needs stays (for example, \"purely nondeterministic\" in a representation theorem)."
2. `study.md` Plan step 4: "Before switching, check whether the course itself applies the main example to the chapter's topic; if it does, use that."
3. New `examples/study-step-example.md`: one hypothetical gist-first step (Solow convergence with invented numbers: question, idea, hand table, picture, formula last, conditions kept, one check-yourself variant), plus a short note on the formula-first version. Linked from the Depth Default.
4. Both phrases pinned in `tests/test_shared_and_defaults.py`.

## Files affected

`skills/econ-learn/tasks/study.md`, `skills/econ-learn/examples/study-step-example.md` (new), `tests/test_shared_and_defaults.py`, generated `link/`, `CHANGELOG.md`.

## Behavior and compatibility

Restores a rule lost in a trim; adds one check before switching examples. The example is linked, not bundled into the study route, so a web-chat model reads it only when it follows the link. No preference changed.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Touched sections reread; example numbers recomputed in Python |
| Automated structural validation | Pass | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Not run | A new handout has not been generated with these rules |
| GitHub Actions or other CI | See commit | |

## Known limitations and next steps

- Whether the example shifts the style toward the preferred handout is untested; the next handout should be compared with it.
