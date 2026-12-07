# 2026-12-07 — Handouts Follow the Preferred Guide: One Connected Story

- **Date:** 2026-12-07
- **Component:** `econ-learn`
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

After the handout rules of [Teach, not summarize](2026-12-07-handouts-teach-not-summarize.md) were merged, two versions of a multi-lecture study guide were compared by the user. The user preferred the earlier version (v3) to the one made under the merged rules (v4) and asked that the skill follow v3.

What v3 did: one continuous story driven by a single forecasting question across all lectures; each chapter went from the problem it could not yet solve, to the idea, a small worked example by hand, a picture, and the formula last with its symbols explained in words; each chapter ended with a key idea, check-yourself questions with answers and a bridge to the next; figures sat right after their text.

What made v4 worse, traced to the merged rules: the Default "usually a few pages per lecture" cut the hand-worked examples; the whole-course mode split the guide into separate per-lecture handouts; and a roadmap box and recap on every note read as repetitive boilerplate. (The study guides themselves are private course material and are not in this repository.)

## Changes made

- `skills/econ-learn/tasks/whole-lecture.md`:
  - **Length** Default: "as short as understanding allows", a soft limit that never costs a worked example, the picture of a mechanism or a bridge between chapters. Replaces "usually a few pages per lecture".
  - New **Several lectures** Default: one connected guide, one chapter per lecture, one question and one running example; separate handouts only on request. "Self-checks" left the Included Default because chapter endings now cover them.
  - Each step is now "problem, idea, worked example, picture, formula", replacing "question, concrete case, formal statement, meaning". The formula comes last, with each symbol explained in words.
  - One roadmap at the start and one recap at the end of the document, explicitly not repeated per chapter. Each chapter of a multi-chapter guide ends with its key idea, two or three check-yourself questions with answers, and a bridge to the next.
  - The whole-course mode is one guide built around the one question the course answers; the opening roadmap is the course map. The detailed mode no longer adds practice questions, since every multi-chapter guide has them.
  - Kept from v4 at the user's request: its first page, a one-page visual map of the course. The roadmap of a multi-lecture guide is now a one-page visual map or table of each lecture, its question and how it leads to the next, and a new step rule uses a table or diagram where a comparison of models, methods or cases is the point.
  - A trial guide (v3.1) opened twice: v3's modeling-loop diagram and v4's course map on top of it. The rule now says the one-page map is the only opening, and an overview diagram is combined with the chapter table on that page, never added as a second opening figure.
- `skills/econ-learn/SKILL.md`: the practice-questions Default says a guide's check-yourself questions, with answers, are part of the guide, so it does not conflict with "answer held back".
- `tests/test_shared_and_defaults.py`: pinned phrases updated.

## Behavior and compatibility

A request for a study guide across several lectures gives one document, not one per lecture. Handouts may be longer than under the merged rules when worked examples need the room, while "understanding, not a book" stays the governing principle. No routing, file or interface change.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Re-read the changed page and its links |
| Automated structural validation | Pass | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Partial | The model is the user's own comparison of v3 and v4; no guide has been generated with these exact pages yet |
| GitHub Actions or other CI | See PR | Runs on the pull request |

## Known limitations and risks

Without a length cap, a guide for a long course can grow; the soft limit relies on the agent cutting repetition and off-storyline material.

## Follow-up

Generate the next study guide with these pages and compare it with v3.
