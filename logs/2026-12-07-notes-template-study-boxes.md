# 2026-12-07 — Notes Templates: Derivation, Aside and Notes Check Boxes

- **Date:** 2026-12-07
- **Component:** `econ-learn` templates, `tools/sync_shared.py`, tests
- **Change type:** Added
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The study page labels sources by layout (a derivation box, an Aside box, a footnote mark and a chapter-end Notes check), but neither notes template defined these. The v7 and v8 guides each built their own boxes, so the look could change from file to file. The user approved adding them to the templates.

## Changes made

- `templates/simple-notes.tex` (English) and `templates/simple-notes-cn.tex` (Chinese) define `derivation[title]` (framed box), `aside[title]` (shaded box), `\notesmark{n}` (superscript mark) and `notescheck` (a small description list), with a comment saying what each means and how to use it. The Chinese labels are 推导, 补充 and 讲义核对. Packages: `framed` (and `xcolor`, `enumitem` in the Chinese template), all in a standard TeX distribution; `tcolorbox` was avoided because it is not in every minimal installation.
- The English notes template is no longer a copy of `shared/templates/simple-handout.tex`: `econ-learn` gets its own, while `econ-present`'s handout and `econ-write`'s report templates stay shared and unchanged.
- `study.md` names the four commands in its labels rule.
- New test `test_study_boxes_in_english_template_compile` compiles the English template with all four in use.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| Compile English template with the boxes | Pass | `latexmk -pdf`, no warnings; rendered page inspected |
| Compile Chinese template with the boxes | Pass | `latexmk -xelatex`, no warnings; rendered page inspected |
| Automated structural validation | Pass | `python3 tools/check_all.py` |
| GitHub Actions or other CI | See commit | |

## Known limitations

- The Chinese template has no compile test (XeLaTeX with CJK fonts is not assumed in CI); it was compiled by hand here.
- A very long derivation breaks across pages inside `framed`, which is intended, but was not tested.
