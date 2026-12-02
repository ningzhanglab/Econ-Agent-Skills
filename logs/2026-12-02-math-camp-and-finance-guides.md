# 2026-12-02 — Math Camp and Finance Field Guides for econ-learn

- **Date:** 2026-12-02
- **Component:** `econ-learn` guides; link editions
- **Change type:** Added
- **Status:** Implemented; not yet run on course material
- **Related commit / PR:** See Git history for this change

## Motivation

The user asked which PhD courses could be added. Among the candidates, Math Camp and Finance were judged to have the most traps the four existing guides (macroeconomics, microeconomics, econometrics, time series) do not cover. The user asked for both, with real analysis and optimization folded into Math Camp.

## Changes made

- `skills/econ-learn/guides/math-camp.md`: proofs, real analysis, linear algebra, optimization, comparative statics, correspondences and fixed points. Twelve traps, including KKT without a constraint qualification (with the standard counterexample), closed-and-bounded versus compact outside $\mathbb{R}^n$, pointwise versus uniform limits, what the envelope, implicit function and maximum theorems do and do not give, and the hypotheses of the Brouwer, Kakutani and contraction theorems.
- `skills/econ-learn/guides/finance.md`: asset pricing, no arbitrage, risk-neutral pricing, factor models, consumption-based pricing, predictability and corporate finance. Ten traps, including risk-neutral probabilities read as beliefs, priced versus idiosyncratic risk, simple versus log returns, alpha and the joint hypothesis, the equity premium puzzle stated correctly, Modigliani–Miller as a benchmark and overlapping long-horizon regressions.
- `skills/econ-learn/SKILL.md`: the guide row lists both; Math Camp is opened for real analysis, optimization or a proof's mathematics in any field. The description names the two fields.
- `tasks/homework-exam.md`, `tasks/explain.md`, `tasks/derive.md`: the field-guide lists include both.
- `tools/build_link_editions.py`: both are `LINKED_ONLY`, like the other field guides, so `route/homework.md` links them (27.9 KB) instead of growing.
- `README.md`: the guide list.

The guides follow the existing format and state no paper, number or author claim; the named results (Heine–Borel, Kakutani, Modigliani–Miller and so on) are standard theorem names, as in the existing guides.

## Behavior and compatibility

A homework, derivation or explanation in finance or with real-analysis or optimization content now has a field guide to check against. Other requests are unchanged. The `econ-learn` description is 1,016 of the 1,024 characters `validate_skills.py` allows; a further addition must shorten it.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Both guides read in full; the KKT counterexample, the lognormal return identity and the fixed-point hypotheses were checked by hand |
| Automated structural validation | Pass | `python3 tools/check_all.py`: build, structural validation, unit tests and whitespace PASS |
| Run on real course material | Not run | No math-camp or finance material was provided in this session |
| Comparison with no skill | Not run | Same reason |

## Known limitations and risks

The trap lists are general, written without a course in view. A course may use other conventions (for example, a multiplier sign or a return definition); the guides say to follow the lecture's. Corporate finance and continuous-time finance get only the benchmark points.

## Follow-up

Run one real problem set from each course with the guide and with no skill, and keep, cut or add traps by what the run shows.
