# A Whole Lecture, Lecture Notes, a Handbook or a Study Guide

## Defaults

- **Reader:** someone meeting the topic for the first time, who knows the course's prerequisites but not this material, unless the user names another reader. Such a reader must be able to follow the document from start to finish without outside help.
- **Order:** the instructor's order across blocks; inside a block, the order in which a newcomer can follow it (below).
- **Each block says where it is heading** (its main result, in words) at its start, then builds to it step by step.
- **Length:** usually a few pages per lecture; go longer only when the material truly needs it or the user asks. No fixed chapter structure or section list.
- **Included:** only relevant Homework, extensions and self-checks.
- **As a file:** only when asked. Follow the [requested documents default](../SKILL.md#defaults) and use XeLaTeX for the Chinese notes template.

## Write for understanding

**The job is to make the reader understand, not to write a book.** Every rule below serves that. When a rule would add length without adding understanding, leave it out: brevity wins.

Lecture notes, a handout or a study guide teach; they are not a summary, an overview or a glossary. The backbone is **a sequence of steps with connecting parts**: the reader climbs one step at a time, each step uses only what earlier steps built, and a connecting passage between steps says why the next one is needed. A newcomer cannot learn from a page that states every result at once, or from entries of the form "term: meaning, formula, example". Organize by model blocks, not by slide, and do not replace a course with a file inventory.

### Plan the steps before writing

1. **Anchor.** Verify what is actually in the source: notation, timing, assumptions and version ([Reading sources](../guides/reading-sources.md)).
2. **Write the storyline** in a few sentences: the question the material answers and the chain of ideas that leads to the answer. Each link in the chain becomes a step. An idea not on the chain is dropped, or goes in a short aside after the main thread; it does not get a one-line entry of its own.
3. **For each step,** note what it needs from earlier steps or prerequisites and the misconception most likely there. A step that needs something not yet built means a step is missing.
4. **Choose one running example** that can be carried through the whole document where the source allows, so the reader watches the same case change as each idea arrives, and choose the figures that show the mechanism ([Figures](../guides/figures.md)).
5. **Keep it in proportion.** A step is a core idea on the storyline, not every term: a lecture usually has a handful. Only those get the full treatment below, and they share the running example rather than each getting a new one. A supporting term gets a one-line plain definition where it is used. The length follows the source and the steps, not a template: a short lecture gives a short handout.

### Write each step

1. **Question, concrete case, formal statement, meaning.** Open with the problem the idea solves, in plain words. Show it on a concrete case, usually the running example: a small table of numbers, a picture, a two-period story. Then give the formal definition or derivation, showing the intermediate steps a newcomer could not fill in and explaining the parts of the formula that carry the idea. Close with what the result means economically. *Hypothetical example:* "Today's return was high. Does that tell us anything about tomorrow's?" comes before $\rho_k = \gamma_k / \gamma_0$, and the step ends with what a small $\rho_1$ says about predictability.
2. **Define every term and symbol at first use,** in one plain sentence, where it first appears; a supporting term needs no example of its own. Never use a term that is defined later. A term the reader should know from a prerequisite gets a half-sentence reminder the first time.
3. **Keep equations, words and figures together.** They explain one another, so do not split a step into separate "intuition", "derivation" and "figure" parts. The most instructive order may begin with a picture.
4. **Place each figure beside its explanation:** right after the paragraph that first discusses it, never sections away or before its idea is introduced. The text tells the reader what to look at ("the second panel wanders off and never comes back"), and the caption states the takeaway, not only the content. Do not point to a figure in another section; repeat or redraw it where it is needed. In TeX, place figures as [Deliver a file](deliver-file.md#write-the-tex) says.

### Connect the steps

- **At the start,** a short roadmap: the question the material answers, the steps posed as questions, and what the reader will be able to do at the end. Results are not listed here; they belong in the recap, once the reader has climbed to them.
- **Between steps,** a connecting passage: what the last step left unresolved and how the next one answers it. If two sections could swap places without changing a word, the connection is missing.
- **At the end,** a recap that connects rather than lists: a short paragraph or diagram showing how the steps fit together, so the reader can retell the story, plus the one limitation that matters. Where it genuinely helps, link a verified Homework task or another lecture ([Cross-lecture](cross-lecture.md)).

### Check as the newcomer

Read the draft from start to finish as the reader would. Is any term used before it is defined? Does any step need something not yet built? Could two sections swap? Is every figure next to its paragraph, with text saying what to see? Does every step end in meaning? Remove duplicate paragraphs, background off the storyline, boilerplate captions and status chatter, and confirm the central claim under the stated assumptions. Is anything longer than the reader needs: an example after a minor term, a derivation step nobody would miss, a section that repeats an earlier one? Being complete does not mean writing more. In a file, check the rendered pages as well.

## Homework in a lecture

When a course has Homework, read the relevant problem alongside its lecture when that helps, especially for conceptual review and exam preparation. Bring it into a focused explanation only when it sharpens the answer; in generated notes, include Homework connections where relevant, but do not reproduce a whole solution set unless that is the explicitly authorized task.

1. Connect the problem to its lecture: task number or part, source locator, linked model or equation, the skills tested and the economic question behind it. Homework date and scope are evidence about the course, not the whole syllabus. Only when a reusable record helps (course onboarding, exam preparation), save this as a [Homework Map](../templates/homework-map.md).
2. Use the Homework to show why a lecture concept matters: what students must compute, compare, derive, explain or verify, and how several lectures may build toward the same problem set. For a student's difficulty, an actual corresponding exercise is a good concrete example: explain its prerequisites and why it tests the lecture's mechanism.
3. Slides define the model and the local notation. Homework may use another parameterization: map it explicitly, and where the two genuinely differ, say so and what it changes.
4. Label whether a question actually appears in the Homework, is inferred from its structure, or is an extra exercise; do not claim to have read solutions that were not accessible. If no relevant Homework is accessible, teach from the verified Slides without pretending to have reviewed assignments.

## More depth, teaching from zero, or a whole course

The same procedure scales; only the amount per step changes. Understanding still sets the length.

- **A detailed handout:** the same steps and storyline, with every derivation written out, a second worked example for the one or two hardest ideas, and a few check-yourself questions at the end of a step, answers collected at the back of the document.
- **Teaching from zero:** the storyline starts lower: missing prerequisites become steps of their own in the lecture's notation, and each intermediate step is justified before the general PhD-level claims.
- **Learning a whole course:** first a one-page [Course Map](../templates/course-map.md) as the roadmap of the course: the question each lecture answers and how each builds on the last, mapped as [Course](course.md) describes. Then one handout per lecture, in the instructor's order, each following this page. Each handout opens by recalling, in a sentence or two, what the previous lecture gave the reader, and carries the course's running example forward where the source allows. Deliver them one lecture at a time unless the user asks for all at once.

## Coverage

Say which pages were actually reviewed. A lecture read in part is reported as read in part; the states DISCOVERED, INDEXED, REVIEWED and BLOCKED are defined in [Course](course.md#progressive-verification-states).

For a substantial document, plan the diagrams together with the equations and Homework connections, record source figures in a [Figure Index](../templates/figure-index.md), and keep figure paths reproducible.
