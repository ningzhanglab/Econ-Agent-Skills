# 2026-12-02 — Homework Route Links the Field Guides Instead of Bundling Them

- **Date:** 2026-12-02
- **Component:** link editions (`tools/build_link_editions.py`, `link/route/homework.md`)
- **Change type:** Changed (routing)
- **Status:** Implemented; not yet run in a web chat
- **Related commit / PR:** See Git history for this change

## Motivation

`link/route/homework.md` bundled all four `econ-learn` field guides (macroeconomics, microeconomics, econometrics, time series), which made it 47.5 KB against a 50 KB budget. A homework problem needs one of them, so about three quarters of that text was read for nothing. Time Series sat last on the page, so a web reader that truncates long pages would drop exactly that guide without saying so; the [link-first-routes log](2026-11-20-link-first-routes.md) recorded that truncation had not been measured in the user's client.

The [2026-11-29 log](2026-11-29-behavioral-evals-and-pilot-cases.md) examined this and kept the bundle to save a fetch. The user has now asked for the change.

## Changes made

- `tools/build_link_editions.py`: the homework route holds `SKILL.md`, `tasks/homework-exam.md` and `tasks/deliver-file.md`. A new `LINKED_ONLY` lists the four field guides as served only by their own link pages (`link/econ-learn/guides/*.md`), with the reason.
- `tests/test_link_editions.py`: a task page or guide must be on a route or in `LINKED_ONLY`, never both, and a linked-only file must have its link page. The homework route must link each field guide by full address and include none.
- Regenerated `link/`.

No skill text changed. `econ-learn/SKILL.md` already says a homework solution always opens its field's guide, and `tasks/homework-exam.md` step 4 says to open it and check the answer against its traps; on the route page those links are now full addresses instead of anchors.

## Behavior and compatibility

- `route/homework.md`: 47,544 → 27,364 bytes.
- A homework request in a web chat now needs a second fetch, for its field's guide. A host that cannot fetch it follows the route note: name the page and pause the part that depends on it.
- The new links resolve only after this commit reaches `main` on GitHub. The guide pages themselves already exist there.
- Installed skills and other routes are unchanged; `route/explain.md` and `route/lecture.md` already linked the field guides this way.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Diff reviewed; the page links each of the four guide URLs |
| Automated structural validation | Pass | `python3 tools/check_all.py`: build, structural validation, unit tests (one new) and whitespace PASS |
| Web chat run of a homework request | Not run | The links are live only after push; the local model CLI used for the red-line checks has no fetch tool |
| GitHub Actions or other CI | Not run | Not pushed |

## Known limitations and risks

The model may answer without opening the field guide. The rule is stated twice on the page, but a skipped fetch is not detected by any check here. The old risk (truncation of a large page) is traded for this one (a skipped fetch), which at least shows in the reply if it cites no guide.

## Follow-up

After pushing, ask a time-series homework question in the user's chat and check that the reply used the time-series guide.
