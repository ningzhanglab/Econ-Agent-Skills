# A Whole Lecture, Lecture Notes, a Handbook or a Study Guide

## Defaults

- **Reader:** new to the topic but with the course's prerequisites, unless the user names another reader. They must be able to follow the document alone, start to finish.
- **Length:** as short as understanding allows. This is a soft limit: never cut a worked example, the picture of a mechanism or a bridge between chapters to save space; cut repetition and material off the storyline instead.
- **Order:** the instructor's order across blocks; inside a block, the order a newcomer can follow.
- **Several lectures:** one connected guide, one chapter per lecture, driven by one question and one running example. Separate handouts per lecture only on request.
- **Included:** only relevant Homework and extensions. No fixed chapter or section list.
- **As a file:** only when asked. Follow the [requested documents default](../SKILL.md#defaults); use XeLaTeX for the Chinese notes template.

## Write for understanding

**The job is to make the reader understand, not to write a book.** Notes, a handout or a study guide are not a summary, an overview or a glossary of "term: meaning, formula, example" entries. Build a sequence of steps with connecting parts: each step uses only what earlier steps built. When a rule below would add length without adding understanding, skip it.

**Plan before writing.**

1. Verify the source's notation, timing, assumptions and version ([Reading sources](../guides/reading-sources.md)).
2. Write the storyline in a few sentences: the question the material answers and the chain of ideas leading to the answer. A step is a core idea on the storyline, not every term; a lecture usually has a handful. Drop ideas off the chain, or put them in a short aside at the end.
3. For each step, note what it needs from earlier steps and the likeliest misconception. If it needs something not yet built, a step is missing.
4. Pick one running example to carry through the document where the source allows, and the figures that show the mechanism ([Figures](../guides/figures.md)).

**Write each step.**

1. **Problem, idea, worked example, picture, formula.** Open with the problem the reader cannot yet solve, in plain words. Give the idea that solves it. Work it by hand on a small case of the running example, with numbers. Show the picture, where one helps. Give the formula last, with each symbol explained in words and the intermediate steps a newcomer could not fill in. Close with the economic meaning. *Hypothetical:* "Today's return was high. Does that say anything about tomorrow's?" comes before $\rho_k = \gamma_k / \gamma_0$.
2. **Define every term and symbol at first use** in one plain sentence. Never use a term defined later. Supporting terms get that one line and no example; a prerequisite term gets a half-sentence reminder.
3. **Place each figure beside its explanation:** right after the paragraph that first discusses it, with the text saying what to look at and the caption stating the takeaway. Keep equations, words and figures in the same step, not split into "intuition", "derivation" and "figure" parts. Never point to a figure in another section; redraw it. In TeX, see [Deliver a file](deliver-file.md#write-the-tex).
4. **Use a table or diagram where a comparison is the point:** models, methods or cases side by side (for example, what each model's ACF and PACF look like), placed where the comparison is made.

**Connect the steps.**

- **One roadmap, at the start of the document:** the question, the steps posed as questions, and what the reader will be able to do. No results yet. For a multi-lecture guide, make it a one-page visual map or table: each lecture, the question it answers and how it leads to the next. This is the only opening: when the course has an overview diagram (such as a modeling cycle), combine it with the chapter table on that one page, never as a second opening figure. Do not repeat a roadmap box at the start of each chapter.
- **Between steps,** a connecting passage: what the last step left open and how the next answers it. If two sections could swap without changing a word, the connection is missing.
- **At the end of each chapter** of a multi-chapter guide: the key idea in one or two sentences, two or three check-yourself questions with their answers, and a bridge to the next chapter.
- **One recap, at the end of the document,** that shows how the steps fit together, so the reader can retell the story, plus the one limitation that matters. Link a verified Homework task or another lecture ([Cross-lecture](cross-lecture.md)) where it helps.

**Check as the newcomer.** Read the draft start to finish. Fix any term used before it is defined, step that needs something not yet built, swappable sections, figure away from its paragraph, or step that ends without meaning. Cut what the reader does not need: examples after minor terms, derivation steps nobody would miss, repeated paragraphs, background off the storyline, boilerplate captions, status chatter. Confirm the central claim under the stated assumptions; in a file, check the rendered pages.

## More depth, teaching from zero, or a whole course

The same procedure scales; only the amount per step changes.

- **Detailed handout:** every derivation written out and a second example for the one or two hardest ideas.
- **Teaching from zero:** start the storyline lower; missing prerequisites become steps of their own, in the lecture's notation.
- **A whole course:** one guide, as the Several lectures default says, with one chapter per lecture in the instructor's order. Find the one question the course answers (for example, how to forecast one series), and let each chapter solve the part the previous one could not. The opening roadmap is the course map; materials are mapped as in [Course](course.md).

## Homework in a lecture

Bring Homework into an explanation only when it sharpens the answer; in notes, connect it where relevant, but do not reproduce a whole solution set unless that is the authorized task.

1. Link the problem to its lecture: task or part, source locator, linked model or equation, the skills tested and the economic question. Homework date and scope are evidence about the course, not the whole syllabus. Save a [Homework Map](../templates/homework-map.md) only when a reusable record helps (onboarding, exam preparation).
2. Use it to show why a concept matters: what students must compute, compare, derive or explain. For a student's difficulty, an actual exercise is a good concrete example.
3. Slides define the model and notation. Map a different Homework parameterization explicitly, and say what a genuine difference changes.
4. Label whether a question appears in the Homework, is inferred from it, or is an extra exercise. Do not claim to have read inaccessible solutions; without accessible Homework, teach from the verified Slides.

## Coverage

Say which pages were actually reviewed; a lecture read in part is reported as such (states in [Course](course.md#progressive-verification-states)). For a substantial document, record source figures in a [Figure Index](../templates/figure-index.md) and keep figure paths reproducible.
