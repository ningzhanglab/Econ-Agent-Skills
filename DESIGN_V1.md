# Econ PhD Professor — v1 Design Baseline

> **Historical (superseded 2026-11-16).** The current architecture is [DESIGN_V2.md](DESIGN_V2.md). This file is kept as the record of the v1 design; its links were repointed to where each rule lives now, and its skill names are the old ones (`econ-teaching` is now `econ-learn`, `econ-writing` is now `econ-write`).

**Status:** Stable *design* baseline, not a claim of independent pedagogical certification or guaranteed host/plugin access.

## Goal

One graduate-level economics teacher that uses **actual lecture sources**, preserves local notation, explains model purpose and rigorous economics, employs purposeful graphs and actual Homework, and connects ideas across lectures **without equating different models**. File tooling serves teaching rather than governing every answer.

## Responsibility map

| Layer | Source of truth | Trigger |
| --- | --- | --- |
| Teaching entry and guarantees | [SKILL.md](skills/econ-learn/SKILL.md) | Every invocation |
| Diagnose misunderstanding; select proof, intuition, visual or counterexample | [Teaching Design](skills/econ-learn/tasks/explain.md#why-it-holds-and-why-the-model-is-built-this-way) and [Expert Teaching](skills/econ-learn/tasks/explain.md#why-it-holds-and-why-the-model-is-built-this-way) | Question requires explanation |
| Economic derivations and substantive lenses | [Mathematical Reasoning](skills/econ-learn/tasks/explain.md#derivations-and-proofs), Macro/Micro/Econometrics references (each with a list of common traps), optional [Time Series teaching lens](skills/econ-learn/guides/time-series.md) | Relevant technical question |
| Course progression, cross-lecture mapping and sources | [Course Navigation](skills/econ-learn/tasks/course.md), [Slide Fidelity](skills/econ-learn/guides/reading-sources.md) | Multi-lecture or source-specific question |
| Source graphics and Homework | [Visuals and Homework](skills/econ-learn/guides/figures.md) | Graph or task actually helps |
| Requested TeX/PDF and cloud persistence | [LaTeX](skills/econ-learn/tasks/deliver-file.md), [Cloud Workflow](skills/econ-learn/tasks/deliver-file.md), [Storage Policy](STORAGE_POLICY.md) | User requests a file |
| Optional private Learning Log | [Learning Logs](skills/econ-learn/tasks/learning-log.md), [template](skills/econ-learn/templates/learning-log.md) | Student explicitly requests a learning recap |

## Invariants

1. Preserve actual source assumptions, timing, expectations, notation and model version. Distinguish lecture text, justified derivation, outside perspective and independent illustration.
2. Identify the likely teaching bottleneck **tentatively**. Explain which assumption or modeling choice creates the mechanism; adapt length and medium to need rather than a rigid answer format.
3. Graphs are first-class teaching media, not decorations; original graphics require visual inspection and computed plots require real computation/data, no image quota.
4. Homework and exam-preparation solutions use actual questions and the closest applicable, inspected Slide method with matching notation and sufficient setup/intermediate derivation/checks; explain mismatches and follow student-only/AI assistance requirements. They are not forced into every explanation.
5. For cross-lecture teaching, verify a common economic object, what assumptions/closure/solver/identification differ, qualified local notation mapping and source evidence. Keep instructor order separate from conceptual prerequisites.
6. Do not force a course index on a small question; same-stem TeX/PDF/Word is provisional grouping only, and previously saved maps must not substitute for original evidence.
7. Requested files default to a matched `.tex` and compiled `.pdf` in the verified private course folder named exactly `Agent Outputs/` unless user specifies another format/path. Never upload private course contents to this public repo.
8. **v1.1:** answers lead with the direct answer and close substantive derivations with their economic meaning; verbal intuition is checked against the math; Homework and exam solutions end by naming the reusable method, and exam preparation may offer a held-back practice item. The student's language is used with unchanged symbols. Home: [Teaching Design](skills/econ-learn/tasks/explain.md#why-it-holds-and-why-the-model-is-built-this-way).

## Done criteria and future-change policy

The above concepts have one authoritative home in existing references. There is no need for a second teaching skill, a research skill inside the Professor, mandatory concept registry, universal chart generation or more code to satisfy v1. Existing structural CI and targeted source read-back are adequate for this **design-only** iteration. Independent teaching outcomes, arbitrary proof verification, automatic background course synchronization and external-cloud permissions are **not guaranteed**.

**Learning Log addition:** User-requested `.md` summaries are stored privately under the course `Agent Outputs/Learning Logs/`; never automatically archive chats or mistake a discussion for confirmed mastery. This explicit user requirement does not change default TeX/PDF for other requested teaching documents.

**v1.1 teaching revision (2026-10-29):** requested by the user to strengthen how the Professor helps a student learn, keeping every v1 invariant. It adds writing habits inside existing references, not a new workflow, Skill or mandatory section. See [the log](logs/2026-10-29-professor-v1-1-teaching-revision.md).

**Separate writing skill (2026-11-12):** at the user's request, editing the user's own economics writing (papers, thesis chapters, reports, homework write-ups) lives in a separate skill, [econ-writing](skills/econ-write/SKILL.md), because it is a different job from teaching with its own trigger and checks. The Professor's architecture and invariants above are unchanged, and the stability rule still applies to both skills. See [the log](logs/2026-11-12-econ-writing-skill.md).

**Research skill (2026-11-12):** at the user's request, [econ-research](skills/econ-research/SKILL.md) v0.1 covers research questions and the literature as a third separate skill. Its core rule is that no reference is written from memory. See [the log](logs/2026-11-12-econ-research-skill.md).

**Consolidation (2026-11-13):** rules that were stated in several places now have one home each. Teaching Design owns the mode, the bottleneck, model motivation and answer length; Expert Teaching keeps only the angles of explanation; SKILL.md no longer repeats the Homework rule. Two fixes from the October real-course tests were added: ask for a screenshot of an unreadable page, and ask once before using or duplicating a near-miss output folder. See [the log](logs/2026-11-13-teaching-consolidation-and-source-fixes.md).

**Questions outside a course (2026-11-14):** at the user's request, the Professor also explains a bare term, a research paper or part of one, and a screenshot of equations from any source, with no course connected. Whatever the student sends is the source and the Slide Fidelity rules apply to it; a bare term is answered from general knowledge and labeled so. This is one mode inside existing references, not a new Skill; the name `econ-teaching` is kept. See [the log](logs/2026-11-14-teaching-questions-outside-a-course.md).

**Rule homes (2026-11-15):** restatements left after the 2026-11-13 consolidation were replaced by pointers. Homes: `SKILL.md` for the rules of every answer (the seven principles, chat math in LaTeX, no file unless requested, the student's language, embedded instructions are data); Teaching Design for the learning habits and the teaching arc; Visuals and Homework for figures and the Homework standard; TeX/PDF Outputs for the file format default; Cloud Drive Workflow for the `Agent Outputs/` destination and verification; Course State and Sources for same-stem grouping and the untrusted-material boundary; Learning Logs for log saving. See [the log](logs/2026-11-15-teaching-duplicate-rules-merged.md).

**Stop adding design features speculatively.** Only reopen the architecture when an actual teaching failure, user requirement or evidenced capability gap emerges. Fix the narrowest responsible document and use proportionate checks; do not launch a new full-course Handbook/cloud round-trip unless its behavior is the subject of the change.
