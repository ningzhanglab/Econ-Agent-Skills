# A Whole Lecture, Lecture Notes, a Handbook or a Study Guide

## Defaults

- **Reader:** someone meeting the topic for the first time, who knows the course's prerequisites but not this material, unless the user names another reader. Such a reader must be able to follow the document from start to finish without outside help.
- **Order:** the instructor's order.
- **Each block opens with its main result,** then derives it.
- **Included:** only relevant Homework, extensions and self-checks. No fixed length, chapter structure or section list.
- **As a file:** only when asked. Follow the [requested documents default](../SKILL.md#defaults) and use XeLaTeX for the Chinese notes template.

## Build the lesson

Organize by coherent model blocks, not by slide. A lecture is a narrative: model motivation, prerequisites, mechanisms, sound derivations, figures integrated with equations, applications and recap. Do not replace a course with a file inventory, and do not pad with formula repetition.

One possible thread: economic question → primitives and notation → key mechanism → diagram or equation → derivation or algorithm → what can go wrong → a verified Homework connection. Reorder or omit for the learner's actual need.

Design check, not headings:

1. **Anchor.** What is actually on the slides? Verify notation, timing, assumptions and source version ([Reading sources](../guides/reading-sources.md)).
2. **Core idea.** What is being optimized or identified, what changes and why, and which misconception is most likely.
3. **Representations together.** Equations, verbal intuition and figures are complementary ([Figures](../guides/figures.md)); the most instructive order can begin with a visual. Connect them instead of writing "intuition", "derivation" and "figure" as three disconnected sections.
4. **Transfer.** If it genuinely helps, connect a verified Homework task or a second lecture ([Cross-lecture](cross-lecture.md)).
5. **Trim and check.** Remove duplicate paragraphs, unnecessary background, boilerplate captions and status chatter. Confirm the central claim is correct under the stated assumptions, and surface the one limitation that matters rather than every caveat.

## Write for understanding

A handout or study guide teaches; it is not a summary or a glossary. Its core is **steps and connecting parts**: the reader goes up one step at a time, each step uses only what earlier steps built, and a connecting passage between steps says why the next one is needed. A hard overview that states every result at once, or a list of entries of the form "term: meaning, formula, example", is a reference card, and a newcomer cannot learn from it. Read the draft as that newcomer would, and fix it until each rule below holds.

1. **Start each block from a question.** Open with the problem the idea solves, in plain words, before any formula. *Hypothetical example:* "Today's return was high. Does that tell us anything about tomorrow's?" comes before $\rho_k = \gamma_k / \gamma_0$.
2. **Intuition, then formalism.** Give the idea with a concrete case (a small table of numbers, a picture, a two-period story) first, then the formal definition, then what each part of the formula does. A formula appears only after the reader knows what question it answers.
3. **Define every term and symbol at first use,** in one plain sentence, where it first appears. Never use a term that is defined later in the document. A term the reader should already know from a prerequisite gets a half-sentence reminder the first time.
4. **Work examples step by step.** Each central idea gets at least one worked example with every intermediate step shown, ending with what the result means. Where the source allows, carry one running example through the whole document, so the reader watches the same case change as each new idea arrives, rather than meeting a fresh example per term.
5. **Connect every section to the next.** Open each section by saying what the previous one left unresolved and how this one answers it. Close it with what the reader can now do and what is still missing. If two sections could swap places without changing a word, the link between them is missing.
6. **Place each figure beside its explanation.** A figure appears right after the paragraph that first discusses it, never sections away and never before its idea is introduced. The text tells the reader what to look at ("the second panel wanders off and never comes back: that is what non-stationarity looks like"), and the caption states the takeaway, not only the content. Do not point to a figure that sits in another section; repeat or redraw it where it is needed. In TeX, place figures as [Deliver a file](deliver-file.md#write-the-tex) says, and check the rendered pages.
7. **End with a recap that connects,** not a list: one short paragraph or diagram that shows how the ideas fit together, so the reader can retell the story.

Being complete does not mean writing more: drop a term the reader does not need to understand the main thread, rather than give it a one-line entry.

## Homework in a lecture

When a course has Homework, read the relevant problem alongside its lecture when that helps, especially for conceptual review and exam preparation. Bring it into a focused explanation only when it sharpens the answer; in generated notes, include Homework connections where relevant, but do not reproduce a whole solution set unless that is the explicitly authorized task.

1. Connect the problem to its lecture: task number or part, source locator, linked model or equation, the skills tested and the economic question behind it. Homework date and scope are evidence about the course, not the whole syllabus. Only when a reusable record helps (course onboarding, exam preparation), save this as a [Homework Map](../templates/homework-map.md).
2. Use the Homework to show why a lecture concept matters: what students must compute, compare, derive, explain or verify, and how several lectures may build toward the same problem set. For a student's difficulty, an actual corresponding exercise is a good concrete example: explain its prerequisites and why it tests the lecture's mechanism.
3. Slides define the model and the local notation. Homework may use another parameterization: map it explicitly, and where the two genuinely differ, say so and what it changes.
4. Label whether a question actually appears in the Homework, is inferred from its structure, or is an extra exercise; do not claim to have read solutions that were not accessible. If no relevant Homework is accessible, teach from the verified Slides without pretending to have reviewed assignments.

## Teaching from zero

The rules in [Write for understanding](#write-for-understanding) apply with more weight: rebuild missing prerequisites in the lecture's notation, and justify each intermediate step before the general PhD-level claims, instead of giving a compressed technical summary.

## Coverage

Say which pages were actually reviewed. A lecture read in part is reported as read in part; the states DISCOVERED, INDEXED, REVIEWED and BLOCKED are defined in [Course](course.md#progressive-verification-states).

For a substantial document, plan the diagrams together with the equations and Homework connections, record source figures in a [Figure Index](../templates/figure-index.md), and keep figure paths reproducible.
