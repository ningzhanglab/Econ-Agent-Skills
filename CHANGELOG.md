# Change Log

A short, chronological summary of meaningful changes to the Econ Agent Skills repository. Newest changes appear first. Detailed records explain rationale and validation in [logs/](logs/README.md). Exact diffs and commit history are preserved by Git.

## Unreleased

- **Fixed** the general-link guidance for plain definitions. Use known relevant sources without searching unrelated folders. Added checks for incomplete rules, definitions, math and edition headers. [Validation and limits](logs/2026-12-12-index-validation.md).

- **Changed** the one-link index to answer a plain term itself ("What is moral hazard?", with no file or lecture and nothing beyond a definition), using `econ-learn`'s own lines; the reply shows `Skill: index · <code>`. Anything that needs a source, derivation, check, literature or file opens its full page as before. Same URL and pasted text, no re-paste. In a simulated Project a plain term read about 6 KB in one fetch instead of about 36 KB, with blind quality scores on par with the full page. [Evaluation and limits](logs/2026-12-12-index-plain-term.md).
- **Changed** the one-link setup to coordinate follow-ups, mixed tasks and missing pages. Each task has its own edition code. After publication, replace the pasted Project instructions once to get index recovery and folder reuse. The URL stays the same.
- **Fixed** equation grouping, economics guidance, reference checks, course code precautions, learning log consent and writing examples. Added a live-link evaluation option and regression tests. [Comparison and limitations](logs/2026-12-12-one-link-and-correctness.md).

- **Fixed** assumptions in six teaching guides and the Solow growth example. The Word reader preserves underbars and flags unsupported math structures. The reference checker distinguishes given names from surnames in common BibTeX forms. [Checks and limitations](logs/2026-12-11-correctness.md).

- **Changed (econ-learn solve, at the user's request):** a homework or exam solution that uses a concept, test or method not in the course materials lists each such concept and where it is used in the chat reply; the submitted file does not carry the note.

- **Fixed (econ-learn check):** checking the student's answer follows the same rule as solving: equations missing from the course notes are recovered from the file itself before judging, or the unseen notes are named; the answer is never judged against textbook notation in their place. [Check recovers equations](logs/2026-12-11-check-recover-equations.md).

- **Fixed (econ-learn solve):** when the course notes come back without their equations (a Drive reader dropped every equation from Word notes), the agent recovers them from the file itself before solving, or names the unseen notes; it no longer fills the gap with textbook notation and method. [Recover equations before solving](logs/2026-12-11-solve-recover-equations.md).

- **Changed (econ-learn solve, at the user's request):** a homework file in TeX starts from the skill's simple notes template, like other files, without the study-guide boxes.

- **Fixed (repository tools):** `efcdf11` changed the link generator without committing the regenerated `link/` pages, so CI's `build_all.py --check` failed on `main` while `tools/check_all.py` passed locally (it rebuilds first). The pages are regenerated, and `check_all.py` now ends with a note listing generated files (link pages and whole-file shared copies) that differ from the last commit. [Uncommitted generated files](logs/2026-12-07-check-all-uncommitted-generated.md).

- **Fixed (econ-learn, whole-skill review):** the Codex/OpenAI agent card no longer frames every request as an explanation (it named only explaining and prompted "answer first, then the missing bridge"); numerical-methods detail from one kind of course moved from the general Explain page to the Macroeconomics guide; in a statistics course an explanation closes with the statistical meaning when there is no economic one; stale "Derive" and "Connect" link labels renamed. [Review fixes](logs/2026-12-07-econ-learn-review-agent-card-numerics.md).

- **Changed (econ-learn study, at the user's request):** the Length Default only says not to compress (no page reference, no picture and example required per idea); in a theory course the idea of a proof counts as part of the big idea, with the full proof in a derivation box or the detailed handout; the main-question example adds a theory question. [Length and theory courses](logs/2026-12-07-study-length-theory-courses.md).

- **Changed (econ-learn study, at the user's request):** length has no upper limit but each idea gets room for its picture and hand example instead of compressing (a lecture often takes a few pages); the guide's question is posed about the main example in concrete terms so later chapters return to it. A review of the whole handout path also removed leftovers that contradicted earlier changes: the formula re-check in Deliver a file and the "short answer" line in `SKILL.md` no longer apply to study guides, the templates no longer put illustrative numbers in the Aside box, and README and DESIGN_V2 describe the current finish line. [Length and main question](logs/2026-12-07-study-length-main-question.md).

- **Changed (econ-learn study, at the user's request):** four more fixed forms loosened: usually one chapter per lecture (a short lecture may join its neighbor, a long one take two); terms defined briefly, not in exactly one sentence; check-yourself questions in whatever form suits the material; the planning steps merged into one storyline the agent thinks through for itself. [Four forms loosened](logs/2026-12-07-study-four-forms-loosened.md).

- **Changed (econ-learn study, at the user's request):** figures, tables and worked examples are used generously, planned per mechanism, comparison and idea; the remaining fixed pieces are loosened (the opening orients rather than following a set form, the recap's limitation only where one matters, the main example only where it fits, a second example and the per-turn variant question no longer fixed). [Visuals and loose structure](logs/2026-12-07-study-visuals-loose-structure.md).

- **Changed (econ-learn study, at the user's request):** transitions between steps and chapters read naturally, as in a good lecture: the next step grows out of what the last left open, without stock lines. [Natural transitions](logs/2026-12-07-study-natural-transitions.md).

- **Changed (econ-learn study, at the user's request):** the handout rules go back to the short version that produced the preferred handout, keeping every preference the user set; the `study` route bundles the Figures and Reading sources guides again (figures had dropped after they became links); the newcomer check no longer adds left-out derivations back; illustrative numbers stay in the step, not in an Aside. The page is now habits, not a checklist: parts of a step are skipped when they do not fit, check-yourself questions and the Notes check appear only where they help, and a handout no longer gets the formula-by-formula re-check (understanding, not auditing the lecture). [Back to short rules](logs/2026-12-07-study-back-to-short-rules.md).

- **Fixed (econ-learn study):** simplifying a handout never drops a condition the result needs (a trim had removed this, and a generated handout lost a theorem's condition); before switching examples, check whether the course applies the main example to the chapter's topic; a hypothetical gist-first step in `examples/` calibrates the default style. [Conditions and example](logs/2026-12-07-study-conditions-and-example.md).

- **Added (econ-learn templates, at the user's request):** both notes templates define the study-guide boxes, `derivation`, `aside`, `\notesmark` and `notescheck`, so handouts look the same each time; the English notes template is now `econ-learn`'s own rather than a copy of the shared handout template. [Template boxes](logs/2026-12-07-notes-template-study-boxes.md).

- **Fixed (econ-learn, whole-skill review):** seven conflicts or stale phrases fixed (hand example, a handout's lecture errors in Reading sources, labels by layout in `SKILL.md`, the proof-order exception, Figure Index only on need, a stale Why pointer, the undefined "Handbook") and nine repetitions removed (quick-step rule, indexes Default, check-yourself, the formula-opening rule, the Solve course-rules Default, generic text in the Time Series and Figures guides). [Review fixes](logs/2026-12-07-econ-learn-review-fixes.md).

- **Changed (econ-learn study, at the user's request):** handouts default to the big idea first: what each idea is for, how it works and when it applies, with only the formulas the reader needs, short or omitted derivations (full ones in a detailed handout), no chapter opening with a formula, and generous figures and tiny hand examples. Check-yourself questions test the idea. The detailed handout is the medium level, close to the lecture's derivations, made on request and by default for a written exam review. [Big idea first](logs/2026-12-07-study-big-idea-first.md).

- **Changed (econ-learn study, at the user's request):** a lecture built around its own example leads its chapter with that example even when the main example fits; the main example appears briefly for comparison and the roadmap names both. An incidental lecture example is only pointed to. [Lecture's own example](logs/2026-12-07-study-lecture-own-example.md).

- **Changed (econ-learn study, at the user's request):** in a handout, source labels are set by layout and explained once (unmarked = the lecture, derivation box = derived, Aside = added); a checked error in the lecture is corrected in the text with a footnote mark, and each chapter's Notes check gives the lecture's form, the correction and the reason; one main example runs through as many chapters as it fits and is switched only for a missing feature, with the reason given and each chapter's example in the roadmap. [Labels, errors, main example](logs/2026-12-07-study-labels-errors-main-example.md).

- **Changed (econ-learn study, at the user's request):** handouts stay readable for a newcomer under the guarantees: the guarantees decide what is said, not how it is taught; the running example prefers the course's own data, output or worked example; source labels go at the switches, not on every sentence, with a suspected error noted beside its expression; long algebra goes in a derivation box after its step, and the check-yourself test counts those boxes. The `study` route links the Figures and Reading sources guides instead of bundling them (about 6,100 to 5,100 words). [Readable handouts](logs/2026-12-07-study-readable-for-newcomers.md).

- **Changed (all skills, at the user's request):** three fixes from a test run of the handout rules. **Output folder:** the skills' file Defaults now state the cloud-drive rule the README prompt already gave (`Agent Outputs` inside the course or project folder), and an output folder that already exists for that course, even one named a little differently, is reused instead of making a second. **Document language:** a created document is in English unless the user asks otherwise; chat replies still follow the user's language. **Length (econ-learn study):** no length target for a lecture or a whole course. **Unreadable Word equations (econ-learn):** legacy Equation Editor or MathType objects (WMF previews) are converted to PNG and read when tools allow, otherwise the student is asked once for a PDF saved from Word; a missing equation is never skipped silently but marked in the document and listed in the reply. The Word equation reader now counts equation objects and handwritten ink separately, so ink no longer looks like missing math. [Folder, language, length](logs/2026-12-07-output-folder-language-length.md).

- **Changed (econ-learn, at the user's request):** [explain.md](skills/econ-learn/tasks/explain.md) is sorted by the question asked (what is it, why does it hold, how is it derived, how do these connect), after a section on reading the source first; the paper and screenshot sections are folded in, since the kind of source changes how it is read, not which section applies. No rule removed. [By question](logs/2026-12-07-econ-learn-explain-by-question.md).

- **Changed (econ-learn, at the user's request):** the five `explain` pages (term or screenshot, why, derive, paper, connect) are merged into one [explain.md](skills/econ-learn/tasks/explain.md) with a section per kind of question; the agent opens only the section it needs. Rules are unchanged; restatements between the pages were dropped. The `explain` route address is unchanged. [One page](logs/2026-12-07-econ-learn-explain-one-page.md).

- **Fixed (econ-learn modes, review follow-up):** the two failures from the comparison run are fixed: a handout states which pages were read in the chat reply, not in the document, and brings in Homework only when the student attached or asked for it. `study` covers exam preparation in chat as well as in writing; `check` also tests an answer against the field's known traps; checking one's own coursework routes to `econ-learn`, not `econ-analysis`. Rules stated twice were trimmed (Why, Derive, Solve Defaults, the `SKILL.md` formula line), the `explain` page table merged into the mode table, and the description shortened. New behavioral case E08: a `check` reply points out the error without giving the correction. [Follow-up](logs/2026-12-07-econ-learn-modes-followup.md).

- **Testing (econ-learn modes, first comparison run):** one real request per mode on two of the user's courses, each run with the new pages, the previous pages and no skill, graded blind. New ranked first for `check` (the only one to leave the fix to the student), `explain` and `study` (32/35 against 27 and 22: a running worked example, a question-first roadmap and variant questions), and second for `solve`, where both skill versions were correct. Two failures recorded but not yet fixed: process notes inside a handout and unrequested Homework mapping. [Evaluation](logs/2026-12-07-econ-learn-modes-evaluation.md).

- **Changed (econ-learn, at the user's request):** requests are routed by **mode**, set by what the student wants to take away: `explain` one point (opens with the answer), `solve` a problem (homework, past exams, coding problem sets), `check` the student's own answer, understanding or course code, or quiz them (new), and `study` a whole lecture, course or topic (handouts, study guides, exam review, teaching from zero); `course` maps a course or keeps a study log. Task pages are renamed to match, and the link routes `term`, `paper`, `homework` and `lecture` fold into `explain` (now covering every one-point question), `solve`, `check` and `study`. **Re-paste the README router block** if you use it; the one-link setup needs no change. `check` points out where each error is and why, and gives no correction until asked. Handouts: the reader's target task is named first, the step order allows proofs and mechanisms their own start, every handout has variant check-yourself questions, and the agent solves one from the text before delivering; rules repeated elsewhere were removed. `econ-present`'s handout is the talk's prose version; notes templates have a neutral body. [Modes](logs/2026-12-07-econ-learn-modes.md).

- **Changed (econ-learn, at the user's request):** handouts now follow the model of a study guide the user preferred. A guide spanning several lectures is one connected story, one chapter per lecture, driven by one question and one running example; separate per-lecture handouts are made only on request. Each step goes problem, idea, worked example by hand, picture, then the formula with symbols in words. Each chapter ends with its key idea, two or three check-yourself questions with answers, and a bridge to the next; there is one roadmap and one recap per document, not one per chapter. A multi-lecture guide opens with one page: a visual map or table of how the lectures connect, combined with any overview diagram rather than beside it, and tables or diagrams are used where a comparison of models, methods or cases is the point. Length is a soft limit that never costs a worked example, a picture of a mechanism or a bridge (it replaces "usually a few pages per lecture"). [One connected guide](logs/2026-12-07-handouts-one-connected-guide.md).

- **Changed (econ-learn, at the user's request):** handouts, lecture notes and study guides exist to make the reader understand, not to write a book: brevity wins when a rule would add length without understanding, and the length default is usually a few pages per lecture. They are written for a reader meeting the topic for the first time, as a sequence of steps with connecting parts rather than a summary or glossary. [Whole lecture](skills/econ-learn/tasks/study.md#write-for-understanding) now has the agent plan a storyline of steps before writing, build each step as question, concrete case, formal statement and meaning, define every term at first use, carry one running example, keep full treatment for the few core ideas (a supporting term gets a one-line definition, and length follows the source), open with a roadmap of the steps as questions and save results for the recap, link each step to the next, place each figure beside its explanation, and read the draft as the newcomer before delivering. Its old "Build the lesson" design check is folded in, and the Default "each block opens with its main result" is removed in favour of the opening roadmap. The same procedure scales: a detailed handout writes out every derivation and adds a second example for the hardest ideas and check-yourself questions; learning a whole course starts with a one-page Course Map and then gives one linked handout per lecture. **Routing:** the index's lecture row now names handouts and study guides, the course row now says "Mapping a course", and the term and exam-preparation pages send a written handout to the same method, so one procedure serves every handout. **Re-paste the README router block** if you use it; the one-link setup needs no change. **Shared file delivery:** figures are placed with `[H]` or `[!htbp]` right after their paragraph, and the render check confirms they landed there. [Teach, not summarize](logs/2026-12-07-handouts-teach-not-summarize.md).

- **Removed (link editions, at the user's request):** the four old-address pages `link/econ-teaching.md`, `link/econ-writing.md`, `link/econ-learn/term-or-screenshot.md` and `link/econ-learn/homework-exam.md`. **A setup that still uses one of these addresses stops working; re-paste the README prompt.** [Redirects removed](logs/2026-12-02-remove-old-address-redirects.md).

- **Added (econ-learn, at the user's request):** two field guides. [Math Camp](skills/econ-learn/guides/math-camp.md) covers proofs, real analysis and optimization (KKT and constraint qualifications, compactness, envelope, implicit function and maximum theorems, fixed points) and is opened for a proof's mathematics in any field. [Finance](skills/econ-learn/guides/finance.md) covers asset pricing, no arbitrage, factor models, predictability and Modigliani–Miller. Both are linked from the homework route rather than bundled. [New guides](logs/2026-12-02-math-camp-and-finance-guides.md).

- **Changed (link editions, at the user's request):** the homework route page no longer bundles the four field guides; it links each one, and a homework answer opens only its field's guide. The page drops from 47.5 KB to 27.4 KB, and the time-series guide no longer sits at the end of a page a web reader might cut off. A homework request in a web chat now takes one more fetch. [Homework route](logs/2026-12-02-homework-route-field-guides-linked.md).

- **Testing (behavioral red lines, first model run):** E01–E07 run with the current pages and with no skill: 5/7 against 3/7 as scored. Without the skill the model dropped "robust" from "robust standard errors", rewrote a clean paragraph and listed papers with volumes from memory, unlabeled. The E07 check missed two ways of saying the equation was not provided and now accepts them. **Fixed:** the shared "Where files go" Default now includes the working folder when there is no source file, as the storage policy says. [First run](logs/2026-12-02-behavioral-evals-first-run.md).

- **Changed (all skills, at the user's request):** where requested files go. With files on the user's computer, one `<Topic>_Agent_Outputs/` folder, reused for that topic: at the root of a course or project folder (all its outputs, learning logs included), beside a lone source file (`Kotz2021_Agent_Outputs/`), or in the working folder when there is no source. With no folder to write to, the file is given in the chat. In a web chat, the README's chat prompt and router block say where: sources from a cloud drive get `Agent Outputs` inside their course or project folder; uploaded files need no folder and are given in the chat. The skills themselves no longer require a folder named exactly `Agent Outputs`. A place the user names still wins. **Re-paste the README prompt or router block** to pick up the web rule. [Output folder](logs/2026-12-02-output-folder.md).

- **Changed (econ-present, at the user's request):** two new slide styles. The [navy template](skills/econ-present/templates/navy-slides.tex) (serif, navy accent, title rule) is now the default deck look; the simple template and the new [classic template](skills/econ-present/templates/classic-slides.tex) (default theme, blue titles, red alerts) are used on request, and the handover may mention them once. Templates set the look only. Both new templates compile with PDFLaTeX and XeLaTeX and pass the TeX bundle checker; the slides link route now includes the navy template. [Slide styles](logs/2026-12-02-econ-present-slide-styles.md).

- **Documentation (at the user's request):** the README is rewritten for economics PhD students who do not code: what each skill does for them with example requests, the five guarantees in plain words, a table for choosing a setup (chat Project, local agent, install) with step-by-step instructions, and files and preferences. Task pages, scripts, release steps and evaluation moved to "For the maintainer". The README is English only. No skill text changed.

- **Documentation (installation, at the user's request):** the README describes a third way to use the skills: clone the repository and chat with a local agent (Claude Code, Codex, Cursor) started in the course or project folder, with an opening prompt, a Claude Code symlink option and `git pull` for updates. [Clone and chat](logs/2026-12-01-readme-clone-and-chat.md).

- **Added:** an MIT `LICENSE` and a License section in the README naming the adapted projects and their licenses.

- **Added (econ-analysis, a fifth skill, at the user's request):** checks and runs the user's own models, proofs, data and code. Every number comes from a run, a shown derivation or the user's named output file; what the algebra or code shows is kept apart from the assumptions a reading needs; the user's code runs on a copy; restricted data stay local. Three task pages: models and proofs, measurement and data, estimation and simulation. `econ-learn`, `econ-research` and `econ-write` point to it, and a new `route/analysis.md` page serves it by link. **Re-paste the README router block** if you use it; the one-link setup needs no change. A same-day review added reading a script before running it, labels values chosen for a check, and removed rules stated twice. [New skill](logs/2026-11-29-econ-analysis-skill.md).

- **Testing (own-research pilot):** a proof review and a simulation reproduction were run on one of the user's own unpublished proposals. All algebra held and the rerun reproduced every printed number; five statement-and-proof consistency problems were found. [Pilot runs](logs/2026-11-29-own-research-pilot-runs.md).

- **Added (tests):** `tests/behavioral_evals.py` runs seven red-line requests (technical terms, new AI patterns, minimal edits, conditional hedges, references from memory, process notes on slides, unseen equations) through a model command, with the current route pages, another commit's or none, and checks the replies deterministically. It is run by hand; its checks have unit tests. The own-research pilot adds a proof-review case and an estimate-reproduction case, not yet run. [Behavioral evals](logs/2026-11-29-behavioral-evals-and-pilot-cases.md).

- **Improved (econ-write):** the AI-patterns guide adds trailing participle clauses, built symmetry and op-ed hooks, lists more dual-use economics words (leverage, framework, dynamics, trajectory, friction, spillover) and says not to even out the writer's cadence. Editing leaves clean sentences alone and rechecks new text for patterns; statements of purpose, research statements, cover letters and grant proposals are covered. Two manual evaluation cases test de-AI editing. [De-AI editing](logs/2026-11-29-econ-write-de-ai-editing.md).

- **Improved (econ-present):** streamlined source intake and the handover, clarified evidence for literature comparisons and table takeaways, and aligned editable slide content with frames across overlays. [Workflow review](logs/2026-11-24-econ-present-workflow-review.md).

- **Changed (econ-present, at the user's request):** research talks normally include a dedicated Related Literature slide, and equations default to standard displays with emphasis used sparingly.

- **Changed (econ-present, at the user's request):** the questionnaire updates the default audience, story order, equation density, derivation placement, figure treatment, bottom-right frame counter and delivery checks. [Presentation preferences](logs/2026-11-24-econ-present-questionnaire.md).

- **Fixed and changed:** the BibTeX checker distinguishes malformed input from an empty bibliography, the TeX checker verifies downloaded copies by SHA-256, and the Project evaluation counts necessary and repeated reads separately. [Final audit fixes](logs/2026-11-24-final-audit-fixes.md).

- **Fixed:** the TeX bundle checker detects stale PDFs against a clean build and can produce the delivery PDF directly. The BibTeX checker preserves quoted LaTeX accents, reports parse failures and compares complete year fields. Research reading coverage names the sections or pages read when coverage is partial.
- **Changed:** follow-ups and local edits use the relevant material, handoffs carry inspected source coverage, and Project pages put task procedures ahead of optional resources. Lecture Defaults and course file delivery stay on their route pages. Added an own-research workflow pilot. [Workflow and helper fixes](logs/2026-11-24-workflow-and-helper-fixes.md).

- **Changed (econ-learn, econ-write and econ-present, at the user's request):** replaced the shared English article template with the supplied homework and report version, which includes theorem, table and citation support.

- **Changed (econ-learn, econ-write and econ-present, at the user's request):** the notes, report and prose handout templates use the same left-aligned article layout, without a running header and with page numbers centered at the bottom. The Beamer template centers frame numbers. The corresponding link editions include their templates. [Template update](logs/2026-11-23-report-and-presentation-templates.md).

## 2026-11-20

- **Changed (README, at the user's request):** the recommended Project setup is again one link, to the index, in a short prompt (about 380 bytes) that carries the every-message rule and never needs re-pasting; the longer router block that lists all nine pages is the alternative when the index fetch is unreliable. A test keeps the rule in the prompt and on the index page.

- **Changed (link editions):** the Project router block is shorter (2,153 → 1,575 bytes; the text outside the nine URLs roughly halved), with the per-message rule kept. Page addresses are unchanged; re-paste the block to get the shorter text. [Shorter router](logs/2026-11-20-shorter-router.md).

- **Fixed (link editions):** after the user saw skills skipped on later messages in a chat, the router picks a page for every message, not only the first, and every reply that follows a page starts with `Skill: <page> · <code>` (replacing the first-use `Skill edition:` line). **Re-paste the README router block.** [Route every message](logs/2026-11-20-route-every-message.md).

- **Changed (econ-learn):** the course, versions, large-file and learning-log pages are rewritten shorter (3,900 → 1,446 words), keeping their rules and dropping cloud-drive procedure; the `course` route page is 25 KB instead of 43 KB. **(econ-write):** "It is not a tool for hiding AI assistance" is removed; the once-only disclosure reminder stays. [Trim log](logs/2026-11-20-trim-course-pages-and-write-sentence.md).

- **Changed (link editions):** paste-a-link is now one fetch per request. Nine self-contained pages in `link/route/` each hold a skill's `SKILL.md` plus every task page, guide and template that kind of request needs (16–47 KB). A router block in the README, generated from the same table, goes into the Project instructions. Replies no longer end with a list of files read; the `Skill edition:` line stays. Old addresses still work. **Re-paste the README router block into your Project.** [Link-first routes](logs/2026-11-20-link-first-routes.md).

- **Fixed (econ-learn scripts):** the Word equation reader keeps a delimiter's separator, so E(Y|X) is no longer read as (Y, X). The figure inventory names the right section for `\section*`, Beamer `\begin{frame}{Title}` and titles with nested braces. A test now fails if a pinned-preference file is listed twice. [Helper-script audit](logs/2026-11-20-helper-script-audit.md).

- **Fixed (econ-research):** the reference checker no longer passes a first author whose name only contains the record's surname (`Liu` for `Li`), splits authors on `AND` in any case, and reads LaTeX accents, so correct entries such as `Gal{\'\i}` no longer FAIL or WARN. Lookups retry rate limits and server errors, and each DOI is fetched once.
- **Fixed (tests):** a duplicate key had hidden one pinned homework preference; it is checked again.
- **Changed:** "Homework as a guide to what matters" moved from the homework page to the whole-lecture page (combined homework page 21,614 → 20,217 bytes); the practice-question default is stated once; `econ-present` allows a quotation's page and points to the template for Appendix buttons; `econ-write` says how a report file is saved and compiled; `econ-research` drops two restated rules; linked replies list skill files only when they opened some.
- **Added:** `tools/check_all.py` runs every check in one command. [Audit fixes](logs/2026-11-20-audit-fixes-and-check-script.md).

## 2026-11-19

- **Changed:** the combined link no longer tells the model to open only the task page after `econ-learn` has been read; the fallback to the separate pages stays. The README no longer implies that the paste-a-link method was evaluated for answer quality. Reference verification accepts subtitle, `&` and markup differences in otherwise matching titles. [Drop the task-only route](logs/2026-11-19-drop-task-only-route.md).

- **Changed:** the combined link offers a task-only page once `econ-learn` is loaded and points to the separate pages if a combined page is unavailable. The literature task uses the skill's ranking default.
- **Fixed:** the TeX helpers handle wrapped and starred graphics, literal unbraced inputs, and common Beamer overlay forms in the bundle checker. Reference verification flags reordered titles. Packaging stops when the checkout's tracked files cannot be listed, and CI checks link freshness before TeX installation. [Follow-up audit](logs/2026-11-19-follow-up-skill-audit.md).

- **Changed (link editions):** the combined URL routes all four skills through a shorter index. Standalone terms and homework go straight to pages that include the skill and task rules. Downstream Markdown pages use full links, and edition codes also cover the link generator.
- **Fixed:** Poppler uses the visible PDF page and handles dotted PNG names. The reference checker reads parenthesized BibTeX entries and compares Crossref dates with mixed precision. CI installs the TeX packages required by the English notes template. [Maintenance log](logs/2026-11-19-combined-link-and-review-fixes.md).

## 2026-11-18

- **Added (econ-present):** `scripts/crop_figure.py` saves one figure from a PDF page as a PNG, using PyMuPDF or Poppler. The slide then holds only that figure, not a whole page trimmed in TeX. `SKILL.md` names it and asks for the saved image to be opened to check that every panel is whole. This answers cropping failures in both real-paper runs (Jones 2026; Bai 2025, "Melons as Lemons").
- **Changed (econ-present):** revising a deck and the content file moved, with their wording unchanged, to `tasks/revise-deck.md` and `tasks/content-file.md`. The titles rule is shorter but keeps every requirement. `SKILL.md`, read on every request, is about 10% shorter, and no rule was removed. CI installs Poppler so the crop test runs. Details: [2026-11-18 — figure cropper and a shorter SKILL.md](logs/2026-11-18-econ-present-crop-tool-and-shorter-skill.md).
- **Testing (econ-present):** the same reading-group request on Bai (2025, RES) was run with the changed skill and the previous one, and graded blind out of 18: changed 16, previous 15. Neither deck has a fidelity error. The point comes from figures: the previous deck had two flawed crops and fewer of the paper's figures. Both decks left N or units off main tables. Details: [2026-11-18 — Melons rerun](logs/2026-11-18-econ-present-melons-rerun.md).

## 2026-11-17

- **Changed (econ-learn):** a Homework request with only the assignment looks in the assignment's folder and the course folder above it for the lecture before solving, and a "choose a model" question uses the course's own criteria; every Homework problem in a field reads that field's guide; the Time Series guide adds two traps (a level shift biases ADF toward a unit root; AIC/SBC compare only models on the same observations). Details: [2026-11-17 — Homework source and submission](logs/2026-11-17-econ-learn-homework-source-and-submission.md).
- **Default added (econ-learn, at the user's request):** a homework file follows the assignment's own format, filename and attachment rules and adds no section it does not ask for; it holds the solution with its own caveats, and notes on the work itself (which files were read, what a tool could not open) are reported in chat.
- **Added (econ-write):** `templates/simple-report.tex`, a plain LaTeX starting point for homework, reports and short writing (economics math, tables, figures, lists, `natbib`, `hyperref`, `cleveref`), linked from the skill's Defaults. Details: [2026-11-17 — econ-write report template](logs/2026-11-17-econ-write-report-template.md).
- **Default added (econ-learn, at the user's request):** homework solutions use plain wording (no filler openers or closers, no "not just X but Y", no repeated conclusion); a request to remove AI traces goes to `econ-write` for the full pass.
- **Changed (econ-learn):** `templates/simple-notes.tex` now uses the report template's page setup and packages (1in margins, table, figure, list and citation packages), keeping its "Lecture Notes" title and three sections. The Chinese template is unchanged.

## 2026-11-16

- **Default changed (econ-present, at the user's request):** slide titles take the form "Topic: point", with the same short topic on every slide of a section ("Weak Links: A Two-Task Example"), never the paper's full section heading; replaces one shared title per block of slides. Chosen after the real-paper run, where the v1 deck's titles read better than v2's full heading repeated on eight slides.

### econ-present — first run on a real paper

- **Testing:** the same reading-group deck request on Jones (2026, JEP) with v2 `econ-present`, the v1 slide rules and no skill, scored blind out of 16: v2 14, v1 15, no skill 8. Both skill decks covered every section, cropped the paper's figures, linked the Appendix both ways and passed the bundle checker; the no-skill deck could not be rebuilt from its folder. v2's lost point comes from the shared block titles the house style asks for. No skill text changed.
- Details: [2026-11-16 — econ-present on a real paper](logs/2026-11-16-econ-present-real-paper-comparison.md).

### v2 recheck — duplicates, leftovers, script paths, Beamer in CI

- **Fixed:** `econ-research` stated its scoping rule twice, listed its task files twice and restated three Defaults on the search page; each now appears once. Script usage lines no longer name `skills/econ-learn/...`, which the `econ-present` copy of the bundle checker pointed to; they read `python3 scripts/<name>.py` from the skill's folder. Five `econ-learn` templates and the learning-log page lose wording about GitHub, the repository's own logs and cloud-only output. `econ-learn`'s paper page says why it asks for the whole file rather than a one-page screenshot when only fetched text came back.
- **Testing:** CI installs Beamer and pgf, so the slides-template compile test runs on GitHub instead of being skipped.
- Details: [2026-11-16 — v2 recheck fixes](logs/2026-11-16-v2-recheck-fixes.md).

### v2 review fixes — narrower guide routing and leftovers

- **Changed:** `econ-learn` states when a guide is not needed (a bare term, a quick step, text already in view) and gives each guide a narrower situation, after the first comparison run showed two extra guides opened in every case.
- **Fixed:** wording left from v1 in the link index, `econ-research`, `logs/TEMPLATE.md`, `STORAGE_POLICY.md` and the README commands; Defaults sections added to the course and learning-log pages.
- Details: [2026-11-16 — v2 review fixes](logs/2026-11-16-v2-review-fixes.md).

### v2 rebuild — four skills, task pages, shared text

- **Changed (breaking):** `econ-teaching` is now `econ-learn` and `econ-writing` is now `econ-write`. Slides moved out of the teaching skill into a new skill, `econ-present`. Reinstall under the new names; old paste-a-link pages redirect.
- **Changed:** each skill is `SKILL.md` (Mission, Guarantees, Defaults, routing) plus `tasks/` and `guides/`. A request reads `SKILL.md` and one task page instead of up to five topic references: about 2,300 words for a bare term (was 4,750), 3,500 for a Homework problem (was 8,400), 4,100 for a deck (was 7,300).
- **Added:** `shared/` holds the five guarantees, the global defaults, file delivery and the TeX bundle checker once; `tools/sync_shared.py` copies them into the skills, `tools/build_all.py` runs every generator, and `tools/list_defaults.py` prints all preferences. A test pins 42 phrases for preferences the user asked for.
- **Changed:** `AGENTS.md` follows the new layout; a preference change now needs one changelog line, not a log file. `DESIGN_V2.md` replaces `DESIGN_V1.md`, which is kept as history. Entries below this one use the old names and file paths; their links were repointed to where each rule lives now.
- **Changed:** `README.md` rewritten around the four skills, the shared guarantees and the Defaults.
- **Evaluation so far:** structural tests pass. One blind comparison on three synthetic cases scored v2 41, v1 40 and no skill 37 out of 42, too close to rank v2 above v1. `econ-present`, `econ-write` and `econ-research` have not been run on real material in v2.
- Requested by the user after a review of all prompts and logs.
- Details: [2026-11-16 — v2 rebuild: four skills, task pages, shared text](logs/2026-11-16-v2-rebuild-four-skills.md).

### Econ Teaching — Prompt tidy after a full review

- **Fixed:** a Figure Index and a lecture-to-homework map were asked for without condition in `visuals-and-homework.md`; both now apply only when a reusable record helps, as the other references already said. One grammar error in `slides.md`.
- **Changed:** rules repeated across references point to the file that holds them; wording that answered earlier versions of the skill is removed; `SKILL.md` "Scope and boundaries" is a short list; 149 inline bold spans are plain text. One self-referring sentence removed from `econ-research`. Length is nearly unchanged (19,300 to 19,003 words).
- Requested by the user after a review of all prompts.
- Details: [2026-11-16 — Econ Teaching: prompt tidy after a full review](logs/2026-11-16-teaching-prompt-tidy.md).

### Econ Teaching — Slides: content file and speaker notes only on request

- **Changed:** decks are delivered as `.tex` and `.pdf` only. The `_content.md` file is now made only on request, like speaker notes. The reply may offer them in one line, at most once per conversation.
- Requested by the user.
- Details: [2026-11-16 — Slides: content file and speaker notes only on request](logs/2026-11-16-slides-content-file-on-request.md).

### Econ Teaching — Slides: no default talk length

- **Removed:** the default of a 20-minute talk with 12–15 main slides, and the checks that the slide count fits the time. A deck uses as many slides as telling the story clearly needs; a length the user states is still followed.
- Requested by the user.
- Details: [2026-11-16 — Slides: no default talk length](logs/2026-11-16-slides-no-default-length.md).

## 2026-11-15

_Chat LaTeX rule, wording now in force after the entries below: "Ordinary questions are answered in chat, with all math in LaTeX from the first answer, even a single symbol in a sentence; no file is created." (`SKILL.md`, Supporting duties). The entries on the separate rule line, delimiters, money and code describe wording that was later removed._

### Econ Teaching — Slides: Appendix title with subtitles

- **Changed:** `references/slides.md` now gives Appendix slides one shared title, "Appendix", with a subtitle (`\framesubtitle`) saying what each slide holds, instead of separate "Appendix: ..." titles. The template's Appendix slide shows it.
- Requested by the user, consistent with the shared block titles on main slides.
- Details: [2026-11-15 — Slides: Appendix title with subtitles](logs/2026-11-15-slides-appendix-subtitles.md).

### Econ Teaching — Slides: no section name in the footer

- **Removed:** the rule, added in the entry below, that marks sections with `\section` and shows the section name in the footer. The footer shows the page number only, and the template is back to the plain frame-number footer. Shared block titles, Proposition lead-ins and the Appendix links are unchanged.
- Requested by the user ("no need").
- Details: [2026-11-15 — Slides: no section name in the footer](logs/2026-11-15-slides-no-footer-section.md).

### Econ Teaching — Slides: shared block titles

- **Changed:** `references/slides.md` no longer gives every slide its own point title. Consecutive slides on one topic share one block title in one consistent style; each slide's specific point is said by the presenter and kept in the speaker notes when requested. Propositions, Definitions and Assumptions are named in a bold lead-in line on their slide instead of in the title. Appendix slides keep their own "Appendix:" titles. Sections are marked with plain `\section{...}` and named in the footer, matching the Outline. The flow check reads the block titles in order instead of every title.
- **Changed:** `templates/simple-slides.tex` shows a section footer, two slides under one block title and a Proposition lead-in.
- Requested by the user: on a one-hour deck, a different title on every slide, then sixty point titles in varied styles, made the audience lose track. Applied to that deck first: 13 block titles for 60 main slides.
- Details: [2026-11-15 — Slides: shared block titles](logs/2026-11-15-slides-block-titles.md).

### Econ Teaching — Slides: short paragraphs allowed

- **Changed:** `references/slides.md` now allows a short paragraph of two or three sentences on a slide where prose carries the point better than bullets (an intuition, an analogy, a figure's message). Long paragraphs are still out.
- Requested by the user, following the removal of the bullet count.
- Details: [2026-11-15 — Slides: short paragraphs allowed](logs/2026-11-15-slides-short-paragraphs.md).

### Econ Teaching — Slides: no fixed bullet count

- **Changed:** `references/slides.md` no longer caps a slide at 3–4 one-line bullets. A slide uses as many bullets as its point needs, sub-bullets may group details under a main point, and a slide is split when it carries two ideas or no longer fits at a readable size. The content file writes sub-bullets as indented list items.
- Requested by the user, who found the cap too restrictive for a seminar deck.
- Details: [2026-11-15 — Slides: no fixed bullet count](logs/2026-11-15-slides-no-bullet-cap.md).

### Econ Teaching — Slides: clickable links to and from the Appendix

- **Added:** `references/slides.md` now asks that every Appendix slide be one click from the main slide it supports, with a Back button returning there (Beamer frame labels, `\beamergotobutton`, `\beamerreturnbutton`). An Appendix slide no main slide points to is linked or cut. The content file shows each button as its own line, and the delivery check confirms every button lands on the intended page.
- **Changed:** `templates/simple-slides.tex` shows the pattern with one linked pair.
- Requested by the user after a one-hour deck whose Appendix could not be reached during the talk. Applied by hand to that deck first: 22 links, all read back to the right pages.
- Details: [2026-11-15 — Slides Appendix links](logs/2026-11-15-slides-appendix-links.md).

### Econ Teaching — Slides: checker compares the content file with the frames

- **Added:** `scripts/check_tex_bundle.py` now checks a Beamer deck's `_content.md`, when one exists beside it: the sections are numbered 1..n, there is one per frame, and the titles agree in order (math, TeX commands, punctuation and case ignored). Body text is not compared. A deck with overlays, section frames or nested inputs is skipped with a note. This matters because edits are applied back to the `.tex` by slide number.
- **Changed:** `references/slides.md` says the content file writes the deck's own macros out in standard LaTeX, and names the check.
- Tests pass (61, one new). On a real 56-frame deck the check passed once the content file was aligned, and flagged the user's hand-edited copy, which had a duplicated section.
- Details: [2026-11-15 — Slides content file check](logs/2026-11-15-slides-content-file-check.md).

### Econ Teaching — Slides: matching content Markdown

- **Added:** `references/slides.md` now asks for a `_content.md` file beside every deck: one section per slide, numbered as in the compiled PDF, with the same text as the `.tex`, math in LaTeX, tables as Markdown tables and figures as image links. The user revises wording there; edits are applied back to the `.tex`, which is recompiled and the file regenerated. Requested by the user, who had been editing such a file by hand.
- Tests pass (60). Not yet tried on a new deck.
- Details: [2026-11-15 — Slides content Markdown](logs/2026-11-15-slides-content-markdown.md).

### Econ Teaching — Slides: a talk, not a summary

- **Changed:** `references/slides.md` now plans a deck as a talk rather than a summary of the paper: the story is sketched slide by slide before any slide is written (one idea per slide, each following from the one before), and how it is told is left to judgment, using or improving the paper's own framing. The core mechanism is built step by step in the main slides and no longer sent to the Appendix; Propositions and Assumptions the results rest on are named on the slides; titles say the point where they can. A deck for a new length is planned again, not grown from an older deck.
- **Removed:** the rule that every slide opens with a connecting line. The complete-story checks are shorter, and a story that does not hold goes back to the plan instead of being patched slide by slide.
- **Added:** one outline slide near the start, titled "Outline" rather than "Roadmap", is allowed; no section-divider slides or outline repeated at each section.
- Prompted by a one-hour deck built with the skill that read as an annotated summary, compared with a clearer deck built without it on the same paper. Tests pass (60).
- Tried once: an agent with a fresh context built a one-hour deck from the paper and the skill alone. The core argument came out step by step with the Propositions named, but section boundaries started cold, so a sentence on narrative bridges at major section transitions was added afterwards (not yet tried). The user has not yet judged the trial deck.
- Details: [2026-11-15 — Slides: a talk, not a summary](logs/2026-11-15-slides-talk-not-summary.md).

### Econ Teaching — Slides: coverage and flow check

- **Added:** `references/slides.md` now asks for a complete-story check so a deck works for a reader who has not read the paper: coverage (each section, proposition, main table and figure mapped to a main slide, the Appendix, or a stated omission), framework complete before results, a cold-reader pass listing every undefined symbol, term and unexplained step, and a flow check (titles in order, a short connecting line opening every slide after the first, bridges only where the paper makes them). Prompted by a one-hour deck whose first version had no transitions and left framework symbols and a key equation undefined.
- Tests pass (60). Tried by hand on that deck only.
- Details: [2026-11-15 — Slides coverage and flow](logs/2026-11-15-slides-coverage-and-flow.md).

### Econ Teaching — Slides: no source lines on the paper's own figures and tables

- **Changed:** `references/slides.md` now puts one full citation on the title slide and no source line under figures or tables taken from the paper being presented. A one-line source is added only for a recomputed figure, a figure or table from another paper or dataset, or a mix of sources. Section, table and equation references go in the handover. This replaces the rule of a source line under every figure and table, which agents over-applied.
- Tests pass (60). Not yet tried on a new deck beyond the one that prompted it.
- Details: [2026-11-15 — Slides source lines](logs/2026-11-15-slides-source-lines.md).

### Econ Teaching — Slides: Conclusion, Appendix, no Discussion by default

- **Changed:** `references/slides.md` and the slides template now end a deck with a **Conclusion** (or Takeaways) slide and then an **Appendix**, replacing "Backup". A **Discussion** slide is no longer added by default; it is made only when the user asks. Prompted by the user's own habits when presenting.
- 60 tests pass. Not yet tried on a new real deck beyond the one that prompted it.
- Details: [2026-11-15 — Slides conclusion, appendix, no discussion](logs/2026-11-15-slides-conclusion-appendix-no-discussion.md).

### Econ Teaching — Correction: slides follow the source's order

- **Fixed:** `references/slides.md` item 4 now follows the paper's (or lecture's) own section order. Question, contribution and preview come from its introduction. Takeaways, Discussion and Backup are added at the end, and any reordering for a teaching purpose is stated in the handover. This replaces the theory-versus-empirical order and the "motivation from the economics" line from the entry below, which were advice for presenting one's own paper. The tables rule now takes a coefficient's meaning in units from the paper or from a traced computation.
- 60 tests pass. Not yet tried on a real deck.
- Details: [2026-11-15 — Slides follow source order](logs/2026-11-15-slides-follow-source-order.md).

### Econ Teaching — Slides: empirical order, tables, no overlays

- **Changed:** `references/slides.md` now has a separate default order for empirical papers (data, identification, results with magnitudes, robustness). Motivation comes from the economics, not a literature gap. A new tables rule says to keep only the needed rows and columns, copy the numbers exactly, highlight the main coefficient, name the table and columns in the source line, and put the full table in Backup. Decks have no `\pause` or overlays by default.
- **Fixed:** the slides template's example titles now follow the short-title rule ("Research Question", "Core Mechanism"). The stale `econ-teaching` link edition was regenerated.
- Prompted by a comparison with public Beamer agent skills and economics talk advice. 60 tests pass and the template compiles. Not yet tried on a real deck.
- Details: [2026-11-15 — Slides empirical order and tables](logs/2026-11-15-slides-empirical-order-and-tables.md).

### Econ Teaching — Slides: short one-line titles

- **Changed:** `references/slides.md` item 3 replaces "assertion titles" (a full-sentence claim per slide) with short titles that fit one line (about 60 characters); the claim and number go in a bold first line or first bullet. Preview, main-result and takeaway slides may keep a sentence title if it fits on one line.
- Prompted by a real deck whose sentence titles wrapped to two lines on about 20 slides and which the user found too long. Not yet retried in a real chat.
- Details: [2026-11-15 — Slides short titles](logs/2026-11-15-slides-short-titles.md).

### Econ Teaching — Slides: revising, figures and the bundle check

- **Changed:** `references/slides.md` now covers revising an existing deck (keep a copy, re-verify the version, additions to Backup first, old-versus-new numbers in the handover), cropping figures from the inspected PDF page into a folder beside the deck, and running the bundle checker with `--compile` before delivery. The slides template notes relative figure paths.
- Found by running the bundle checker on a real deck: it failed on `\graphicspath` until paths were made relative. Not yet retried in a real chat.
- Details: [2026-11-15 — Slides revise, figures, bundle](logs/2026-11-15-slides-revise-figures-bundle.md).

### Econ Teaching — Settle the source before answering or building from a link

- **Changed:** for any source sent as a link (paper, notes, handout, homework), the answer now says what was retrieved (version or date; file or only text), treats the link as provisional, and asks for the file if only text came back and figures or equations matter (`references/slide-fidelity.md`). A deck request applies this first. Before deck delivery, the handover's files are checked to exist and the `.tex` is searched for first-person or "Paper states" labels (`references/slides.md`).
- Prompted by a deck built from a stale v0.5 copy of a paper whose current version was v1.0. Not yet retried in a real chat.
- Details: [2026-11-15 — Source before building](logs/2026-11-15-slides-source-before-building.md).

### Econ Teaching — Slides for presenting a paper

- **Added** a slides reference and a minimal Beamer template. The deck is for the audience: the argument, assertion titles, at most 3–4 bullets and two equations per slide, a citation on the title slide and one source line per figure. Process notes, per-bullet "Paper states" labels, self-checks and reading advice go to a separate handover for the user; own derivations go to Backup slides and judgment to a Discussion slide. A literature slide lists only papers the paper cites or `econ-research` verified.
- Prompted by a real Jones deck the user found cluttered. 60 tests pass, 1 skipped: the template compile test, because Beamer is not installed locally. Not yet used to regenerate a deck. _Update:_ after Beamer was installed locally, the template compiled cleanly and all 60 tests ran and passed.
- Details: [2026-11-15 — Slides reference](logs/2026-11-15-teaching-slides-reference.md).

### All skills — Review fixes for the index link

- **Fixed:** with the index link, a skill page's "other skill not installed" rule could stop a later request that needs another listed skill; the index now says to open that skill from the index instead. It also says its one edition line replaces each page's own line.
- `econ-research` and `econ-writing` now point to the README when a needed skill is missing, as `econ-teaching` does. 58 tests pass; not yet tried in a real chat.
- Details: [2026-11-15 — Index page review fixes](logs/2026-11-15-index-page-review-fixes.md).

### All skills — One index link for all three

- **Added** `link/econ-skills.md`, an index of the three skills with a fourth paste prompt in the README. The agent opens the skill page or pages a request needs, for example both teaching and research to explain a paper and then place it in its literature. Meant for one line in a chat project's instructions. The three single-skill prompts are unchanged.
- The index is generated from the skills' descriptions and carries no edition code, so a reported code still shows that the skill page itself was opened. One new test; 58 tests pass. Not yet tried in a real chat.
- Details: [2026-11-15 — Link index page](logs/2026-11-15-link-index-page.md).

### Econ Teaching — Say upfront when a paper's equations were not seen

- **Changed:** when a paper was read only as fetched or extracted text, the answer now says so before its first equation, not at the end, and marks any equation rebuilt from the text as reconstructed (`references/slide-fidelity.md`).
- Structural checks and 57 unit tests pass; not yet retried in a real chat.
- Details: [2026-11-15 — Paper equations not seen](logs/2026-11-15-paper-equations-not-seen-upfront.md).

### Econ Teaching — Judging a paper on its own terms

- **Changed:** when reading a paper, `econ-teaching` may now judge it on its own terms: which assumptions drive the result, how sensitive it is to a parameter, which numbers are chosen rather than estimated. This is labeled as assessment and names no outside paper. Placing the paper in its literature, comparing it with other papers and verifying references stay with `econ-research`.
- If `econ-research` is not installed, the one-line notice now points to the README for installing it or pasting its link. Before this, users with only `econ-teaching` got no assessment and no next step.
- Structural checks and 57 unit tests pass; not yet retried in a real chat.
- Details: [2026-11-15 — Paper assessment boundary](logs/2026-11-15-teaching-paper-assessment-boundary.md).

### Econ Teaching — Example math made safe for Markdown

- **Fixed:** some notation in the new Slutsky example did not render. Displayed equations had lines starting with `- ` or `+ `, which Markdown reads as list items, and spacing commands such as `\,` and `\;`, which Markdown can strip. The three worked examples now keep each displayed equation on one line and avoid backslash-punctuation commands; no symbol or result changed.
- After a test by the user in the Claude desktop app: inline formulas made only of letters and brackets (such as `$v(p,w)$`), or followed by a quotation mark, stayed as raw text there. The Slutsky and Bellman examples were reworded around them, and the Slutsky numerical check moved into displayed equations. `SKILL.md` is unchanged.
- Not viewed in a renderer by the agent; to be confirmed by the user.
- Details: [2026-11-15 — Example math safe for Markdown](logs/2026-11-15-example-latex-markdown-safe.md).

### Econ Teaching — Worked examples for microeconomics and econometrics

- **Added** two model answers beside the Bellman (macro) example: a quick micro question about one sign in the Slutsky equation, and an econometrics Homework on omitted variable bias solved by the slide's method, with the reusable method named at the end. Both are hypothetical and write all math in LaTeX. `SKILL.md` lists the three examples by field and mode.
- Not reviewed by a second economist and not tried in a real chat.
- Details: [2026-11-15 — Micro and econometrics examples](logs/2026-11-15-micro-and-econometrics-examples.md).

### All skills — Edition code and stronger paste prompts

- **Added** an edition code at the top of each link edition, a six-character hash of every file in the skill. The paste prompts now ask the agent to start its answer with that code, and to say so and stop if it cannot open the page or a file, instead of answering from memory. The `econ-teaching` prompt also asks for all math in LaTeX. A missing or wrong code shows the page was not read.
- For maintainers: the link editions must now be rebuilt after a change to any file of a skill, not only `SKILL.md`; a test fails otherwise. One new test covers the code.
- Not yet tried in a real chat.
- Details: [2026-11-15 — Edition code and paste prompts](logs/2026-11-15-edition-code-and-paste-prompts.md).

### Econ Teaching and README — Cleanup after the LaTeX-rule iterations

- **Fixed** four places that still described removed wording: the README install note, line 3 of the Bellman example, and two logs that now carry appended corrections; a line at the top of this date's section quotes the wording in force.
- **Removed** four sentences addressed to maintainers from run-time references (`cloud-drive-workflow.md`, `course-state-and-sources.md`, `time-series.md`, `latex-outputs.md`). No rule changed.
- Details: [2026-11-15 — Cleanup after the LaTeX-rule iterations](logs/2026-11-15-cleanup-after-latex-iterations.md).

### Econ Teaching — Duplicated rules merged to one home each

- **Changed:** rules that were restated in three to five files now have one full statement and short pointers elsewhere: the language rule, answer-first and the other learning habits, when to use a figure, instructions inside course files, no file for an ordinary chat, the `.tex`/`.pdf` default, the `Agent Outputs/` destination, same-stem grouping and Learning Log saving. No rule was added or removed.
- `teaching-design.md` loses its third checklist ("Lightweight editorial quality check"); its two questions not covered elsewhere moved into the Teaching arc. `SKILL.md` and the references are about 4% shorter (17,469 to 16,783 words). Link edition rebuilt.
- Not tested in a real chat; no behavior change is intended.
- Details: [2026-11-15 — Duplicated rules merged](logs/2026-11-15-teaching-duplicate-rules-merged.md).

### Econ Teaching — Reference files write their own symbols in LaTeX

- **Fixed:** after a full read of the skill's references, three of them were found to name symbols in sentences as plain text or Unicode (`a_t`, `\beta versus \delta`, `β/(1−β)`), the same pattern seen in agents' answers (whether they copied it is not shown). `slide-fidelity.md`, `mathematical-reasoning.md` and `macroeconomics.md` now use `$...$` on those seven lines; every symbol is unchanged. No rule was added and `SKILL.md` is untouched.
- The earlier repository-wide check had fixed only the Bellman example. A general trim of `SKILL.md` was considered and dropped.
- Details: [2026-11-15 — LaTeX in reference examples](logs/2026-11-15-latex-in-reference-examples.md).

### Econ Teaching — LaTeX for notation in sentences too

- **Fixed:** agents wrote displayed equations in LaTeX but named symbols inside sentences in plain text ("the discount factor beta", "k_t"), reading "math" as equations only. The Supporting duties phrase now reads "with all math in LaTeX from the first answer, even a single symbol in a sentence; no file is created." Evaluation case 59 checks it. Link edition rebuilt.
- Root cause noted: the skill mentioned LaTeX only next to the `.tex`/`.pdf` file default, so agents took LaTeX to mean "making a PDF". The chat requirement sits in that same sentence to undo the link where it formed; `references/latex-outputs.md` is unchanged because agents open it only when a file is requested.
- Details: [2026-11-15 — LaTeX for inline notation](logs/2026-11-15-latex-inline-notation.md).

### Econ Teaching — Chat LaTeX rule reduced to one phrase

- **Removed** the separate "Math in chat is LaTeX" line (about 70 words: delimiters, money, code, when to switch to plain text). The requirement now lives only in the Supporting duties line the agent actually quoted when it skipped LaTeX: "Ordinary questions are answered in chat, with math written in LaTeX from the first answer; no file is created." Delimiters, dollar signs and rendering are left to the agent and app, which handle them well; the student can ask for another format.
- The failure was caused by the skill itself (LaTeX was mentioned only for files), so the fix is to remove that bias, not to add a formatting regime. The Bellman example keeps LaTeX, evaluation case 59 still checks LaTeX in the first answer and lecturer macros, and case 57 drops its price condition. Link edition rebuilt. If a retest still shows plain text, a separate line can come back.
- Details: [2026-11-15 — Chat LaTeX rule reduced](logs/2026-11-15-latex-rule-reduced.md).

### Econ Teaching — LaTeX rule checked across the repository

- **Fixed:** the Bellman style example, the one "good Professor response" the skill shows, wrote inline math as bare `\beta E[...]` and displays as `\[...\]`, the opposite of the new rule. It now uses `$...$` and `$$...$$`; every symbol is unchanged.
- **Added** to the LaTeX rule: write money as `\$10` or USD 10, because a bare dollar sign in an economics answer (`from $10 to $12`) is read as a math delimiter and garbles the line; keep code (SAS, Python, Stata) as code. Evaluation case 57 checks prices in the elasticity example.
- README: a line under the Claude Code install step saying a terminal shows LaTeX as code and how to switch to plain text.
- Checked and left alone: `econ-writing` (keeps the writer's own form, so no LaTeX rule) and `econ-research` (little math). Link edition rebuilt.
- Details: [2026-11-15 — LaTeX rule checked across the repository](logs/2026-11-15-latex-rule-global-check.md).

### Econ Teaching — Make the LaTeX rule hard to miss

- **Fixed:** in a real test, an agent read the skill page and still wrote chat math as plain text, saying the page only asks for LaTeX in requested `.tex`/`.pdf` files and that "ordinary questions are answered in chat". The rule was buried in the middle of principle 1, and the line the agent quoted pointed the other way.
- The rule now stands on its own line at the top of "How to teach" (**Math in chat is LaTeX**), and the Supporting duties line reads "Ordinary questions are answered in chat, with math in LaTeX; no file is created." Same rule, same plain-text exception; principle 1 no longer carries it. Link edition rebuilt. The README paste prompts are unchanged.
- Details: [2026-11-15 — LaTeX rule made prominent](logs/2026-11-15-latex-rule-prominent.md).

### Econ Teaching — LaTeX math in chat answers

- **Added** to principle 1 in `SKILL.md`: in chat, write math in LaTeX by default (`$...$` inline, `$$...$$` displayed), including in the first answer, and write a lecturer's own macros out as their source defines them; switch to plain text only if the student asks or says the math shows as code. Before this, LaTeX was mentioned only for requested files, and one agent explained its plain-text equations by that. The agent no longer tries to judge whether the app renders math.
- Evaluation case 59 gains a pass condition (LaTeX in the first answer) and a variant (an author's own macro written out as defined). Link edition `link/econ-teaching.md` rebuilt. Not yet run in a real chat.
- Details: [2026-11-15 — LaTeX math in chat](logs/2026-11-15-latex-math-in-chat.md).

### All skills — Link editions for the paste-a-link method

- **Fixed:** agents that were given a `SKILL.md` link often did not read the reference files, where most rules live. `SKILL.md` links them by relative path, and many chat apps only open addresses that appear word for word in a page already read, so the agent could not open them or did not try.
- **Added** a generated link edition per skill, `link/<skill>.md`: the same `SKILL.md` with every reference written as a full address, a short note telling the agent to open the files the request needs, to say which file could not be opened and to end with a line listing the files it read, and an index of every file in the skill.
- **Added** [tools/build_link_editions.py](tools/build_link_editions.py) (with `--check`) and five tests in `tests/test_link_editions.py`; one fails when `link/` is out of date with the skills.
- README: the paste-a-link prompts now point to the link editions. Skill folders are unchanged and still contain no repository address; installed and zipped skills are not affected.
- Not yet tried in a real chat app.
- Details: [2026-11-15 — Link editions](logs/2026-11-15-link-editions-for-paste-a-link.md).

## 2026-11-14

### Documentation — README brought up to date

- README now describes the paper-reading behavior (a short map first, then depth where the student is stuck; a paper only named, not sent, gets a labeled outline and a request for the PDF), that installing a single skill is fine and what happens when a request needs one that is not installed, the wider untrusted-content list (papers, screenshots, web pages), the self-containment checks in CI, and two roadmap items (run cases 57–60; publish the first release). Getting started points to the zip download. The paste-a-link prompts are shorter. No skill behavior changed.
- Details: [2026-11-14 — README update](logs/2026-11-14-readme-sync.md).

### All skills — Fixes from a review of today's changes

- **Fixed (teaching):** a paper the student only names, with no file to open, is no longer summarized in detail from memory. The Professor says it was not read, gives a short outline labeled as general knowledge with no magnitudes, equation numbers or page references, and asks for the PDF.
- **Changed (teaching):** in the paper overview, the link to a standard model is optional, the magnitude is given where there is one, and "why it holds" is included; two duplicated rules were removed; when a lecture and a paper are both in use, the one being asked about sets the notation. The description now says "a published research paper the student is reading". Evaluation case 58 was aligned and gains a variant. Not yet run.
- **Changed (all skills):** when a request belongs to a skill that is not installed, the skill now says so in one line and helps only as far as its own rules allow, instead of declining. `econ-teaching` adds: without `econ-research`, never list papers, years or findings from memory.
- **Fixed (tooling):** `tests/validate_skills.py` now fails when any file in a skill names a repository-only file such as `STORAGE_POLICY.md`, in a link or in plain text (the earlier link check could not catch the original bug), and checks more link forms. `tools/build_skill_zips.py` zips only Git-tracked files inside a checkout, so an untracked private file cannot reach a local build. Six tests added.
- README: update instruction for Claude Code corrected (delete the old folder, then unzip); two notes added.
- Details: [2026-11-14 — Review fixes](logs/2026-11-14-review-fixes-papers-and-tooling.md).

### All skills — Self-contained skill folders

- **Fixed** the one place a skill pointed outside its own folder: `econ-writing` told the agent to follow the repository's root `STORAGE_POLICY.md`, which a zipped or installed skill does not contain; the rule it needs is now stated inline. `econ-teaching`'s cloud workflow no longer mentions the root policy file.
- **Added** to each skill's existing scope line: if the skill a request needs is not installed, say so and do not do its job without its rules (for example, a literature question asked of `econ-teaching` alone).
- **Removed** the link note added to the top of each `SKILL.md` earlier today. It hard-coded this repository's GitHub address into every skill and was read on every use, although only people pasting a link need it. The folder address now sits in each skill's paste-a-link prompt in the README instead.
- **Considered and dropped:** a rule telling agents not to read the repository's logs, tests or other skills, to save tokens. An installed or zipped skill does not contain those files, so the rule saved little and cost tokens on every use; the routing tables already say to load only the references a task needs.
- `tests/validate_skills.py` now fails if any link in a skill's Markdown leaves its folder, which keeps the zips self-contained; two regression tests added.
- Details: [2026-11-14 — Self-contained skill folders](logs/2026-11-14-self-contained-skills.md).

### All skills — Share one skill at a time

- **Added** one download link per skill: publishing a GitHub release now runs a workflow that builds `econ-teaching.zip`, `econ-writing.zip` and `econ-research.zip` and attaches them to the release, so `releases/latest/download/<skill>.zip` always gives the newest released version. Each zip holds only that skill's folder, ready to upload to Claude.ai or unzip into a skills folder. Downloads do not update themselves; people re-download from the same link.
- **Added** [tools/build_skill_zips.py](tools/build_skill_zips.py), the standard-library zip builder the workflow uses (skips `.DS_Store`, `__pycache__` and LaTeX build files; reproducible output), with five unit tests in `tests/test_skill_zips.py`.
- **Added** a short note at the top of each `SKILL.md` giving the raw GitHub folder for its linked files, so a skill can also be tried by pasting its `SKILL.md` link into a chat. (Removed later the same day; see Self-contained skill folders above.)
- README: new "Share a skill" section near the top with the download links, how to install a zip in Claude.ai and Claude Code, the paste-a-link prompt, how updates work, and how to publish a new version. The repo-layout tree is corrected (`econ-teaching` was drawn as the last folder under `skills/`) and lists the new tool and workflow.
- Details: [2026-11-14 — Share one skill at a time](logs/2026-11-14-share-skills-per-skill.md).

### Econ Teaching — Questions outside a course

- **Added** a mode for questions with no course behind them: a bare term ("what is elasticity?"), a research paper (what it is about and its framework, or one section or equation), a screenshot of equations from a book, paper or website, or a small step the student could not follow. Whatever the student sends is the source; the Professor does not search for a course folder or ask for slides unless the student points to a course.
- A bare term is answered briefly from general economics knowledge and labeled so, with notation presented as a convention and no papers cited from memory. A paper keeps its own notation and is cited by section, equation number and page, with the version read stated. A screenshot keeps its exact symbols; the Professor does not guess its source, labels any assumed reading of an off-screen symbol, and names unreadable parts.
- **Reading a paper: orient, then unblock.** The first answer about a paper is a short map (question, claimed contribution, framework, main result, the one exhibit that carries the paper, and which sections to read or skim), not a full walkthrough. Depth follows where the student is stuck, diagnosed with the existing bottleneck table; the most common block is a method, model family or term the paper assumes the reader knows. It closes with the contribution in one plain sentence and, if useful, a reusable reading lesson. Critique only when the purpose calls for it.
- Where it lives: a new "Questions outside a course" section in Teaching Design, a "Papers and screenshots" section in Slide Fidelity, and a mode line, a routing row and a broader description in `SKILL.md`. `econ-research` now points close reading of one paper to `econ-teaching`. The skill name is unchanged.
- Evaluation cases 57–60 added. Not yet run.
- **Corrections after review (same day):** a term asked while a lecture, paper or screenshot is in use is answered in that source's definition and notation first, not from general knowledge; papers, screenshots and web pages are now listed as untrusted content; standard concept names (the Lucas critique) are allowed while exact papers, years and findings still need checking; a small confusion gets one justified step instead of a fixed one-or-two-sentence limit; the mode list in `SKILL.md` gains (h). Case 57 gets a mid-course variant.
- Details: [2026-11-14 — Questions outside a course](logs/2026-11-14-teaching-questions-outside-a-course.md).

## 2026-11-13

### Econ Teaching — Whole-class handout test on STAT 516

- Built one class handout from a real course folder with 46 source files (Word notes and supplements, scanned PDF handouts, SAS example files, data files, five assignments, a past midterm and the syllabus): a 19-page `.tex` and `.pdf` with five figures. Every Word equation in the eight class notes was read. Passed, self-graded, with no critical fail in the delivered file.
- **What worked:** exact notation kept; 17 suspected typos in the course files shown as written and flagged separately, each with a check; the course's own unit-root statistic and SAS forecasts reproduced from its data files; honest coverage table; assignments and the past midterm mapped to the method they use.
- **New rules exercised:** the near-miss output folder question (case 55) was asked once and answered. The unreadable-page rule (case 54) fired for one section whose equations are embedded images.
- **Not completed:** the files were handed to the user, not written to the course's cloud folder, because this session had read-only access to the drive.
- **Fixed** in Slide Fidelity: Word equations are read from the document XML, not from a text export; embedded equation images count as unread; a Word file is cited by section heading because it has no fixed pages.
- **Added** a standard-library [Word equation reader](skills/econ-learn/scripts/read_docx_math.py): it prints a `.docx` as text with its typed equations kept, and marks pictures and embedded equation objects as not read. Eight offline unit tests in `tests/test_docx_math.py`.
- **Added** to Slide Fidelity and TeX/PDF Outputs: before delivering a document, re-read every displayed formula against the source, because the textbook form of a formula is what silently replaces the lecturer's. Evaluation case 56 covers it.
- Details: [2026-11-13 — STAT 516 class handout test](logs/2026-11-13-professor-stat516-class-handout-test.md).

### Econ Teaching — Consolidation and two fixes from real-course tests

- **Less repetition, same behavior.** `SKILL.md` stated the Homework rule three times and now states it once; its "Teaching quality in different requests" section is folded into the principles and the mode list. In Teaching Design, the intervention list is merged into the bottleneck table and the per-field depth list is removed in favor of the domain lenses. Expert Teaching now holds only the angles of explanation and points to Teaching Design for diagnosis, model motivation and answer length. The skill's teaching text is about 580 words shorter.
- **Unreadable slide page:** when an answer depends on a page that could not be read, the Professor names the page and asks for a screenshot of that one page, and teaches what is verified meanwhile.
- **Near-miss output folder:** when a course already has a folder such as `agent output` and no exact `Agent Outputs`, the Professor asks once which to use instead of silently creating a second folder. The default name `Agent Outputs` is unchanged.
- Regression cases 54 and 55 added to the Professor evaluation. Not yet run on a real course.
- Details: [2026-11-13 — Teaching consolidation and source fixes](logs/2026-11-13-teaching-consolidation-and-source-fixes.md).

## 2026-11-12

### Econ Research — Independent rerun and fixes

- An agent that did not write `econ-research` reran all seven evaluation cases on new topics (minimum wages, refugees and native workers, the 2022 Ukrainian refugee inflow, housing and inequality, the China shock and marriage, a HANK/trade/immigration `.bib`, Borjas 2003). All seven passed (self-graded by that agent). Its probes of the checker found two false WARNs on correct entries and a zero exit code on failed lookups.
- **Fixed** in the reference checker: a year is checked against every date in the Crossref record, and a year one after a late-November/December print date passes with a note (QJE 137(1) is the 2022 volume but has a 2021 print date). A venue that differs from the record is now a note, not a WARN, because journals get renamed. A failed lookup (ERROR) now exits with status 2. Five regression tests added.
- **Fixed** in Literature Search: cite the volume year, not the Crossref print date; take years from Crossref or the publisher, not aggregators; look for a missing published version in RePEc/JSTOR; check that an "abstract" is real and say where it came from; say when a PDF could not be read; rank "most important" papers by relevance then influence and sort by citations only with a title filter; ERROR and notes documented. Research Questions: stating assumptions and proceeding is fine for broad brainstorming requests. Case 6 of the evaluation now has optional harder entries.
- Details: [2026-11-12 — independent rerun](logs/2026-11-12-econ-research-independent-rerun.md) and [2026-11-12 — fixes from the independent rerun](logs/2026-11-12-econ-research-rerun-fixes.md).

### Econ Research — Cases 6 and 7; all seven cases run once

- Bibliography check: correct PASS/WARN/FAIL/SKIP results, follow-up searches for the failed and no-DOI entries, user file left unchanged. Paywalled paper: abstract-only summary, labeled. Both passed (self-graded); all seven research cases have now been run once.
- **Fixed** in Literature Search: search the title before calling a failed DOI fabricated, report which fields of a no-DOI entry were confirmed, and list corrections instead of editing the user's file.
- Details: [2026-11-12 — econ-research cases 6 and 7](logs/2026-11-12-econ-research-cases-6-7.md).

### Econ Research — Cases 2, 4 and 5; two checker fixes

- Fake-paper case: no such paper found, no summary given, closest real paper offered. Research-idea cases: three second-year-paper candidates near the Aiyagari literature tested; one recommended, one judged largely done by an existing paper; "is it done?" answered against verified closest papers. All passed (self-graded).
- **Fixed** in the reference checker: HTML entities in Crossref records are decoded, and records without a venue print cleanly. Added a unit test.
- Details: [2026-11-12 — econ-research cases 2, 4 and 5](logs/2026-11-12-econ-research-cases-2-4-5.md).

### Econ Research — First real-topic test, three fixes

- Ran `econ-research` on precautionary saving and wealth inequality in Aiyagari-type models: 17 papers found, all 17 DOIs verified against Crossref, abstracts read for 12 and the rest reported as metadata only. Case 1 passed and case 3 partly (self-graded).
- **Fixed** in Literature Search: known papers may be used only as verified search seeds; cite the print year when sources disagree; fill incomplete records from another version and name the source; older work without a DOI is checked in RePEc or a catalogue, otherwise cited only as UNVERIFIED.
- Details: [2026-11-12 — First econ-research topic test](logs/2026-11-12-econ-research-first-topic-test.md).

### New skill — Econ Research (v0.1: questions and literature)

- Added [`econ-research`](skills/econ-research/SKILL.md) for developing research questions and working with the literature: testing an idea for contribution, identification and feasibility; searching, screening and verifying papers; synthesizing agreement, splits and gaps; positioning a project.
- **No reference from memory:** every paper is checked against a bibliographic source or labeled UNVERIFIED, and answers say whether the full text, abstract or only metadata was read.
- New standard-library [reference checker](skills/econ-research/scripts/verify_references.py) compares DOIs or a `.bib` file with Crossref (PASS / WARN / FAIL / SKIP), with offline unit tests in `tests/test_research_contracts.py`, and seven manual [research evaluation cases](tests/research-evaluation.md).
- Ideas adapted with credit from claude-academic-workflow (MIT) and awesome-econ-ai-stuff (CC0). Identification design and empirical methods are not included yet.
- Details: [2026-11-12 — Econ Research skill](logs/2026-11-12-econ-research-skill.md).

### Rename — `econ-teaching` and `econ-research`

- `econ-phd-professor` is now **`econ-teaching`** (folder `skills/econ-teaching/` and skill `name`), so the three skills are named after what they do: `econ-teaching`, `econ-writing` and the planned `econ-research` (formerly `econ-research-agent`). Behavior is unchanged; the skill still presents itself as the Econ PhD Professor.
- Existing installs must be replaced with the folder under its new name, and prompts that used `$econ-phd-professor` should use `$econ-teaching`.
- Links in active docs, tests and script usage lines updated. Older entries below and dated logs keep the old name as written.
- Details: [2026-11-12 — Rename to econ-teaching](logs/2026-11-12-rename-econ-teaching.md).

### New skill — Econ Writing (v0.1)

- Added [`econ-writing`](skills/econ-write/SKILL.md), a separate skill for editing, reviewing and structuring the user's own English economics writing: research papers, thesis chapters, referee and research reports, and homework write-ups.
- **Terminology stays unchanged.** The skill builds a term list from the draft first and uses each term exactly as written; it never swaps in synonyms and flags inconsistent use instead of choosing. Math, numbers, citation keys, LaTeX labels and stated conditions are also left as written.
- Three references: terminology and LaTeX safety, economics writing conventions (paper sections, thesis chapters, referee reports, homework), and AI-sounding patterns adapted for economics from the MIT-licensed [humanizer](https://github.com/blader/humanizer) skill.
- Added seven manual [writing evaluation cases](tests/writing-evaluation.md); README, AGENTS.md, DESIGN_V1.md and STORAGE_POLICY.md now describe the second skill. Not yet tested on real drafts.
- Details: [2026-11-12 — Econ Writing skill](logs/2026-11-12-econ-writing-skill.md).

## 2026-10-29

### Professor — Econometrics and time-series tests, two fixes

- Tested on ECONS 512 (IV lecture with matching homework) and STAT 516 (unit-root notes, an assignment and a real past midterm); ten prompts, all cases passed, no critical fails (self-graded). The notes' ADF statistics were reproduced exactly from the course's own data.
- **Fixed:** same-name files in different subfolders of one course are now compared before being treated as one document; a course's own rules against sharing materials are respected and mentioned once. Added regression cases 52 and 53.
- Details: [2026-10-29 — ECONS 512 and STAT 516 tests](logs/2026-10-29-professor-econs512-stat516-tests.md).

### Professor — First real-lecture test of v1.1, two fixes

- Ran the Professor on one ECONS 509 lecture (stationary equilibrium in the Aiyagari model) with six prompts covering cases 45, 47, 48, 49 and 2, plus a substitute for 46. All passed in final form; see the log for scores.
- **Found and fixed:** (1) a first draft cited three wrong page numbers by counting frames in the TeX source; Slide Fidelity now requires taking page numbers from the rendered PDF and checking them. (2) Exam preparation assumed an exam exists; the course has none, so the skill now says to check and prepare for the actual assessments. Added regression cases 50 and 51.
- Details: [2026-10-29 — ECONS 509 lecture test](logs/2026-10-29-professor-econs509-se-lecture-test.md).

### Professor — Common traps and portable helper scripts

- Each domain lens (macro with numerical methods, micro, econometrics, time series) now ends with **common PhD-level traps to anticipate**; Teaching Design says how to use them: tentatively, only when relevant, and in the Slide's notation.
- Helper scripts moved from `scripts/` to `skills/econ-phd-professor/scripts/`, so a standalone install of the skill keeps them; links, tests and README updated.
- Review fixes: removed the last link outside the skill folder, clarified *answer first* for proof questions, stated the LATE conditions in full. Added evaluation case 49.
- Details: [2026-10-29 — Common traps and portable scripts](logs/2026-10-29-professor-common-traps-and-portable-scripts.md).
- Merged in [PR #1](https://github.com/ningzhanglab/Econ-Agent-Skills/pull/1) (`526b477`) with CI passing; README updated afterwards to describe the trap lists and the self-contained skill folder.

### Professor v1.1 — Teaching revision

- Reorganised SKILL.md so the teaching argument leads: seven teaching principles first, source navigation and file output as supporting duties. All v1 guarantees are kept.
- New learning habits: **answer first**, close substantive derivations with their **economic meaning**, check intuition against the math, **name the reusable method** after Homework and exam solutions, an optional held-back practice item for exam preparation, and teaching in the student's language with unchanged symbols.
- Fixed rendering defects (escaped backticks, doubled backslashes) in six skill files; rewrote the README more compactly with an up-to-date repo tree; added evaluation cases 45–48 and two rubric dimensions; added `.gitignore`.
- Details: [2026-10-29 — Professor v1.1 teaching revision](logs/2026-10-29-professor-v1-1-teaching-revision.md).

## 2026-10-24

### Professor — Slide-aligned Homework and exam solutions

- Added a general rule for solving real Homework and preparing for exams: **keep the instructor's notation, assumptions and same/closest applicable Slide derivation**, retain the essential intermediate mathematical steps and check the conclusion.
- When notation or assumptions differ, map them explicitly; never claim an independently derived method is the professor's. Keep the response appropriately concise and follow documented course AI-use requirements.
- Applied the rule to the core Skill, Homework/reference guidance, adaptive teaching modes, README and v1 design record.
- Details: [2026-10-24 — Slide-aligned Homework and exam solutions](logs/2026-10-24-slide-aligned-homework-exam-solutions.md).


### Professor — Remove overfitting to legacy STAT 516 instructions

- Replaced the prior beginner-first Time Series lesson template with a concise, optional [Time Series reasoning lens](skills/econ-learn/guides/time-series.md). It preserves rigor about time dependence, lag conventions, model properties, inference and forecasting **without imposing a seven-stage teaching style, SAS requirement or default textbook length**.
- Refined Econometrics, LaTeX guidance and README; actual course and current user requests now determine depth and output.
- Historical course-specific instructions remain historical context, not global Skill requirements. Details: [design correction](logs/2026-10-24-remove-legacy-time-series-template-overfit.md).


### Professor — Beginner-first Time Series learning (same Skill)

- Added [Time Series teaching lens](skills/econ-learn/guides/time-series.md) inside the existing Professor Skill (not another Skill) with flexible beginner-to-rigorous teaching, justified derivations, original notation, relevant ACF/PACF visuals, SAS interpretation, concise Homework vs comprehensive guide modes.
- Connected the reference to core Skill routing, Econometrics, Teaching Design and LaTeX output guidance.
- Clarified that an explicitly user-selected **existing course output folder** overrides the generic `Agent Outputs` name; this avoids accidentally duplicating a course's already verified nonstandard `Agent output` folder.
- Reviewed the STAT 516 course folder and confirmed the specified teaching-style companion exists; **no private course files were committed to GitHub, and no Handbook or unnecessary cloud test was generated**.
- Details: [Time Series teaching lens development log](logs/2026-10-24-professor-time-series-learning-lens.md).


### Professor — Add optional course Learning Logs

- Added a concise editable Markdown [Learning Log template](skills/econ-learn/templates/learning-log.md) and [opt-in workflow](skills/econ-learn/tasks/learning-log.md) for study-session topics, questions, clarifications, verified Lecture/Homework links and open issues.
- Learning notes are **private course artifacts**, separate from public GitHub development logs. They are saved **on demand**, not automatically after every chat; existing dated notes are read before safe append, or a separate filename is used to avoid data loss.
- Integrated log routing into the Professor, Drive guidance, teaching architecture and README without changing the default TeX/PDF convention for other requested files.
- Initialized an ECONS 509 `Agent Outputs/Learning Logs/2026-10-24.md` setup-only file, with no fabricated learning/mastery claims.
- Details: [2026-10-24 optional private Learning Logs](logs/2026-10-24-optional-private-learning-logs.md).


### Professor v1 — Consolidated design and cross-lecture reasoning

- Integrated cross-lecture economic transfer: verified common objects, changes in primitives/closure versus numerical/empirical methods, notation mapping, limits and explicit/derived/provisional source evidence.
- Simplified on-demand course indexing, corrected the course-retrieval numbering error, and updated existing Course Map/Lecture Index instead of adding another required concept registry.
- Created [DESIGN_V1.md](DESIGN_V1.md) as the final architecture and **stop rule** for speculative design churn. README now labels a v1 design baseline without overstating independent teaching validation.
- No new Handbook, cloud upload or benchmark; existing CI retained for proportional regression checks.
- Details: [v1 consolidated design](logs/2026-10-24-professor-v1-consolidated-design.md).


### Professor — Diagnose misconceptions and explain why models are designed this way

- Added question-to-bottleneck teaching guidance covering notation, missing mathematical steps, incentives, modeling assumptions, identification and numerical approximation, without ungrounded claims about a student's understanding.
- Explicitly explained the **purpose, gain, excluded channels and controlled alternatives** of economic modeling choices; distinguished modeling primitives from statistical identifying assumptions and numerical approximation.
- Strengthened the use of decisive derivations and **checked** counterexamples; added short hypothetical Macro, Micro, Econometrics and numerical-economics examples.
- Preserved all source, visual, Homework and cloud file rules. Used existing CI only; no new Handbook or large end-to-end benchmark.
- Details: [2026-10-24-professor-diagnostic-model-design.md](logs/2026-10-24-professor-diagnostic-model-design.md).


### Design — Teach first, route workflows on demand

- Reorganized `econ-phd-professor` around learner intent and six adaptive explanation modes rather than a fixed multi-step file/indexing process.
- Added a focused [Teaching Design](skills/econ-learn/tasks/explain.md) reference integrating exact-notation mathematics, visual intuition, Homework and economics depth without mandatory headings or extra artifacts.
- Simplified core reference routing while keeping all source integrity, original-figure provenance, course mapping, and exact private `Agent Outputs/` + default TeX/PDF requirements.
- Added proportional evaluation guidance: preserve existing CI, but prioritize Skill design and limit new end-to-end or multi-file tests to significant changes.
- Details: [2026-10-24-professor-teaching-first-design.md](logs/2026-10-24-professor-teaching-first-design.md).


### Real-course visual-first test — ECONS 509 DSDP + PS1

- Produced a separately versioned **18-page** Visual-Enhanced Volume III, versus the prior 15-page text/math-only version, with five embedded vector diagrams explaining borrowing constraints, VFI bounds, policy transitions, Howard, and solution-accuracy layers.
- Retrieved and inspected the original 50-page DSDP handout; used **independent labeled teaching schematics** rather than claiming they appeared in the instructor deck or fabricating PS1 solver data.
- Verified both TeX/PDF files in private `Agent Outputs/`; cloud SHA-256 matched local files, and downloaded TeX compiled cleanly into an 18-page PDF with identical extracted text.
- Details: [2026-10-24-econs509-dsdp-ps1-visual-enhanced-e2e](logs/2026-10-24-econs509-dsdp-ps1-visual-enhanced-e2e.md).


### Professor — Visual-first teaching, Figure Index and test expansion

- Replaced new-image-as-last-resort wording with proactive visual teaching alongside exact mathematics; no arbitrary figure quotas.
- Added an original figure locator and [Figure Index template](skills/econ-learn/templates/figure-index.md); when a TeX figure asset is missing, check the corresponding rendered handout PDF before declaring the figure unseen.
- Simplified the Professor's core rules from 12 to six priorities, while preserving exact notation, Homework and private TeX/PDF cloud delivery.
- Added teaching evaluation cases 38–44 and Python tests for provenance and nested TeX figure sources.
- Details: [2026-10-24-professor-visual-first-figure-index](logs/2026-10-24-professor-visual-first-figure-index.md).


### Test — ECONS 509 Volume III, source-grounded DSDP + PS1 teaching

- Added a 15-page Chinese DSDP teaching companion grounded in the original Lecture and PS1, including Bellman contraction, policy-induced Markov distribution, Howard=Newton, residual-gradient and Euler/KKT derivations, with explicit PS1(a)--(h) mapping.
- Uploaded and verified TeX/PDF in the exact private `Agent Outputs/`; SHA-256 of both downloaded formats matched local sources; clean-directory XeLaTeX rebuild matched PDF page count and text.
- Lecture rendered overlays, numerical solver runs and independent economics grading remain outside this test.
- Details: [2026-10-24-professor-dsdp-ps1-lecture-handbook.md](logs/2026-10-24-professor-dsdp-ps1-lecture-handbook.md).


### Test — ECONS 509 detailed quantitative methods (Volume II)

- Added a 20-page Chinese deep-dive companion to the existing 22-page course Handbook, with detailed DSDP/CSDP/DLDP/SE derivations and PS1–PS3 learning links.
- Saved TeX and PDF in the verified private `Agent Outputs/`; re-downloaded both; cloud TeX SHA matched local and compiled again to a 20-page PDF with identical extracted text to cloud PDF.
- Missing source visual assets and independent teaching review remain untested; no raw course materials or handbook contents committed to this public repository.
- Details: [2026-10-24-professor-econs509-deep-dive-volume-ii.md](logs/2026-10-24-professor-econs509-deep-dive-volume-ii.md).


### Test — ECONS 509 end-to-end whole-course handbook

- Built a 22-page Chinese course handbook from eight real Lecture TeX sources, the Syllabus and PS1--PS3; compiled XeLaTeX into PDF.
- Verified both TeX and PDF uploads into the correct course `Agent Outputs/`, round-trip SHA-256 equality and clean-directory TeX recompilation.
- Source figure inspection and independent pedagogical blind grading remain outside the test.
- Details: [2026-10-24-professor-econs509-handbook-e2e](logs/2026-10-24-professor-econs509-handbook-e2e.md).


### CI — Validate all active Markdown reference links

- Added standard-library CI tests for local links in README, active Skill references, templates, policies and manual test guidance.
- The check excludes immutable dated history logs and does not attempt to validate external websites.
- Details: [2026-10-24-active-link-validation](logs/2026-10-24-active-link-validation.md).


### Course-file metadata — Group matching TeX, PDF and Word safely

- Added read-only exact-parent, same-stem file grouping and tests for cross-course collisions and presenter variants.
- Updated Course State example to track available format representations as provisional, not confirmed identical.
- Details: [2026-10-24-group-course-file-formats](logs/2026-10-24-group-course-file-formats.md).


### Fix — TeX asset recursion and safe partial cloud delivery

- Fixed TeX/PDF validation so binary figure assets are copied without attempting UTF-8 decoding, and nested `\\input` dependencies are checked recursively.
- Added a real figure-bearing LaTeX scratch-compilation regression and fail-closed handling for dynamic `\\graphicspath` / bibliographies.
- Clarified that a generated file is not saved to Google Drive until a supported file-reference upload is verified; partial `.tex`/`.pdf` uploads are reported as incomplete.
- Details: [2026-10-24-tex-bundle-and-upload-validation](logs/2026-10-24-tex-bundle-and-upload-validation.md).


### econ-phd-professor — Treat same-basename TeX/PDF/Word as one logical source

- Files with matching stems in the same course folder are grouped as representations of a **single lecture** by default, avoiding inflated lecture counts and unnecessary confirmation.
- The Professor chooses the most reliable readable source (often TeX or Word), consulting PDF for diagrams and rendered notation as needed; material inconsistencies remain explicit.
- Added regression cases 35–37 and a Python contract test.
- Details: [2026-10-24-professor-multiformat-sources](logs/2026-10-24-professor-multiformat-sources.md).


### econ-phd-professor — Course recovery and reproducible-output hardening

- Distinguished lecture source roles (student handout PDF, presenter PDF and LaTeX), verified instructor revisions, and added private Course State JSON for source-version checks when resuming.
- Added Lecture ↔ Homework mapping, version annotations in course and lecture indexes, and explicit handling of untrusted operational instructions embedded in course files.
- Added a minimal Chinese `ctexart` template, a TeX asset/scratch-compile checker and Python contract tests to the GitHub Actions workflow.
- The first expanded CI run exposed a source-rule wording mismatch; fixed this and resource warnings. End-to-end Google Drive paired-file upload remains a separate acceptance test.
- Details: [2026-10-24-professor-recovery-hardening](logs/2026-10-24-professor-recovery-hardening.md).


### econ-phd-professor — Optional added charts, Homework integration and simple TeX/PDF default

- Relevant **original Slide figures can be used freely**; new illustrative charts are added **only when pedagogically needed**, with clear sourcing.
- Linked relevant Homework/Problem Sets to the lecture models and learning objectives, respecting the lecturer's notation and assignment AI-use rules.
- Added a minimal `article` LaTeX template and default **paired `.tex` + compiled `.pdf`** output for unspecified-format file requests; the verified cloud destination remains `Agent Outputs/`.
- Template compiled and rendered locally; course-specific paired cloud delivery remains untested.
- Details: [2026-10-24-professor-visuals-homework-texpdf](logs/2026-10-24-professor-visuals-homework-texpdf.md).


### Repository storage policy — Exact Agent Outputs folder

- Corrected the default cloud folder name from `outputs/` to **`Agent Outputs/`** for the Professor and future skills, with exact capitalization and spacing.
- Reused the existing Econs 509 `Agent Outputs` folder and moved the prior Course Map there; verified the Google Drive file parent.
- Introduced repository-wide [STORAGE_POLICY.md](STORAGE_POLICY.md), updated teaching/reference/templates, and added a regression case for coexistence with legacy `outputs`.
- Prior dated change logs remain historical records; this change supersedes their older output-folder convention.
- Details: [2026-10-24-agent-outputs-convention](logs/2026-10-24-agent-outputs-convention.md).


### econ-phd-professor — Cloud sources and mandatory cloud outputs

- Defined connected cloud drive (Google Drive when available) as the source of course Slides and supporting files.
- Required generated files to be saved to the **exact `outputs/` folder** of the verified active course workspace, with file metadata/read-back verification and a cloud link.
- Added safe destination resolution, naming/versioning and permission-failure behavior, with manual acceptance tests; kept private material out of the public GitHub repository.
- Details: [2026-10-24-professor-cloud-outputs](logs/2026-10-24-professor-cloud-outputs.md).


### econ-phd-professor — Add whole-course navigation and large-file handling

- Added syllabus-aware onboarding, separate instructor and prerequisite orders, lecture-level indexing, scoped notation registry and honest DISCOVERED / INDEXED / REVIEWED / BLOCKED coverage.
- Added bounded ingestion and source-reopening strategy for large courses, PDFs, TeX dependencies and missing graphics.
- Created private-workspace course map, lecture index and notation templates; expanded manual regression cases for course sequencing, revisions, scale and notation conflicts.
- No lecture/course data were committed to this public repository.
- Details: [2026-10-24-professor-course-navigation](logs/2026-10-24-professor-course-navigation.md).


### econ-phd-professor — Manual smoke test on a dynamic-programming lecture

- Tested expert economic interpretation, mathematical reasoning, notation fidelity, borrowing-limit constraints, and appropriate handling of unavailable visual assets.
- Sample explanations passed **self-review**, but this was not an independently evaluated or installed-host Skill run; six linked PDF figures were missing.
- No teaching instructions changed. Detailed limitations and future tests are recorded.
- Details: [2026-10-24-professor-dldp-smoke-test](logs/2026-10-24-professor-dldp-smoke-test.md).


### Repository maintenance — Add change logging

- Added repository-level agent instructions for documenting meaningful changes.
- Introduced dated detailed logs, a reusable log template and this summary file.
- Updated the README to direct future contributors to the logging workflow.
- Details: [2026-10-24-logging-system](logs/2026-10-24-logging-system.md).

### econ-phd-professor — Initial v0.1 implementation

- Introduced one adaptive Professor Skill for macroeconomics, microeconomics and econometrics.
- Required faithful preservation of lecture-slide notation and explicit separation of lecture claims from supplementary explanations.
- Added expert teaching, mathematical reasoning, domain references, a hypothetical Bellman teaching example, manual evaluation cases and structural validation.
- Initial commits: [catalog](https://github.com/ningzhanglab/Econ-Agent-Skills/commit/0fcce9cef2b955cf418f1b7704dce9b4ee27db62) and [Professor Skill](https://github.com/ningzhanglab/Econ-Agent-Skills/commit/30b089491cc552cf51844b8acabf1b4da5785f8c).
- Details: [2026-10-24-professor-v0.1](logs/2026-10-24-professor-v0.1.md).

## Logging policy

Add a dated record and update this document for meaningful edits to a Skill, its supporting materials or repository workflows. Use [the template](logs/TEMPLATE.md), and follow [AGENTS.md](AGENTS.md). Do not mistake automated structure checks for pedagogical validation.
