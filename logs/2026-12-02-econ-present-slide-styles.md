# 2026-12-02 — Two optional slide styles for econ-present

- **Date:** 2026-12-02
- **Component:** `econ-present`
- **Change type:** Added
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change.

## Motivation

The user supplied two Beamer templates and asked to add both to the template library as further slide styles. Each was first reworked with the user to carry the visual style only: no rule on what a slide contains, how long it is or how the talk is built, no identification method, and neutral placeholders.

## Changes made

- `templates/navy-slides.tex`: serif (Latin Modern), one navy accent, bold titles with a thin accent rule and an optional grey subtitle, left-aligned title page, three named text sizes, flat "Details →" / "← Back" links. Example frames show the style on common layouts (text, paragraphs, columns, timeline, equation, descriptive and regression tables, figures, references, appendix).
- `templates/classic-slides.tex`: beamer default theme, medium-blue titles, brick-red bold `\alert`, unboxed blocks, enumitem lists, "Backup n" appendix footer, Stata and Python listings, siunitx tables, an overlay example.
- Both: content rules and method-specific placeholders removed from comments and frames; header comments describe the design and list technical pitfalls only.
- Figure helpers that wrapped `\includegraphics` (`\fig`, `\safegraphics`) were removed: the TeX bundle checker cannot trace a path inside a macro and failed both templates. Frames now show a placeholder box and a comment with the `\includegraphics` line to use.
- Classic list bullets use `$\bullet$`: under `ctex` with XeLaTeX, `\textbullet` rendered as a square.
- `SKILL.md` Defaults name the two styles as available on request; the simple template stays the default, and the skill's content and structure rules still apply.

## Files affected

- `skills/econ-present/templates/navy-slides.tex`, `classic-slides.tex`: new.
- `skills/econ-present/SKILL.md`: one Defaults line.
- `tests/test_shared_and_defaults.py`: pins the two template links as a requested preference.
- `tests/test_professor_contracts.py`: the slide-template compile test covers all three slide templates.
- `README.md`: one sentence for students and the maintainer resource table.
- `link/`: regenerated; the new links point to raw GitHub URLs, and the templates are not inlined in `route/slides.md` (about 25 KB together would pass the 50 KB route budget).

## Behavior and compatibility

The default deck look is unchanged. A user who asks for the navy or classic look gets that template as the starting file. Link-edition users reach the templates through raw GitHub URLs, which resolve once the change is on `main`.

## Verification and evidence

| Check | Result | Evidence or reason |
| --- | --- | --- |
| PDFLaTeX compile and rendered pages | Pass | Both templates compiled with latexmk; every page rendered and inspected; no errors, overfull boxes or undefined references. |
| XeLaTeX with Chinese text | Pass | Navy with `ctexbeamer`, classic with `ctex` uncommented; Chinese text, bold and accent rendered; classic bullets fixed after this check. |
| TeX bundle checker | Pass | `check_tex_bundle.py --build-pdf` on all three slide templates after removing the figure macros (it failed both before). |
| Repository checks | Pass | `python3 tools/check_all.py`: build, structural validation, unit tests (including the extended compile test) and whitespace passed. |
| Real-paper deck comparison | Not run | The change adds style templates; the deck content rules are unchanged. |
| GitHub Actions | Not run | Verified in the local checkout. |

## Known limitations and risks

- Some example frames (the overlay frame, "Bullet Slide" titles) differ from the skill's defaults; the Defaults line says the skill's rules still apply, but an agent could copy an example frame too literally.
- The raw GitHub links in the link editions do not resolve until the change is pushed.

## Follow-up

Build one real deck in each style through the skill and check that the content rules are kept.

## Same-day addition: navy becomes the default

Before the change was committed, the user asked to make the navy template the default and to have the handover mention the other styles once, rather than asking before each deck.

- `SKILL.md`: the Slide layout default names the navy template; the simple and classic templates are on request, and the handover may mention them in one line under the existing at-most-once rule. A separate line states that templates set the look only. Appendix links and "Template and delivery" point to the navy template (`\backup` / `\goback`).
- `tools/build_link_editions.py`: the slides route inlines `navy-slides.tex` instead of `simple-slides.tex` (route page 39.7 KB, within the 50 KB budget); the simple template is reached by its raw GitHub link.
- Tests: the requested-look test and the deck-contract test check the navy template; the preference pins cover the new Defaults wording.
- `README.md`: says the default look is navy and how to ask for the others.

| Check | Result | Evidence or reason |
| --- | --- | --- |
| Repository checks | Pass | `python3 tools/check_all.py` after the change: build, structural validation, unit tests and whitespace passed. |
| Real-paper deck in the navy default | Not run | No deck was built through the skill with the new default. |

The known limitation above now applies to the default: the navy example frames (titles such as "Text Slide") are layout demonstrations, and the skill's title rule ("Topic: point") still governs real decks.
