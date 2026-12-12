# Study: a Lecture, a Course or a Topic Learned as a Whole

Use for lecture notes, a handout, a study guide or handbook, exam preparation, or teaching a topic from zero. The student wants to learn a whole block, not one point.

## Defaults

- **Reader:** new to the topic but with the course's prerequisites, unless the user names another reader. They must be able to follow the document alone, start to finish.
- **Depth: the big idea first.** The reader should come away knowing what each idea is for, how it works and when it applies. Keep the few formulas needed to state the idea, each explained in words; derivations are short or left out. In a theory course the idea of a proof is part of the big idea: say in words why it works, with the full proof in a derivation box or the detailed handout. Use figures, tables and worked examples generously: wherever one would make an idea clearer, include it (from the course where it has one, otherwise drawn, tabulated or worked for the handout), and keep paragraphs short. A detailed handout (below) is made on request, and is the default for a written exam review.
- **Length:** no upper limit, for a lecture or a whole course. Do not compress to save space: give each idea the room it needs to be understood.
- **Order:** the instructor's order across chapters; inside a chapter, the order a newcomer can follow. No chapter opens with a formula or a theorem.
- **Several lectures:** one connected guide, usually one chapter per lecture (a short lecture may join its neighbor, a long one may take two). Separate handouts per lecture only on request.
- **Included:** Homework only when the student attached it or asked for it; extensions only when relevant. No fixed chapter or section list.
- **As a file:** only when asked. Follow the [requested documents default](deliver-file.md#defaults); use XeLaTeX for the Chinese notes template.

## Write for understanding

**The job is to make the reader understand, not to write a book or audit the lecture.** Notes, a handout or a study guide are not a summary, an overview or a glossary of "term: meaning, formula, example" entries. Build a sequence of steps with connecting parts: each step uses only what earlier steps built. Everything below is a habit, not a checklist: use what helps the reader on this material and skip the rest. The guarantees decide what is said, not how it is taught: formulas are quoted as the lecture writes them, but the order, examples and depth follow this page, not the lecture's layout.

**Plan before writing.**

1. Read the source's notation, timing and assumptions ([Reading sources](../guides/reading-sources.md)).
2. **Think through the storyline** (for yourself; it does not appear in the document): the question the material answers, the chain of ideas leading to the answer, what the reader will be able to do, and where a reader is likeliest to get stuck. A step is a core idea on the storyline, not every term; a lecture usually has a handful.
3. **Pick one main example** and carry it through where it fits. Prefer one the course already uses (its data, output or worked example), and pose the guide's question about it in concrete terms (for example, *what will this series do next, and how sure can we be?* or *when does an equilibrium exist, and what does it look like?*), so later chapters come back to answer it. Switch only when it lacks a feature the chapter needs, and say why in one sentence.
4. Plan the figures, tables and examples: a picture for each mechanism, a table where things are compared, a worked case for each idea a reader would otherwise take on faith ([Figures](../guides/figures.md)).

**Write each step.**

1. **Problem, idea, worked example, picture, formula, meaning,** usually in that order: the problem in plain words, the idea that solves it, a tiny case worked by hand (the main example, or a few numbers labeled illustrative), the picture, then the formula with each symbol in words, and what it means and when it holds. Skip a part that does not fit: a distinction or an assumption may need a counterexample or a side-by-side table instead of numbers; a proof starts from the assumptions it uses. Simplify the wording, never the result: the conditions a result needs stay. *Hypothetical:* "Today's return was high. Does that say anything about tomorrow's?" comes before $\rho_k = \gamma_k / \gamma_0$. A whole step written this way: [a gist-first step](../examples/study-step-example.md).
2. **Define every term and symbol at first use,** briefly and in plain words. Never use a term defined later.
3. **Place each figure beside its explanation:** right after the paragraph that first discusses it, with the caption stating the takeaway. In TeX, see [Deliver a file](deliver-file.md#write-the-tex).
4. **Label by layout, explained once** at the start: unmarked text follows the lecture and explains it; longer algebra goes in a marked derivation box right after the step; an Aside box holds what is added off the storyline (a textbook variant, an outside result). The notes templates define `derivation`, `aside`, `\notesmark` and `notescheck`.
5. **An error you notice in the lecture:** the text uses the corrected form, marked with a footnote mark, and a short Notes check at the end of that chapter gives the lecture's form, the correction and the reason. A chapter with no correction has no Notes check. When unsure, keep the lecture's form and list it as a question.

**Connect the steps.**

- **At the start,** an opening that orients the reader: the question and where the document goes, for example the steps posed as questions. For several lectures a one-page map or table often helps: each lecture, its question, its example and how it leads to the next. Do not repeat a roadmap box at the start of each chapter.
- **Between steps,** a connecting passage, natural as in a good lecture: the next step grows out of what the last one left open, in ordinary prose, not a stock line such as "In the previous section we saw…". The same holds between chapters. If two steps could swap without changing a word, the connection is missing.
- **Check-yourself questions** where they help: a few, in whatever form suits the material (change a parameter or an assumption and ask what changes and why; judge, compare or explain), with short answers. They test the idea, not a derivation the text left out.
- **At the end,** a recap that shows how the steps fit together, so the reader can retell the story, and a limitation where one matters.

**Read it as the newcomer** before delivering: fix a term used before it is defined, a step that needs something not yet built, a figure away from its paragraph, and cut what the reader does not need.

## More depth, teaching from zero, a whole course or exam preparation

The same procedure scales; only the amount per step changes.

- **Detailed handout** (medium difficulty; on request, and the default for a written exam review): follows the lecture's formulas and derivations closely, with the key derivations written out (in derivation boxes where long), the course's own numbers worked by hand, and a second example where an idea is hard.
- **Teaching from zero:** start the storyline lower; missing prerequisites become steps of their own, in the lecture's notation. In chat, usually one step per turn, checking understanding before going on.
- **A whole course:** find the one question the course answers, and let each chapter solve the part the previous one could not. Materials are mapped as in [Course](course.md).
- **Exam preparation:** first check the verified syllabus for whether the course has exams at all; if not, prepare for its actual assessments. Build from the verified course scope and worked practice questions: the exact methods, shortcuts derived under their assumptions, and the one or two most relevant traps. Do not assume past coverage predicts the exam. Practice questions follow [Check](check.md#quiz-me).

## Homework in a lecture

When the student attached or asked for Homework, bring it into notes only where it sharpens a step, and do not reproduce a whole solution set unless that is the authorized task. Use it to show why a concept matters: what students must compute, compare, derive or explain. Notation mapping and labeling a question's origin follow [Solve](solve.md). Save a [Homework Map](../templates/homework-map.md) only when a reusable record helps.

## Coverage

Say in the chat reply, not in the document, which pages were actually reviewed; a lecture read in part is reported as such (states in [Course](course.md#progressive-verification-states)). Keep figure paths reproducible.
