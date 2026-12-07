# 2026-12-07 — econ-learn: explain.md Sorted by the Question Asked

- **Date:** 2026-12-07
- **Component:** `econ-learn`
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

After the [merge into one page](2026-12-07-econ-learn-explain-one-page.md), `explain.md` still sorted its sections two ways: by source ("A term, a screenshot or a small step", "A research paper") and by question ("Why", "Derivations", "Connection"). `SKILL.md` says the kind of source does not set the mode, only how the source is read. A question such as "why does this paper's result hold?" fitted two sections, and the paper section repeated the bottleneck and "rebuild what the reader lacks" rules. The user asked to reorganize the page by the question.

## Changes made

- New order: Defaults; **Read the source first** (no source, screenshot, paper, typeset equations, links, a paper not supplied); Find the bottleneck; four kinds of question: **What is it?** (a term, concept or symbol; what a paper is about), **Why does it hold?** (mechanism, model design, angles; whether a paper's result holds up), **How is it derived?** (including a single step the student could not follow), **How do these connect?** (two lectures, or a paper and the standard model it builds on); **Checks for every answer** (intuition, traps, illustrations).
- Paper-specific reading rules moved into "Read the source first"; the paper overview moved to "What is it?"; judging a paper moved to "Why does it hold?"; a paper's relation to a standard model moved to "How do these connect?". The paper's "rebuild the assumed method" note joined the bottleneck paragraph.
- No rule removed. Links in `SKILL.md`, `solve.md`, `check.md`, `study.md`, `course.md`, the field guides and `DESIGN_V1.md` point to the new anchors; link text "Why"/"Paper" in those pointers now reads "Explain" where the target section changed.

## Files affected

- `skills/econ-learn/tasks/explain.md` (reorganized)
- `skills/econ-learn/SKILL.md`, `tasks/solve.md`, `tasks/check.md`, `tasks/study.md`, `tasks/course.md`, `guides/*.md`, `DESIGN_V1.md` (anchors)
- generated `link/`; `CHANGELOG.md`

## Behavior and compatibility

What an answer must do is unchanged. A question about a paper is now answered from the section for its kind of question, with the paper's reading rules applied first. The `explain` route address is unchanged.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Old and new page compared rule by rule |
| Automated structural validation | See commit | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Not run | Reorganization only |
| GitHub Actions or other CI | See commit | |

## Known limitations and risks

- Not compared on real material with the previous layout.

## Follow-up

- Include an `explain` question about a paper in the next comparison run.
