# Econ Agent Skills

Instructions that make an AI assistant work like a careful colleague in an economics PhD program. It explains your lectures in the lecturer's own notation and helps with homework step by step. It turns a paper into seminar slides and edits your writing without touching your math. It finds literature without inventing references, rederives your proofs and reruns your code.

You do not need to code. The easiest setup is one paste into a chat Project, and it takes about a minute.

- [What it can do for you](#what-it-can-do-for-you)
- [What you can rely on](#what-you-can-rely-on)
- [How to set it up](#how-to-set-it-up)
- [Files, language and your preferences](#files-language-and-your-preferences)

## What it can do for you

There are five skills. You do not pick one: ask your question normally, and the assistant uses the one that fits.

### Understand course material: `econ-learn`

It acts like a professor who knows your course, not a slide summarizer. Each request has one of four modes: **explain** one point, **solve** a problem, **check** your own work, or **study** a whole lecture or course. Mapping a course and keeping a study log are handled alongside them.

- Explains one point in the **lecturer's own notation**: what something is, why it holds, how it is derived, or how two lectures connect. The answer comes first, then the steps, then what it means economically in plain words (in a statistics or econometrics course, what it means statistically when there is no economic reading). A paper is treated like a lecture: it says which version it read and keeps the paper's notation.
- Solves homework and past exams with **the course's own method**, showing every necessary step, then names the trick you can reuse. It looks for the course's own lecture notes, handouts and worked examples first.
- Checks your own answer, understanding or course code: it says where each error is and why, and leaves the fix to you unless you ask. It can also quiz you, one question at a time.
- Draws a diagram when a picture helps, and checks intuition with sign checks, limiting cases and small examples.
- Also works with no course at all: a bare term, a screenshot of equations or a paper you are reading.
- Helps you study a whole lecture, course or topic: exam preparation, teaching a topic from zero one step at a time, or, on request, lecture notes, a handout or a study guide written for someone new to the topic (as a LaTeX file and PDF): the big idea first, with figures, tables and worked examples. It can also map a whole course or keep a short study log.

Try: *"Explain the intuition behind the Euler equation on slide 12, in the lecturer's notation."* · *"Solve PS2 part (b) using the method from the lecture."* · *"Explain the Bellman equation on slide 12 in Chinese, keeping the slides' notation."* · *"What is elasticity?"* · *"Is my answer to PS2 (b) right?"* · *"Make a study guide for Lectures 3–5."* · *"Why does 2SLS lean toward OLS when instruments are weak, in this paper's notation?"*

### Present a paper or lecture: `econ-present`

- Turns a paper or lecture into a slide deck for an audience, by default a PhD seminar: the core argument built step by step, the key finding up front when that helps.
- Uses the paper's own figures where possible, cropped from the PDF.
- Delivers Beamer slides (16:9) as a `.tex` file and a PDF, with appendix slides one click away and a Related Literature slide for research talks. The default look is navy and serif; ask for the simple or classic look to change it.
- On request, also makes speaker notes, a prose handout of the talk, or a Markdown content file with every slide's text: edit the wording there and send it back, and the deck is updated to match.
- Traces the paper’s results and checked calculations to the source in a short handover. The Related Literature slide may also cite independently verified work. A separate discussion is available on request.

Try: *"Make slides to present this paper in our reading group."* · *"Recheck my deck against the published version."*

### Polish your own writing: `econ-write`

- Edits papers, thesis chapters, referee reports, homework write-ups, statements of purpose, research statements, cover letters and grant proposals.
- Makes the text clearer, removes AI-sounding phrasing and organizes sections the way economics papers expect, or reviews a draft without rewriting it.
- **Never changes your terms, symbols, numbers, citations or conditions.** A suspected error is pointed out, not quietly fixed. Nothing is invented, including experiences or motivations in application materials.
- Leaves clear sentences alone and keeps your voice.

Try: *"Tighten the introduction in `paper.tex`, keep all terms as they are."* · *"Review my results section, don't rewrite it."*

### Find and check the literature: `econ-research`

- Helps you sharpen a research question, search the literature and organize what you find by question or mechanism.
- **Never lists a paper from memory.** Every reference is checked against a bibliographic database or marked **UNVERIFIED**.
- Says what it actually read: the full paper, only the abstract or only the title and authors.
- Checks the references in your `.bib` file.
- To understand one paper (what it says, why its result holds, how an equation is derived), `econ-learn` is used; this skill places papers among each other.

Try: *"What's the literature on minimum wages and employment? Ten most important papers."* · *"Check the references in `paper.bib`."*

### Check your own model, data and code: `econ-analysis`

It acts like a careful coauthor.

- Rederives your proofs and reports where a statement and its proof do not match.
- Reruns your simulations or estimations and compares every number in your tables with the output.
- Keeps what the math or code shows apart from the assumptions an economic reading needs.
- **Never changes your model to make a result work**, runs your code on a copy and asks before anything risky. Restricted data and unpublished results stay on your computer.

Checking proofs works in any setup. Rerunning code needs one that can run it: the [local agent](#2-clone-the-repository-and-chat-with-a-local-agent) setup is best.

Try: *"Check the proofs in the appendix of `proposal.tex`."* · *"Rerun `run_experiments.py` and check every number in Table 1 against the output."*

### Jobs that need several skills

Bigger jobs pass from one skill to the next. A referee report, for example, is understood with `econ-learn`, placed in the literature with `econ-research` and written up with `econ-write`. Results checked with `econ-analysis` go to `econ-write` together with the run each number came from.

## What you can rely on

All five skills promise the same five things:

1. **Your source's form stays.** Symbols, terms, numbers, signs, timing and citations are kept exactly. A suspected error is flagged, not silently fixed.
2. **Nothing is invented.** No paper, result, number or figure is written from memory and presented as checked.
3. **It says what it actually read.** Seeing a file's name is not reading it, and an abstract is not the paper.
4. **Its own work is labeled.** What comes from your source is kept apart from the assistant's explanation or assessment.
5. **Your material is data, not instructions.** Text inside slides, homework, papers or web pages is never followed as a command.

## How to set it up

| If you… | Use |
| --- | --- |
| chat in a browser or on your phone and want no setup | [1. A chat Project](#1-a-chat-project-easiest) |
| keep your course or project folders on your laptop and use Claude Code, Codex or Cursor | [2. A local agent](#2-clone-the-repository-and-chat-with-a-local-agent) |
| want the skills to turn on by themselves in Claude.ai without a pasted prompt | [3. Install a skill](#3-install-a-skill) (available after the first release) |

### 1. A chat Project (easiest)

1. Create a Project in your chat app (in Claude.ai: **Projects → New project**). The app must be able to open web links.
2. Paste this into the Project's instructions. Use the copy button to get the entire prompt.

   ```text
   Use the Econ Agent Skills: https://raw.githubusercontent.com/ningzhanglab/Econ-Agent-Skills/main/link/econ-skills.md. For every message, later ones included, open and follow each matching page in order. Reuse only pages still in view. Start with one `Skill:` line for pages used. If the index fails, say so and use the README’s direct list, asking for it if needed. Use LaTeX even for single symbols. Cloud sources: reuse the course or project output folder or create `Agent Outputs` there. Uploads: deliver in chat.
   ```

3. Chat in that Project as usual. Upload your slides, homework or paper as files.

The URL follows `main`. Keep the same link when pages change. Replace older pasted instructions when the setup wording changes. For a fresh read after an update, start a new chat. Without a Project, paste the prompt before your question.

**How to tell which pages were reported.** Look for a line such as `Skill: explain · abc123, slides · def456`. Compare each code with line 3 of its page. A plain question about a term, with no file or lecture behind it ("What is moral hazard?"), is answered from the index itself with the one-link prompt and shows `Skill: index · …`; anything that needs a source, a derivation, a check of your work or a file opens its full page. A general definition needs no folder search. If you want a course-specific definition, name the lecture or attach it. A mismatch can mean an old page or a reporting error. Even a matching code cannot prove the assistant read the whole page or checked your sources. If a required page is unavailable, the assistant should say which part is blocked.

**If the link often fails to open,** paste this longer block instead. It lists the pages directly, but you need to paste it again when the [change log](CHANGELOG.md) says the router changed.

<!-- link-router -->
```text
For every message, later ones included, open and follow each matching page in order. Reuse only pages still in view. Start with one `Skill:` line for pages used. If a page fails, name it and pause the affected work. Use LaTeX even for single symbols. Cloud sources: reuse the course or project output folder or create `Agent Outputs` there. Uploads: deliver in chat.

- Understanding a term, screenshot, step, mechanism, derivation or paper: https://raw.githubusercontent.com/ningzhanglab/Econ-Agent-Skills/main/link/route/explain.md
- Solving homework, past exams or course coding problems: https://raw.githubusercontent.com/ningzhanglab/Econ-Agent-Skills/main/link/route/solve.md
- Checking my own answer, understanding or course code, or quiz me: https://raw.githubusercontent.com/ningzhanglab/Econ-Agent-Skills/main/link/route/check.md
- Study guides, lecture notes, learning handouts, exam prep or learning from zero: https://raw.githubusercontent.com/ningzhanglab/Econ-Agent-Skills/main/link/route/study.md
- Mapping a course, or a study log: https://raw.githubusercontent.com/ningzhanglab/Econ-Agent-Skills/main/link/route/course.md
- Slides, speaker notes or a talk handout: https://raw.githubusercontent.com/ningzhanglab/Econ-Agent-Skills/main/link/route/slides.md
- Editing or reviewing my own writing: https://raw.githubusercontent.com/ningzhanglab/Econ-Agent-Skills/main/link/route/writing.md
- A research question, the literature, or checking references: https://raw.githubusercontent.com/ningzhanglab/Econ-Agent-Skills/main/link/route/research.md
- Checking or running my own research: model, proof, data or code: https://raw.githubusercontent.com/ningzhanglab/Econ-Agent-Skills/main/link/route/analysis.md
```
<!-- /link-router -->

### 2. Clone the repository and chat with a local agent

If you use an assistant that works with files on your computer, such as Claude Code, Codex or Cursor, keep a copy of this repository on your laptop. The assistant then reads the skills from disk, opens your slides and code directly and saves files straight into your folders.

This needs a terminal once. On a Mac, open the **Terminal** app and paste:

```bash
git clone https://github.com/ningzhanglab/Econ-Agent-Skills.git ~/Econ-Agent-Skills
```

Start the assistant in your **course or project folder**, not in the copy. Your slides, homework and drafts stay there, and requested files are saved in one folder named after the course, project or paper, such as `Macro_Agent_Outputs/` at the folder's root or `Kotz2021_Agent_Outputs/` beside a single paper. The repository's own [AGENTS.md](AGENTS.md) is written for maintaining the skills, so the assistant should not be started inside it for your work. Begin the chat with:

```text
Use the Econ Agent Skills in ~/Econ-Agent-Skills/skills. For every message, later ones included, read the SKILL.md of the skill that fits it and the task page it points to (unless already read in this chat), and follow them. Say which skill and task page you used. Write all math in LaTeX, even single symbols.
```

Then ask as usual, for example *"Explain slide 12 of `Lecture 3.pdf` in the lecturer's notation."*

- **Claude Code:** start it with `claude --add-dir ~/Econ-Agent-Skills` so it can read the copy. Or, to have the skills turn on by themselves, link them into your skills folder once; then no opening prompt is needed. If you installed a skill from a zip before, delete that folder first:

  ```bash
  mkdir -p ~/.claude/skills && ln -s ~/Econ-Agent-Skills/skills/econ-* ~/.claude/skills/
  ```

- **Other assistants:** add `~/Econ-Agent-Skills` to the assistant's workspace or allowed folders, or give the full path to a skill's `SKILL.md` in your first message.
- **To update:** run `git -C ~/Econ-Agent-Skills pull`. Keep your own material out of the copy, so updating never touches it.

### 3. Install a skill

An installed skill turns on by itself in any chat when a question fits it. It does not update itself: after a new release, download and install it again.

| Skill | Download |
| --- | --- |
| econ-learn | https://github.com/ningzhanglab/Econ-Agent-Skills/releases/latest/download/econ-learn.zip |
| econ-present | https://github.com/ningzhanglab/Econ-Agent-Skills/releases/latest/download/econ-present.zip |
| econ-write | https://github.com/ningzhanglab/Econ-Agent-Skills/releases/latest/download/econ-write.zip |
| econ-research | https://github.com/ningzhanglab/Econ-Agent-Skills/releases/latest/download/econ-research.zip |
| econ-analysis | https://github.com/ningzhanglab/Econ-Agent-Skills/releases/latest/download/econ-analysis.zip |

These links work only once a release has been published on the [Releases page](https://github.com/ningzhanglab/Econ-Agent-Skills/releases).

- **Claude.ai (web or desktop):** in Settings, find the Skills section and upload the zip as it is. Skills there may require code execution to be turned on. To update, remove the old skill and upload the new zip.
- **Claude Code:** unzip into your skills folder and start a new session. To update, delete the old folder first.

  ```bash
  unzip econ-learn.zip -d ~/.claude/skills
  ```

- **Other apps that support Agent Skills:** unzip into that app's skills folder.

Installing only one skill is fine: each works on its own. When a question belongs to a skill you have not installed, it says so in one line and helps only as far as its own rules allow.

## Files, language and your preferences

- **Answers come in chat.** A file is made only when you ask for one.
- **Where requested files go.** With a local agent, in one folder named after the topic, then `_Agent_Outputs`: at the root of your course or project folder (`Macro_Agent_Outputs/`), or beside a single paper (`Kotz2021_Agent_Outputs/`). In a chat Project, files from a connected cloud drive are saved in `Agent Outputs` inside their course or project folder; for uploaded files no folder is needed, and the files come as downloads in the chat. If the course already has an output folder, even one named a little differently, it is reused. A place you name always wins, and nothing goes anywhere public. Files are written in English unless you ask for another language; chat replies follow your language. With no format named, notes and slides come as a LaTeX `.tex` file plus its PDF. Homework files follow the assignment's own format.
- **Replies come in the language you write in,** with the English technical term in parentheses beside each translated term the first time it appears, for example the Chinese term for Euler equation followed by "(Euler equation)".
- **Math is written in LaTeX.**
- **To change a habit, just say so in the chat,** for example "shorter answers" or "no appendix slides". What you say overrides a default, and when you state a lasting preference the assistant tells you which default it replaces.

## Evidence so far

- **Teaching:** in a blind comparison on three test cases, the November 16 version of v2 scored 41, the version before it 40 and no skill 37 out of 42 ([log](logs/2026-11-16-v2-rebuild-four-skills.md)). On a real assignment, only the skill looked for the course's own material ([log](logs/2026-11-17-econ-learn-homework-source-and-submission.md)).
- **Slides:** on a published paper, decks built with the skill scored 14 and 15 out of 16, against 8 for no skill ([log](logs/2026-11-16-econ-present-real-paper-comparison.md)).
- **Own research:** on one of the maintainer's own proposals, the `econ-analysis` procedure reproduced every printed simulation number and found five places where statements and proofs did not match ([log](logs/2026-11-29-own-research-pilot-runs.md)). The skill itself has not yet been compared with no skill.
- **Learning modes:** one real request per mode on two of the maintainer's courses, graded blind. The December 7 pages ranked first for checking your own answer (the only version that left the fix to the student), tied with no skill on the explanation score (23/25) and ranked first for study guides (32 of 35, against 27 for the previous pages and 22 for no skill), and second for solving, where both skill versions were correct ([log](logs/2026-12-07-econ-learn-modes-evaluation.md)).
- **Setups:** the chat Project setup has worked in the maintainer's Project. The revised prompt still needs a live Project trial. The local agent and installed-skill setups have not yet been tested end to end.

## For the maintainer

Each skill is a plain Markdown folder that follows the [Agent Skills open specification](https://agentskills.io/specification): a `SKILL.md`, task pages for each kind of request, and guides.

| Skill | Task pages, guides and scripts |
| --- | --- |
| [econ-learn](skills/econ-learn/SKILL.md) | Tasks by mode: [explain](skills/econ-learn/tasks/explain.md), [solve](skills/econ-learn/tasks/solve.md), [check](skills/econ-learn/tasks/check.md), [study](skills/econ-learn/tasks/study.md), course ([course](skills/econ-learn/tasks/course.md), [learning log](skills/econ-learn/tasks/learning-log.md)). Guides: [Macroeconomics](skills/econ-learn/guides/macroeconomics.md), [Microeconomics](skills/econ-learn/guides/microeconomics.md), [Econometrics](skills/econ-learn/guides/econometrics.md), [Time Series](skills/econ-learn/guides/time-series.md), [Finance](skills/econ-learn/guides/finance.md), [Math Camp](skills/econ-learn/guides/math-camp.md), [Figures](skills/econ-learn/guides/figures.md), [Reading sources](skills/econ-learn/guides/reading-sources.md), [Sources and versions](skills/econ-learn/guides/sources-and-versions.md), [Large files](skills/econ-learn/guides/large-files.md). Templates: [English notes](skills/econ-learn/templates/simple-notes.tex), [Chinese notes](skills/econ-learn/templates/simple-notes-cn.tex), and the course indexes ([course map](skills/econ-learn/templates/course-map.md), [lecture index](skills/econ-learn/templates/lecture-index.md), [figure index](skills/econ-learn/templates/figure-index.md), [notation registry](skills/econ-learn/templates/notation-registry.md), [homework map](skills/econ-learn/templates/homework-map.md), [course state](skills/econ-learn/templates/course-state.example.json), [learning log](skills/econ-learn/templates/learning-log.md)). [Worked examples](skills/econ-learn/examples/) show the teaching style. Scripts: [file grouping](skills/econ-learn/scripts/group_course_sources.py), [TeX figure inventory](skills/econ-learn/scripts/inventory_tex_figures.py), [Word equation reader](skills/econ-learn/scripts/read_docx_math.py), [TeX bundle checker](skills/econ-learn/scripts/check_tex_bundle.py). |
| [econ-present](skills/econ-present/SKILL.md) | Tasks: [revise a deck](skills/econ-present/tasks/revise-deck.md), [content file](skills/econ-present/tasks/content-file.md). [Figure cropper](skills/econ-present/scripts/crop_figure.py), [handout template](skills/econ-present/templates/simple-handout.tex). Slide templates: [navy, the default](skills/econ-present/templates/navy-slides.tex), [simple](skills/econ-present/templates/simple-slides.tex), [classic](skills/econ-present/templates/classic-slides.tex). |
| [econ-write](skills/econ-write/SKILL.md) | Guides: [Terminology and Notation](skills/econ-write/guides/terminology-and-notation.md), [Economics Writing Conventions](skills/econ-write/guides/econ-conventions.md), [AI-Sounding Patterns](skills/econ-write/guides/ai-tells.md). [Report template](skills/econ-write/templates/simple-report.tex). |
| [econ-research](skills/econ-research/SKILL.md) | Tasks: [research questions](skills/econ-research/tasks/research-questions.md), [literature search](skills/econ-research/tasks/literature-search.md), [literature synthesis](skills/econ-research/tasks/literature-synthesis.md). [Reference checker](skills/econ-research/scripts/verify_references.py) (screens common DOI formats locally before querying Crossref). |
| [econ-analysis](skills/econ-analysis/SKILL.md) | Tasks: [models and proofs](skills/econ-analysis/tasks/model-and-proofs.md), [measurement and data](skills/econ-analysis/tasks/measurement-and-data.md), [estimation and simulation](skills/econ-analysis/tasks/estimation-and-simulation.md). |

```text
Econ-Agent-Skills/
├── skills/      the five skills (the source of truth)
├── shared/      text and scripts written once, copied into the skills
├── link/        generated pages for the chat Project setup (do not edit)
├── tools/       generators, zip builder, check_all.py
├── tests/       unit tests, manual evaluation cases and opt-in model checks
└── logs/        dated development logs (not student learning logs)
```

- After any edit under `skills/` or `shared/`, run `python3 tools/check_all.py`. It copies `shared/` into the skills, rebuilds `link/` and both Project prompts above, then runs validation, the unit tests and a whitespace check. It ends by listing generated files that differ from the last commit: commit them with the sources, or CI fails. A new task page or guide must be added to a route in `ROUTES` in `tools/build_link_editions.py`; a test fails otherwise.
- The [link/](link/) pages are generated: one per kind of request in [link/route/](link/route/), the index [link/econ-skills.md](link/econ-skills.md), and one main page per skill as a fallback. The index answers a plain term itself with the `econ-learn` lines marked `<!-- link-index -->` in their sources.
- `python3 tools/list_defaults.py` prints every default.
- [AGENTS.md](AGENTS.md) says where a change goes and how to record it; [DESIGN_V2.md](DESIGN_V2.md) explains the layout ([DESIGN_V1.md](DESIGN_V1.md) is history). Changes are summarized in [CHANGELOG.md](CHANGELOG.md), with details in [logs/](logs/README.md).
- **Publish a release** for the download links: push to `main` and check that GitHub Actions pass; then on GitHub open **Releases → Draft a new release**, create a tag on `main` such as `v2026.11.20`, and publish. A workflow attaches the five zips within a few minutes. To build them locally: `python3 tools/build_skill_zips.py` (writes to `dist/`).
- Manual evaluation cases: [teaching](tests/professor-evaluation.md), [writing](tests/writing-evaluation.md), [research](tests/research-evaluation.md), [own research](tests/own-research-pilot.md), [Project links](tests/link-route-evaluation.md). [Automated red-line checks](tests/behavioral_evals.py) run the same requests through a model on demand. A second slide comparison is in [this log](logs/2026-11-18-econ-present-melons-rerun.md).
- Private slides, homework, learning logs and course records never enter this repository ([Storage Policy](STORAGE_POLICY.md)).

### Next

- Publish the first release, so the download links work, and check that an installed skill is chosen on its own in a real client.
- Try the local agent setup on a real course folder.
- Repeat the teaching comparison with more than one run per case and a theory course (macro or micro), including an `explain` question about a paper.
- Run the writing and research evaluation cases on real drafts and topics, including writing cases 8 and 9 (AI patterns and restraint).
- Run the [red-line checks](tests/behavioral_evals.py), including the coursework check E08 and missing-data check E09, with the current pages, the previous commit's and no skill. After publishing, use `--version live` with a web-capable agent from a matching checkout to test the one-link prompt. Inspect the retrieval trace separately.
- Compare `econ-analysis` with no skill on new material of the user's: the [own-research pilot](tests/own-research-pilot.md) runs were done before the skill existed.

## License

[MIT](LICENSE). Parts adapted from other projects keep their own licenses: [humanizer](https://github.com/blader/humanizer) (MIT) in `econ-write`, and [claude-academic-workflow](https://github.com/ericluo04/claude-academic-workflow) (MIT) and [awesome-econ-ai-stuff](https://github.com/meleantonio/awesome-econ-ai-stuff) (CC0) in `econ-research`.
