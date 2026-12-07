# 2026-12-07 — econ-learn study: Back to the Short Rules, Figures Bundled Again

- **Date:** 2026-12-07
- **Component:** `econ-learn` (`tasks/study.md`, `tools/build_link_editions.py`)
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The user felt the handout rules had become too restrictive and that the first generated handout they liked (made from commit `3ca298a`) was still the best. Handouts generated after the later changes were more formula-dense, had fewer figures (from about 26 to 14, then 9 in a 16-page handout) and few tiny hand examples. The newest one also dropped a theorem's condition and missed the course's own example for a chapter.

What the model read was compared commit by commit:

- **Volume is not the difference.** The route page the model read was about 5,960 words for the preferred handout and about 5,600 for the newest.
- **The Figures guide left the bundle.** When the preferred handout was made, the route bundled `guides/figures.md` ("consider a figure proactively", reuse every helpful source figure with no count limit) and `guides/reading-sources.md`. Commit `59027d0` made them links only; every later handout had fewer figures.
- **The newcomer check pulled derivations back.** "Solve one check-yourself variant using only the text; if a step is missing, add it" works against "derivations short or left out".
- **The study page doubled** (983 to 2,012 words), the added half mostly checkable formatting (labels, error marks, example-switching sub-rules, roadmap form). The newest handout satisfied those and still read like the dense version.

One handout per version, possibly with different prompts or models: these are likely causes, not proven ones.

## Changes made

1. The `study` route bundles `guides/figures.md` and `guides/reading-sources.md` again; they leave `LINKED_ONLY`.
2. `tasks/study.md` rewritten on the `3ca298a` skeleton (1,331 words, was 2,012), keeping every preference the user set: big idea first, with a detailed handout on request and for a written exam review; no length target; no chapter opens with a formula; one connected guide; one main example (the course's own, including where the course applies it later; a lecture's own example leads its chapter); labels by layout; a checked lecture error corrected in the text, marked, with a Notes check; check-yourself questions; conditions kept when simplifying.
3. Removed: the newcomer check's "solve a variant and add missing steps"; "illustrative numbers" from the Aside box (they stay in the step, labeled), which also removes a contradiction with the hand-example rule; the main-example sub-rules beyond one sentence each; the separate pictures, opening and "use a table" rules (figures are in the bundled guide); the longer Homework steps (Solve covers them).
4. Pins in `tests/test_shared_and_defaults.py`: the removed check phrase dropped; two phrases updated to the new wording.

## Files affected

`skills/econ-learn/tasks/study.md`, `tools/build_link_editions.py`, `tests/test_shared_and_defaults.py`, generated `link/`, `CHANGELOG.md`.

## Behavior and compatibility

The study route page grows to about 6,390 words (the two guides). No preference the user set was removed; several are stated more briefly.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Rewritten page reread; anchors used by other pages kept |
| Automated structural validation | Pass | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Not run | A handout has not yet been generated with this version |
| GitHub Actions or other CI | See commit | |

## Known limitations and next steps

- Generate the next handout with the same prompt as the preferred one and compare figures, formula density and hand examples.

## Follow-up: habits, not a checklist (same day, at the user's request)

The user asked to loosen further, without another test run: the core is understanding, not verifying formulas, and nothing should be required every time.

- `study.md` says its procedure is a habit, not a checklist. The step order is "usually"; a part that does not fit is skipped (a distinction or an assumption may use a counterexample or a table instead of numbers).
- Main example: two sentences (prefer the course's; switch only for a missing feature, saying why). The rule that a lecture's own example leads its chapter was dropped with the user's approval of the two-sentence form.
- Notes check only in a chapter with a correction; errors are the ones noticed, not searched for.
- Check-yourself questions "where they help"; the multi-lecture roadmap "can be" a map or table; the newcomer read-through is one sentence, with no variant to solve and no claim re-check.
- `guides/reading-sources.md`: the formula-by-formula re-check before delivery no longer applies to a handout or study guide; formulas are quoted as written.
- `SKILL.md` mode table: `study` is done when a newcomer can follow it and retell the main idea (was: a variant of the task can be solved from the text alone).
- Pins updated to the new wording. `python3 tools/check_all.py`: Pass. Real handout: Not run (the user chose not to test further).
