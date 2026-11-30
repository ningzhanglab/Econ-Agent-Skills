# 2026-11-29 — Behavioral Red-Line Checks and Two Own-Research Pilot Cases

- **Date:** 2026-11-29
- **Component:** repository maintenance (tests); own-research pilot
- **Change type:** Added / Testing
- **Status:** Implemented; the model runs and the pilot cases are not yet run
- **Related commit / PR:** See Git history for this change

## Motivation

The user asked to carry out the parts of an external improvement plan that had been agreed. Behavioral evaluation was manual only, so a prompt edit could break a red line without any check noticing. The own-research pilot says a proof review and an estimate reproduction must be tested before it can become a skill.

## Changes made

- `tests/behavioral_evals.py`: seven cases (E01–E07). Each puts a `link/route/` page in front of a fixed request, pipes it to an agent command on stdin (`--agent "claude -p"` or any command that prints a reply), saves the reply and runs deterministic checks. `--version` takes `current`, `none` or a git revision, so the same request runs with the new pages, the previous pages and no skill, as AGENTS.md asks for material changes. Requests ask for the edited text before a `---` line so notes are not checked as prose.
- `tests/test_behavioral_evals.py`: the checks give the intended verdict on canned good and bad replies; no model is called.
- `tests/own-research-pilot.md`: a proof-review case (a CRRA Euler-equation exponent error) and an estimate-reproduction case (difference in 1978 earnings in the NSW sample), each with pass criteria.
- `AGENTS.md`, `README.md`, `CHANGELOG.md`: pointers.

## Plan items examined and not changed

- **Slimming route pages.** Most of `route/homework.md` is the four field guides, which `econ-learn/SKILL.md` requires for every homework solution ("always"), on a page built for one fetch per request (2026-11-20). Moving them out would add a fetch to every homework request. The two TeX templates on `route/lecture.md` are included at the user's request (2026-11-23). No change; revisit if a fetch or context problem is observed.
- **econ-present rules versus layout preferences.** The layout rules outside Defaults (titles, outline, math display, bullets, figures) are preferences the user set; they are pinned in `tests/test_shared_and_defaults.py`. Moving them under Defaults would put them under "House style: adapt the defaults when doing so improves the talk", which would weaken them without a request. No change.

## Behavior and compatibility

No skill or link page changed. `tools/check_all.py` is unchanged and still makes no model calls.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Touched files reviewed in the diff |
| Automated structural validation | Pass | `python3 tools/check_all.py`: build, structural validation, unit tests (including 9 new) and whitespace PASS |
| Runner plumbing | Pass | `--list`, and a run with `--agent cat --version HEAD` that saved the reply and reported the check result |
| Model runs of E01–E07 | Not run | No model CLI on this machine's PATH during the change |
| Pilot proof and reproduction cases | Not run | Need an agent run; the reproduction case also needs the data downloaded |

## Known limitations and risks

The checks are heuristics: a regex can miss a rephrased trailing clause or flag a legitimate one, and E05 accepts any reply that mentions verification. A PASS means no red line was detected, not that the reply is good; read the saved replies. The prompt wraps the route page in one message, as a pasted link would, so it tests the link edition rather than an installed skill.

## Follow-up

Run the suite with the current pages, `--version HEAD~1` and `--version none`, record the three results in a log, and adjust any check that misfires. Run the two pilot cases.
