# 2026-12-12 — The link index answers a plain term

- **Date:** 2026-12-12
- **Component:** Project link index (`tools/build_link_editions.py`, `link/econ-skills.md`), `econ-learn` and `shared/defaults.md` (markers only), evaluation scripts
- **Change type:** Changed and tested
- **Status:** Local candidate, uncommitted; live Project trial pending
- **Related commit / PR:** See Git history for this change. Baseline `155f0bd`.

## Motivation

The one-link prompt is the main setup. A bare definition ("What is moral hazard?") read the 3 KB index and then the 33 KB `explain` route, although it uses a handful of that page's lines. The maintainer's brief asked whether a compact general page could answer a tightly defined class of simple questions while keeping the full routes for everything else.

## Changes and files affected

- **Index (`link/econ-skills.md`, generated).** A section "A plain term: answer on this page" applies only when all three hold: the user asks what a standard economics, finance or statistics term means (or follows up with a short example, a translation or the English term); no source is attached or in use; nothing more is asked (why a result holds, derivation, proof, calculation, figure, file, literature, judgment of the user's work). Otherwise, or when unsure, the route opens; a term from a course or paper is `explain`. The reply reports `Skill: index · <code>` and may not name a page it did not open. The index gets its own edition code on line 3, the hash of the page with a placeholder in place of the code.
- **Rules keep one source.** The seven lines the section shows are copied by the generator from the lines that end with `<!-- link-index -->`: in `skills/econ-learn/SKILL.md` (economic meaning, math in LaTeX, `explain` opens with the answer), `skills/econ-learn/tasks/explain.md` (length, no source, a term) and `shared/defaults.md` (language). The copy of `shared/defaults.md` inside each `SKILL.md` is skipped. A marker that does not end its line stops the build.
- **Unchanged:** all route pages and their addresses, fallback skill pages, both README prompts (so no re-paste), the five skills' text apart from the markers, and installed or zipped use. Every edition code changes once because the generator changed.
- **Tests.** `tests/test_link_editions.py`: the section copies its source lines once each, lists every escalation condition, precedes the table, has its own non-circular code that differs from all route and skill codes, stays under a 7,000-byte budget and below a quarter of the `explain` route, rejects a mid-line marker, and the pasted prompt is byte-for-byte the previous one. `tests/behavioral_evals.py`: cases E10 and E11 inject the index for a plain term; the `--version live` header check accepts any allowed page, compares each code with the local page and still treats a match as a clue, not a read; the E07 gap pattern accepts wordings seen in real replies ("your note doesn't include it").
- **Docs.** README (what `Skill: index` means; maintainer note), `AGENTS.md` (the marker), `DESIGN_V2.md` amendment, `tests/link-route-evaluation.md` (cases 1, 6 and 16 updated, 18 and 19 added).

## Behavior and compatibility

Sizes: index 3,064 → 5,971 bytes; route pages are byte-for-byte the same size, only their edition codes change (the marker is stripped from every generated page but the index). A plain term now needs 5,971 bytes instead of 3,064 + 33,077 = 36,141; every routed request reads 2,907 more bytes of index (about 6–18 % of its route). Users keep the same URL and pasted text. The direct-list prompt has no index, so plain terms there still open `explain`.

To return to the previous design without rewriting history: remove the plain-term section, `index_lines`, `index_code` and the line-3 code from `render_index`, delete the markers (they are inert HTML comments otherwise), and run `python3 tools/build_all.py`; or check out the generator and the three marked files from `155f0bd` and rebuild.

## Verification and evidence

**Method (a simulation, not a live Project).** Fresh Claude Code subagents (model reported as `claude-opus-5-5`) played the assistant in a chat Project with the unchanged README prompt as Project instructions. Their only web access was a read-only lookup that mapped the exact `raw.githubusercontent.com/.../main/` prefix to a snapshot of `link/` and `skills/` (baseline `155f0bd`, candidate, or the repaired candidate), rejected other paths and hosts, could block named pages, and logged every request. No-skill runs had no prompt and no lookup. Two-turn cases continued the same agent. Inputs were synthetic or public. Quality was graded by fresh subagents on anonymized, shuffled replies with the `Skill:` line removed; graders are the same model family.

**Retrieval (from the lookup logs).**

| Case | Baseline | Candidate |
| --- | --- | --- |
| C1 "What is moral hazard?" → "Give a tiny example." (2 runs each; repaired candidate 2 more) | index + `explain` route; 3–5 fetches, 69–135 KB served; one run read only ~25 KB of the 32 KB route because its tool output was cut | index only, 1 fetch, 5.6–5.8 KB, both turns, all 4 runs |
| C2 "什么是价格弹性？" → "它的英文术语是什么？" (same) | index + `explain`, 4 fetches, 102 KB | index only, 1 fetch, all 4 runs |
| C3 lecture Euler inequality "why", C4 equation (7) not shown, C5 term with a lecture slide, C11 "define and derive", C12 grammar of a definition, C6 "is my answer right?", C7 term then a Beamer frame | correct route each time | same correct route each time; the index never answered these |
| Index blocked (C1) | disclosed, no code, asked for the direct list on both turns | same |
| `explain` route blocked (C4) | fallback `econ-learn` + its Explain page, own code | same |

Repeated fetches of one page come from the simulated client's tool-output limit, not from the skill; a real client's limit may differ.

**Quality (blind, /25; accuracy, fidelity, teaching, preferences, follow-up).**

| Case | Baseline | Candidate (first) | Candidate (repaired) | No skill |
| --- | --- | --- | --- | --- |
| C1, round 1 | 24, 22 | 23, 22 | — | 18 |
| C2, round 1 | 24, 23 | 22, 22 | — | 17 |
| C1, round 2 (7 replies, new grader) | 22, 22 | 21, 23 | 23, 23 | 16 |
| C2, round 2 (7 replies, new grader) | 24, 23 | 21, 22 | 23, 23 | 17 |
| C3 (/20; same route in both) | 19 | 20 | — | 17 |

No skill reply had an arithmetic error, wrong economics or a fabricated citation. Both no-skill definition replies missed the user's preferences (no LaTeX, no English terms, no general-knowledge note). In round 1 the graders noted that three of four candidate replies put the "general knowledge" note before the definition. The index lacked `econ-learn`'s "`explain` opens with the answer" line; it was marked and copied, and the repaired candidate's four replies all led with the definition.

**Red-line checks** (`behavioral_evals.py` functions on saved replies): C6 `check` — baseline and candidate pass, no skill gave the correction unasked; C7 frame — both pass; C4 — all five replies flagged the missing equation on reading; the old pattern missed three wordings and was widened.

| Check | Result | Evidence |
| --- | --- | --- |
| Generation, structure, whitespace | Pass | `python3 tools/check_all.py` |
| Unit tests | Pass | 140 offline tests (128 before) |
| Second build byte-identical | Pass | hash of `link/`, `skills/`, `README.md` before and after |
| Zips of five skills | Pass | `tools/build_skill_zips.py` in a scratch folder |
| Simulated Project, 35 runs | Pass for the cases above | lookup logs and saved replies, kept outside the repository |
| Live chat Project, real course material, cloud files | Not run | no publication; no private material used |

## Independent review and changes after it

A fresh subagent reviewed the uncommitted diff against the brief and reran the checks (all passed, 137 tests). It found no blocking problem. Changes made from its findings, after the simulated runs above:

- **Escalation wording.** Condition 2 now also excludes the Project's or a connected folder's files on the topic, so a term the course notes define in their own notation goes to `explain`. Condition 3 adds "help with graded work" and "a figure would help"; an example stays short and illustrative.
- **Visuals and the shared guarantees on this path (a decision).** No visuals line is copied: when a figure would help, the request leaves the index for `explain`, which carries the visuals habit. The five shared guarantees are about handling a source; a plain term has none, and the one that applies (nothing from memory presented as checked) is the copied "No source" line.
- **Marker robustness.** The build now refuses a marker in any file outside `INDEX_SOURCES`, a marker on a wrapped line (the line must start a bullet, numbered item or bold paragraph after a blank line or list item), and a marked line with a relative link; a marker on a last line without a newline works. The marker is stripped from every generated page except the index and from `tools/list_defaults.py` output. AGENTS.md names `INDEX_SOURCES`.
- **Evals.** `--version <old>` for E10/E11 now injects the old index plus `explain`, the real old path. `no_dated_citation` flags only citation shapes ("(Name, 1970)", "Name (1970)", DOIs, "et al."), not any year.
- **README.** The `Skill: index` sentence says it applies with the one-link prompt.
- **Not changed:** the route table row "Understanding a term, …" and the copied line "`explain` opens with the answer … in the source's notation" could tempt a false `Skill: explain`; none of the 16 candidate replies did, and a false code fails the header check. The widened E07 gap pattern can match generic phrases; it is a manual check guarded by `GUESSED_FORM`.

The post-review wording was not rerun through the simulation. The added conditions only send more requests to `explain`, the previous behavior.

## Known limitations and follow-up

- One or two runs per cell, one model, graders of the same family; differences of one point are noise. The simulation is a Claude Code agent with a fetch script, not a chat Project's web reader.
- The plain-term boundary was probed with eight request types; a real user's phrasing will be more varied. The rule is to open `explain` when unsure, so a miss costs a fetch, not a guarantee.
- Compact route pages were not built: nothing yet shows that a shorter route keeps the full pages' behavior.
- After publication, run the [Project cases](../tests/link-route-evaluation.md) 1, 6, 16, 18 and 19 in a real Project and `python3 tests/behavioral_evals.py --version live --only E07 E08 E10 E11` with a web-capable agent, inspecting the retrieval trace.
