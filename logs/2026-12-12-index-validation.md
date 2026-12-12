# 2026-12-12 — General questions and index validation

- **Component** Project index, generator and behavioral evaluations
- **Change type** Routing clarification and regression fixes
- **Status** Local candidate based on c9638df
- **Related commit / PR** See Git history for this change.

## Motivation

A plain question could prompt an unnecessary folder search. The evaluation accepted a source note alone as a definition, malformed math and partial headers. A marked bullet could lose a condition on its next line.

## Changes and files affected

- tools/build_link_editions.py uses already available context when classifying a term and rejects continuations after a marked rule. Rebuilt link/ pages carry new edition codes.
- README.md and DESIGN_V2.md explain source selection. The URL and both pasted prompts stay unchanged.
- tests/behavioral_evals.py screens for a moral hazard mechanism and a delimited elasticity expression. Each current automated case expects one page from its allowed alternatives. Multi-task replies still combine pages in order.
- tests/test_behavioral_evals.py and tests/test_link_editions.py cover failures and valid alternatives. tests/link-route-evaluation.md adds case 20 for general and course-specific requests in the same Project.

## Verification and evidence

- Pass. 143 local unit tests. Baseline probes accepted the attribution alone, a lone dollar sign and mixed or malformed single-task headers. Each was flagged on the candidate. A display equation with bracket delimiters rejected by the baseline passed on the candidate.
- Pass. Local instruction walkthrough for a general moral hazard question and a follow-up naming a missing lecture. The first uses the index without a folder search. The second uses explain and requires the named source or disclosure of the gap. This was a walkthrough with no live drive.
- Not run. Live Project, cloud access, GitHub Actions and three-way real-task quality comparison. No general quality or latency claim is made.

## Limitations and follow-up

The text checks flag replies for inspection. They cannot establish economic accuracy or correct algebra. Run case 20 in a connected Project after publication, inspecting actual retrieval traces. Review valid alternative wording and notation flagged by the checks.
