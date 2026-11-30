# 2026-11-29 — Add econ-analysis, a Fifth Skill

- **Date:** 2026-11-29
- **Component:** `econ-analysis` (new); `econ-learn`, `econ-research`, `econ-write` pointers; link editions; repository documents
- **Change type:** Added
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The user asked for a fifth skill for their own research objects and supplied a design spec. DESIGN_V2 allows a new skill only for a new contract about what the agent may add. This one adds derivations and results actually run, kept apart from the assumptions they need. The pilot it rests on passed a measurement check, a proof review and a simulation reproduction ([pilot runs](2026-11-29-own-research-pilot-runs.md)).

## Changes made

- `skills/econ-analysis/SKILL.md`: Mission; four skill guarantees (number provenance with no benchmark from memory, mechanics apart from assumptions, the user's object unchanged and run on a copy, data kept where allowed); Defaults; routing; a five-step method (restate, split, smallest breaking check, compare each claim with what produced it, bound the conclusion); Other skills.
- Task pages: `model-and-proofs.md` (statement against proof, proof against the rest of the document, Verified / Needs a condition / Broken), `measurement-and-data.md` (sample waterfall, proxy agreement with denominators, measurement error as a possibility), `estimation-and-simulation.md` (rerun and compare, trace each draft number to output, convergence and nested cases, empirical specification reporting).
- `agents/openai.yaml`.
- Pointers in `econ-learn`, `econ-research` (its scope sentence no longer calls itself v0.1) and `econ-write`.
- `tools/build_link_editions.py`: an `analysis` route. `tests/test_link_editions.py`: router size limit 1,600 → 1,800 bytes for the tenth row.
- `tests/test_analysis_contracts.py`; `tests/link-route-evaluation.md` case 8.
- `README.md`, `AGENTS.md`, `DESIGN_V2.md`, `STORAGE_POLICY.md`, `CHANGELOG.md`, `tests/own-research-pilot.md`.

### Departures from the spec

- The number rule also admits a shown derivation and the user's own named output file; the spec allowed only code executed in the session, which does not fit proofs or a user's saved Stata log.
- Benchmark values must come from the user's material or `econ-research`; the spec's "replicate a published benchmark" had no source rule.
- No `guides/code-grounding.md` or `guides/data-privacy.md`: both are rules for every request, so they are in `SKILL.md` (AGENTS.md: a rule the request always needs is not behind a further link).
- No `[Handoff]` block: shared guarantee 3 already says what a handoff carries; `Other skills` says what goes to `econ-write`.
- "Compare each claim with what produced it" was added as step 4, because the pilot's findings all came from that comparison.

## Behavior and compatibility

Requests about the user's own model, proof, data or code go to `econ-analysis`; material someone else wrote stays with `econ-learn`. Every link page's edition code changes because the generator changed. Users of the longer router block must re-paste it to reach the new page; the one-link setup finds it through the index. A release will publish `econ-analysis.zip`; the workflow builds one zip per skill folder without changes.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | New and touched files reviewed |
| Automated structural validation | Pass | `python3 tools/check_all.py`: build, structural validation, unit tests (111, including the 3 new contract tests) and whitespace PASS |
| Skill against no skill on real material | Not run | The pilot runs predate the skill |
| Route choice in a chat Project | Not run | Case 8 of `tests/link-route-evaluation.md` |
| GitHub Actions | Not run | Not checked |

## Known limitations and risks

- The boundary with `econ-learn` depends on whether a request says the material is the user's own; a pasted derivation without context may go to either.
- The pilot covered quantitative theory and a measurement check, not an applied regression on microdata.
- `tests/behavioral_evals.py` has no case for this skill yet.

## Follow-up

Run the pilot's cases with the skill and without it on new material of the user's; add a red-line case for "no number without a run" to `tests/behavioral_evals.py`; run route case 8.

## Addendum: review after the first commit (same day)

A reread of the installed text found these, fixed in a follow-up commit:

- **Running the user's code had no safety rule.** Guarantee 3 now says to read a script before running it and to ask first if it would write outside the copy, delete files, install software or use the network.
- **The number rule blocked numbers from derivations.** "If nothing could run, give no number" now applies only when a number needs a run; values chosen for a check (a counterexample's parameters) are labeled as chosen.
- **A label was used but not defined.** The proofs page reported claims as "unproved" while defining only three labels; **Unproved** is now a fourth.
- **Rules stated twice:** the working-copy default restated guarantee 3 (now it says only where the copy goes); the benchmark and causal-language lines in the estimation page restated guarantees 1 and 2 (now a pointer and the identifying assumption only); the "raw data untouched" default restated guarantee 3 and the shared file default (removed); the weak-points sentence in step 4 repeated the estimation page (removed).
- **Seeds:** the user's own seed is kept when their code sets one.

`python3 tools/check_all.py` passed after the fixes; the contract test now also pins the script-reading rule.
