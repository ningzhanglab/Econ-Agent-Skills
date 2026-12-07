# 2026-12-07 — econ-learn: Agent Card, Numerical Detail, Statistical Meaning, Link Labels

- **Date:** 2026-12-07
- **Component:** `econ-learn`
- **Change type:** Fixed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

After the study rules settled, the user asked for another review of the whole skill. Four problems were found and the user asked to fix them.

## Changes made

1. **`agents/openai.yaml`.** The short description named only explaining, and the default prompt was the explain procedure ("answer my question first, then identify the likely missing conceptual bridge ... economic meaning"). In Codex every request was framed as an explanation, against the study opening (the question first) and the check default (errors, not corrections). The card now names the modes and asks the agent to pick the one the request needs.
2. **Numerical-methods detail** (a solver row in the bottleneck table, Bellman residuals in the derivation checklist, a grid/spline/neural-approximation analogy, convergence-bound wording) sat on the general Explain page, read for every explanation; it reflects one kind of course. The general page keeps one line each ("a numerical approximation is a separate level"; "a stopping criterion met is not evidence of accuracy", linking the field guide); the specifics joined the Numerical methods traps in `guides/macroeconomics.md`.
3. **Economic meaning in a statistics course.** `SKILL.md` asked every explanation to close with its economic meaning, while the Time Series guide says not to force an economic reading onto a statistical result. It now says: in a statistics or econometrics course, give the statistical meaning when the result has no economic reading.
4. **Link labels** "Derive" (Solve, Check) and "Connect" (Course) named pages merged into Explain; renamed to the section titles.

Not changed: the Explain page's length (about 2,600 words). No failure was observed and the page ranked first in the last blind evaluation; watch for formulaic answers.

## Files affected

`skills/econ-learn/agents/openai.yaml`, `SKILL.md`, `tasks/explain.md`, `tasks/solve.md`, `tasks/check.md`, `tasks/course.md`, `guides/macroeconomics.md`, generated `link/`, `CHANGELOG.md`.

## Behavior and compatibility

Codex users get mode routing instead of explain-only framing. Macro numerical checks are unchanged in substance; they are read with the field guide.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| Automated structural validation | Pass | `python3 tools/check_all.py` |
| Codex run with the new agent card | Not run | No Codex session in this environment |

## Known limitations and next steps

None.
