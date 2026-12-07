# 2026-12-07 — econ-learn: the Five explain Pages Become One

- **Date:** 2026-12-07
- **Component:** `econ-learn`
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change (branch `econ-learn-explain-one-page`)

## Motivation

The [modes change](2026-12-07-econ-learn-modes.md) kept five pages under `explain` (term or screenshot, why, derive, paper, connect) and left merging them to a second comparison run. The [first run](2026-12-07-econ-learn-modes-evaluation.md) found no advantage for `explain` over no skill (23 to 23). The user decided to merge them now, without waiting for that run.

## Changes made

- `tasks/explain.md` replaces `explain-term.md`, `explain-why.md`, `explain-derive.md`, `explain-paper.md` and `explain-connect.md`. Sections: Defaults, Find the bottleneck, A term/screenshot/small step, Why it holds and why the model is built this way, Derivations and proofs, Check the intuition, Common traps, A research paper, A connection across lectures. The agent opens only the section the question needs.
- The five Defaults sections become one. Restatements dropped: the label variants for screenshots and papers (in `SKILL.md`), "Start from the source" (step 1 of the derivation), the second trap-list pointer, and the duplicate pointers between Why and Derive. No rule was removed otherwise; the rest is moved text.
- `SKILL.md`: the `explain` row opens `explain.md`; How to teach items 1 and 4 point to its bottleneck and intuition sections.
- Links in `solve.md`, `check.md`, `study.md`, `course.md`, the six field guides, `DESIGN_V1.md` and the README point to the new anchors. The `explain` link route bundles one page (33.1 KB, from 34.8 KB).
- DESIGN_V2: the amendment names `explain.md` and records the merge.

## Files affected

- `skills/econ-learn/tasks/explain.md` (new), the five old pages (removed)
- `skills/econ-learn/SKILL.md`, `tasks/solve.md`, `tasks/check.md`, `tasks/study.md`, `tasks/course.md`, `guides/*.md` (links)
- `tools/build_link_editions.py` (route files) and the generated `link/`
- `tests/test_professor_contracts.py` (path of the "purposeful diagram" pin)
- `README.md`, `DESIGN_V1.md`, `DESIGN_V2.md`, `CHANGELOG.md`

## Behavior and compatibility

What an `explain` answer must do is unchanged. A local agent now opens one page of about 2,700 words instead of one of five pages of 290–950 words, then reads only the relevant section; a web chat on the `explain` route already fetched all five bundled together, so it sees the same text, slightly shorter. Old links to `explain-*.md` inside the repository break; the route address `link/route/explain.md` is unchanged.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | New page compared with the five old pages section by section |
| Automated structural validation | See commit | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Not run | Merge decided by the user before the planned second run |
| GitHub Actions or other CI | See PR | |

## Known limitations and risks

- A local agent loads a longer page for a one-line term question; the page says to open only the needed section, which depends on the agent following it.
- Not yet compared on real material against the five-page version.

## Follow-up

- In the next comparison run, include an `explain` request from a theory course and compare this page with the five-page version (`df4b142`).
