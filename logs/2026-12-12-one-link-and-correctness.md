# 2026-12-12 — One-link workflow and correctness review

- **Date:** 2026-12-12
- **Component:** All five skills, Project links, shared delivery and evaluation
- **Change type:** Changed, fixed and tested
- **Status:** Local revision, live evaluation pending
- **Related commit / PR:** See Git history for this change. Comparison baseline `d1f32fc`.

## Motivation

The primary setup is the short README prompt. The index could fail before its recovery instructions loaded, different tasks shared codes, and installation notices conflicted with link access. Separate probes found ambiguous Word exponents and reference checks that accepted missing data or sent invalid fields to a lookup function.

## Changes and files affected

- `tools/build_link_editions.py`, `README.md` and generated `link/` pages now use one ordered header, task-specific codes, scoped section links, explicit fallbacks and a single learning mode per selected route. The full mode table remains in the installed and fallback skills.
- `shared/` and `skills/` clarify file destinations and code execution, reserve learning logs for explicit requests, distinguish learning and talk handouts, and preserve claim strength. Slide titles and outline style live in Defaults.
- The learning guides address rate changes, constrained envelopes and sufficient OLS conditions. The Word reader groups scripted fractions. The research checker screens common DOI forms, warns on missing fields and preserves range boundaries. Unsupported identifiers require manual review.
- `tests/` covers those failures, updates the Euler criterion, expands Project cases and adds an opt-in `--version live` path. `AGENTS.md`, `DESIGN_V2.md` and `STORAGE_POLICY.md` describe the changed sources and defaults.

## Behavior and compatibility

The five skills and nine route URLs stay in place. Replace older pasted text once after publication. A matching edition line alone cannot establish that a page was read. Use a matching checkout for live header comparison.

## Verification and evidence

Three independent reviewers received the same Calvano bibliography check against the existing public metadata fixture. They considered a full record, title alone and malformed contact text. The two skill runs mapped README links to the respective local snapshots and used mocked lookups. The no-skill reviewer received the same metadata directly without a checker.

| Condition | Complete record | Title only | Malformed field |
| --- | --- | --- | --- |
| Local revision | PASS | WARN, missing fields identified | SKIP, zero calls |
| Baseline | PASS | PASS, reviewer separately noted missing evidence | Contact text reached the mock |
| No skill | Manual match | Partial, other fields unverified | Recommended rejection, no execution |

One case with different access to tooling cannot establish general teaching or model quality. The comparison preceded final wording, formatting and test adjustments. A separate local walkthrough switched from explanation to a coursework check and combined writing and research. It withheld the covariance correction as requested.

| Check | Result | Evidence |
| --- | --- | --- |
| Local generation, structure and whitespace | Pass | Generator check, five skills validated and clean diff check |
| Unit tests | Pass | 128 offline tests, including TeX and reference fixtures |
| Real client and CI | Not run | Local changes only |
| Live Crossref, cloud Word recovery and private course comparison | Not run | Used mocks and synthetic Word equations |

## Known limitations and follow-up

DOI syntax alone cannot establish whether an identifier is public. Review uncommon identifiers manually. Automated response checks are approximate. After publication, run the [Project cases](../tests/link-route-evaluation.md), especially cloud Word recovery, blocked pages and mixed tasks, and inspect the retrieval trace.
