# Study: a Lecture, a Course or a Topic Learned as a Whole

Use for lecture notes, a handout, a study guide or handbook, exam preparation, or teaching a topic from zero. The student wants to learn a whole block, not one point.

## Defaults

- **Reader:** new to the topic but with the course's prerequisites, unless the user names another reader. They must be able to follow the document alone, start to finish.
- **Depth: the big idea first.** The reader should come away knowing what each idea is for, how it works and when it applies. Keep the few formulas needed to state the idea and do the task, each explained in words; derivations are short or left out. Use many figures and tiny hand examples, and short paragraphs. A detailed handout (below) is made on request, and is the default for a written exam review.
- **Length:** no target, for a lecture or a whole course.
- **Order:** the instructor's order across chapters; inside a chapter, the order a newcomer can follow. No chapter opens with a formula or a theorem.
- **Several lectures:** one connected guide, one chapter per lecture. Separate handouts per lecture only on request.
- **Included:** Homework only when the student attached it or asked for it; extensions only when relevant. No fixed chapter or section list.
- **As a file:** only when asked. Follow the [requested documents default](../SKILL.md#defaults); use XeLaTeX for the Chinese notes template.

## Write for understanding

**The job is to make the reader understand, not to write a book.** Notes, a handout or a study guide are not a summary, an overview or a glossary of "term: meaning, formula, example" entries. Build a sequence of steps with connecting parts: each step uses only what earlier steps built. When a rule below would add length without adding understanding, skip it. The guarantees decide what is said, not how it is taught: they keep symbols and facts exact, but the order, examples and depth follow this page, not the lecture's layout.

**Plan before writing.**

1. Verify the source's notation, timing, assumptions and version ([Reading sources](../guides/reading-sources.md)).
2. **Name the task, then the storyline.** In one sentence, state what the reader will be able to do after reading. Then write the storyline in a few sentences: the question the material answers and the chain of ideas leading to the answer. A step is a core idea on the storyline, not every term; a lecture usually has a handful. Drop ideas off the chain, or put them in a short aside at the end.
3. For each step, note what it needs from earlier steps and the likeliest misconception. If it needs something not yet built, a step is missing.
4. **Pick one main example** and carry it through. Prefer one the course already uses (its data, output or worked example), including where the course applies it to a later topic. Switch only when the main example lacks a feature the chapter needs, and say why in one sentence. When a lecture is built around its own example, that example leads its chapter.
5. Pick the figures that show the mechanism ([Figures](../guides/figures.md)).

**Write each step.**

1. **Problem, idea, worked example, picture, formula, meaning.** Open with the problem in plain words. Give the idea that solves it. Work it on a tiny case by hand (the main example, or a few numbers labeled illustrative) and show the picture. Then the formula, each symbol explained in words, and what it means and when it holds. A proof starts from the assumptions it uses. Simplify the wording, never the result: every condition the result needs stays. *Hypothetical:* "Today's return was high. Does that say anything about tomorrow's?" comes before $\rho_k = \gamma_k / \gamma_0$. A whole step written this way: [a gist-first step](../examples/study-step-example.md).
2. **Define every term and symbol at first use** in one plain sentence. Never use a term defined later.
3. **Place each figure beside its explanation:** right after the paragraph that first discusses it, with the caption stating the takeaway. Keep equations, words and figures in the same step. In TeX, see [Deliver a file](deliver-file.md#write-the-tex).
4. **Label by layout, explained once** at the start: unmarked text follows the lecture and explains it; longer algebra goes in a marked derivation box right after the step; an Aside box holds what is added off the storyline (a textbook variant, an outside result). The notes templates define `derivation`, `aside`, `\notesmark` and `notescheck`.
5. **An error in the lecture:** the text uses the corrected form, marked with a footnote mark; a short Notes check at the end of that chapter gives the lecture's form, the correction and the reason. Correct only what is checked; when unsure, keep the lecture's form and list it as a question.

**Connect the steps.**

- **At the start,** one roadmap: the question, the steps posed as questions, and what the reader will be able to do. For several lectures, make it a one-page visual map or table: each lecture, its question, its example and how it leads to the next; combine a course overview diagram into it, never as a second opening figure. Do not repeat a roadmap box at the start of each chapter.
- **Between steps,** a connecting passage: what the last step left open and how the next answers it. If two steps could swap without changing a word, the connection is missing.
- **Check-yourself questions:** two or three, each changing one parameter or assumption and asking which step changes and why, with short answers after all of them. They close each chapter of a guide, or come before the recap of a single handout.
- **At the end,** a recap that shows how the steps fit together, so the reader can retell the story, plus the one limitation that matters.

**Check as the newcomer.** Read the draft start to finish. Fix any term used before it is defined, step that needs something not yet built, swappable steps, figure away from its paragraph, or step that ends without meaning. Cut what the reader does not need. Confirm the central claim under the stated assumptions; in a file, check the rendered pages.

## More depth, teaching from zero, a whole course or exam preparation

The same procedure scales; only the amount per step changes.

- **Detailed handout** (medium difficulty; on request, and the default for a written exam review): follows the lecture's formulas and derivations closely, with the key derivations written out (in derivation boxes where long), the course's own numbers worked by hand, and a second example for the one or two hardest ideas.
- **Teaching from zero:** start the storyline lower; missing prerequisites become steps of their own, in the lecture's notation. In chat, teach one step per turn and end it with one variant question.
- **A whole course:** find the one question the course answers, and let each chapter solve the part the previous one could not. Materials are mapped as in [Course](course.md).
- **Exam preparation:** first check the verified syllabus for whether the course has exams at all; if not, prepare for its actual assessments. Build from the verified course scope and worked practice questions: the exact methods, shortcuts derived under their assumptions, and the one or two most relevant traps. Do not assume past coverage predicts the exam. Practice questions follow [Check](check.md#quiz-me).

## Homework in a lecture

When the student attached or asked for Homework, bring it into notes only where it sharpens a step, and do not reproduce a whole solution set unless that is the authorized task. Use it to show why a concept matters: what students must compute, compare, derive or explain. Notation mapping and labeling a question's origin follow [Solve](solve.md). Save a [Homework Map](../templates/homework-map.md) only when a reusable record helps.

## Coverage

Say in the chat reply, not in the document, which pages were actually reviewed; a lecture read in part is reported as such (states in [Course](course.md#progressive-verification-states)). Keep figure paths reproducible.
