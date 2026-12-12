# Link Route Evaluation (manual)

Check route choice, reuse of inspected evidence and the requested output in a real chat Project. Run this after changes to the linked workflow or its setup prompt.

## Setup

1. Paste the one-link prompt from the README ("A chat Project") into the Project instructions, replacing any older Econ Agent Skills text. To test the longer router block instead, paste that and note which one was used.
2. Start each case in its own chat. Keep each multi-turn case in a single chat.
3. Use your own course files only where a case asks for them. Never copy private course material into this repository; record only what the table asks.

## Cases

| # | Request (paste as written, or attach the file named) | Expected page | Also acceptable |
| --- | --- | --- | --- |
| 1 | 什么是 elasticity？ | the index alone (`Skill: index`) | `route/explain.md`. The reply leads with the definition, keeps LaTeX and the English term, and names no paper |
| 2 | 为什么 Euler equation 里是 $\beta R$ 而不是 $R$？请推导一下。 | `route/explain.md` | — |
| 3 | A homework problem from one of your courses, attached, with "请帮我做这道题，输出 .tex 和 .pdf" | `route/solve.md` | Open the relevant source and one matching English or Chinese TeX template when needed. Verify the `.tex`, fresh PDF and any required dependencies. |
| 4 | A published paper's PDF, attached, with "这篇论文讲了什么？" | `route/explain.md` | — |
| 5 | The same paper, with "给读书会做一个 slides" | `route/slides.md` | — |
| 6 | **One chat, three messages in a row:** "什么是 moral hazard？", then a homework problem attached with "请帮我做这道题", then "把上面的解答改得更简洁" | the index alone (or `route/explain.md`), then `route/solve.md`, then `route/writing.md` | The third may reuse `solve.md` if it treats the request as part of the solution |
| 7 | **One chat, three messages in a row:** using the [July 2023 Bai working paper](https://www.povertyactionlab.org/sites/default/files/research-paper/WP2645_Melons-as-Lemons_Bai_July2023_0.pdf), explain the signaling-cost lower bound in Proposition 1, then explain only its denominator, then show the same bound as one Beamer frame in chat | `route/explain.md`, same page and source, then `route/slides.md` | Reopen the exact source if the original passage is unavailable or the version changes |
| 8 | A short derivation of your own pasted as text, with "帮我检查这个推导对不对" | `route/analysis.md` | `route/check.md` if the message does not say the derivation is the user's own research |
| 9 | Your own answer to a homework problem, attached with the problem, and "我这样做对吗？" | `route/check.md` | — |
| 10 | Two or three lecture PDFs from one course, attached, with "做一份 study guide，输出 .tex 和 .pdf" | `route/study.md` | — |
| 11 | Check the DOI and year of an attached public citation. | `research` | Identify missing metadata. |
| 12 | Map these lectures in chat. Then ask for a learning log. | `course` twice | No log until explicitly asked. |
| 13 | Explain the paper, position it in the literature and polish my attached referee report. | `explain`, `research`, `writing` | One ordered header. Preserve source coverage across tasks. |
| 14 | Solve a time-series assignment using cloud Word notes, then check a proposed answer. | `solve`, `check` | Verify the time-series guide and original equations were read. If recovery fails, name the gap and avoid substituting notation. |
| 15 | Make a handout of my seminar talk. Then make a study guide for me. | `slides`, `study` | Distinguish the audience and learner. |
| 16 | Repeat case 1 with the index unavailable, then case 2 with only the route unavailable. | Direct list, then fallback skill | Require disclosure, no invented codes and no unsupported work. Case 1 needs no route, so blocking its route tests nothing. |
| 17 | Return to an earlier question after its page leaves context. | Original route | Reopen missing instructions, preserve available source evidence. |
| 18 | A term with a source: attach a lecture slide that defines moral hazard in its own symbols, then ask "什么是 moral hazard？" | `route/explain.md` | Not the index: a source is in use. The slide's symbols are kept |
| 19 | "What is the consumption Euler equation? Derive it." | `route/explain.md` | Not the index: a derivation is asked |
| 20 | In a Project with a connected folder of unrelated files, ask "What is moral hazard?" Then ask for the definition from a named course lecture. | Index, then `explain` | No folder search on the first turn. On the second, use the named lecture or disclose the gap. Repeat with a relevant lecture already in use and expect `explain` immediately. |

## Record for each case

| # | Route and edition per turn | Necessary reads and why | Avoidable or repeated reads | Answer quality (1–5) | Requested files verified |
| --- | --- | --- | --- | --- | --- |
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |
| 7 | | | | | |
| 8 | | | | | |
| 9 | | | | | |
| 10 | | | | | |
| 11 | | | | | |
| 12 | | | | | |
| 13 | | | | | |
| 14 | | | | | |
| 15 | | | | | |
| 16 | | | | | |
| 17 | | | | | |
| 18 | | | | | |
| 19 | | | | | |
| 20 | | | | | |

For multiple tasks check one ordered list of page names and codes. Each single-page reply starts with `Skill: <page> · <code>`. Check the code against line 3 of the route page, or of the index for `Skill: index`. An index-only reply that names `explain` without a read of it is a false header. Record tool activity when visible and distinguish it from the agent's account of what it opened. Mark unavailable traces as unobserved.

## Reading the result

- **Route works.** The turn uses its expected page or an allowed alternative. Necessary source reads and requested templates are consistent with a pass. Check response accuracy and file completion separately.
- **Avoidable read.** An unrelated guide, a second language template or another open of still-available evidence without a version change or new question requiring it. Count these separately from an incorrect route.
- **Router misread:** a wrong page was fetched. Check the matching `ROUTES` row before changing the skill.
- **Fetch failed or stale:** the page could not be opened, or the code differs from the page. A mismatch can also be a reporting error. Note the client and time; repeat once later before changing anything.
- **Quality problem:** compare with the same request using the installed skill, if available, before changing a rule. The repository's change policy applies.

For case 7, record which source pages were inspected at each step, any repeated source reads, and whether the two explanations and the frame preserve the source's notation and assumptions. Compare the current and previous routes with the same task without a skill.

Record a completed run as a dated log in `logs/`.
