# Study: a Lecture, a Course or a Topic Learned as a Whole

Use for lecture notes, a handout, a study guide or handbook, exam preparation, or teaching a topic from zero. The student wants to learn a whole block, not one point.

## Defaults

- **Reader:** new to the topic but with the course's prerequisites, unless the user names another reader. They must be able to follow the document alone, start to finish.
- **Opening:** the question the material answers, not its result. Results come in the steps and the recap.
- **Length:** no target, for a lecture or a whole course. Cut repetition and material off the storyline; never cut a worked example, the picture of a mechanism or a bridge between chapters.
- **Depth: the big idea first.** By default the reader should come away knowing what each idea is for, how it works and when it applies, not how every formula is derived. Each step keeps the few formulas the reader needs to state the idea and do the target task, each explained in words; derivations are short or left out, and the full ones come only in a detailed handout (below). Simplify the wording, never the result: every condition the result needs stays (for example, "purely nondeterministic" in a representation theorem). A hypothetical step written this way: [a gist-first step](../examples/study-step-example.md).
- **Pictures and hand examples:** generous. Give each core idea a figure where one can show it, and work it on a tiny case with a few numbers the reader can check by hand (labeled illustrative when not from the course). Keep paragraphs short.
- **Order:** the instructor's order across chapters; inside a chapter, the order a newcomer can follow. No chapter opens with a formula or a theorem, at any depth.
- **Several lectures:** one connected guide, one chapter per lecture, driven by one question and one main example (Plan step 4). Separate handouts per lecture only on request.
- **Included:** Homework only when the student attached it or asked for it; extensions only when relevant. No fixed chapter or section list.
- **As a file:** only when asked. Follow the [requested documents default](../SKILL.md#defaults); use XeLaTeX for the Chinese notes template.

## Write for understanding

**The job is to make the reader understand, not to write a book.** Notes, a handout or a study guide are not a summary, an overview or a glossary of "term: meaning, formula, example" entries. Build a sequence of steps with connecting parts: each step uses only what earlier steps built. When a rule below would add length without adding understanding, skip it.

**The guarantees decide what is said, not how it is taught.** Symbols, conditions and source facts stay exact and nothing is invented, but they never turn a handout into a copy of the lecture: the order, the examples and the depth of each step follow this page.

**Plan before writing.**

1. Verify the source's notation, timing, assumptions and version ([Reading sources](../guides/reading-sources.md)).
2. **Name the task, then the storyline.** In one sentence, state what the reader will be able to do after reading: a concrete task, such as computing one step by hand or telling two methods apart on the same problem. Then write the storyline in a few sentences: the question the material answers and the chain of ideas leading to the answer. A step is a core idea on the storyline, not every term; a lecture usually has a handful. Drop ideas off the chain, or put them in a short aside at the end.
3. For each step, note what it needs from earlier steps and the likeliest misconception. If it needs something not yet built, a step is missing.
4. **Pick one main example** and carry it through as many chapters as it fits.
   - Prefer one the course already uses (its dataset, software output or worked example); construct one only when the course has none, and label it illustrative.
   - Before switching, check whether the course itself applies the main example to the chapter's topic; if it does, use that.
   - Switch only when the main example lacks a feature the chapter needs (seasonality, an intervention, a second series), again preferring a course example. Say in one sentence what the main example lacks and what the new one adds, and return to the main example when it fits again.
   - When a lecture is built around its own example (most of its derivations, figures or results rest on it), that example leads the chapter even if the main one fits; the main example appears in one short paragraph for comparison, and the roadmap names both. When the lecture's example is incidental, keep the main example and point to the lecture's in one line.
5. Pick the figures that show the mechanism ([Figures](../guides/figures.md)).

**Write each step.**

1. **Problem, idea, worked example, picture, formula, by default.** Open with the problem the reader cannot yet solve, in plain words. Give the idea that solves it. Work it by hand on a tiny case: from the main example, or a few illustrative numbers. Show the picture, where one helps. Give the formula last, with each symbol explained in words and only the steps the reader needs to use it. Close with what it means and when it holds. Inside a chapter, change the order only when the material needs it: a proof starts from the assumptions it uses; a mechanism may start from its picture. Longer algebra goes in a marked derivation box right after the step; the text keeps the steps a newcomer needs to follow the argument. *Hypothetical:* "Today's return was high. Does that say anything about tomorrow's?" comes before $\rho_k = \gamma_k / \gamma_0$.
2. **Define every term and symbol at first use** in one plain sentence. Never use a term defined later. Supporting terms get that one line and no example; a prerequisite term gets a half-sentence reminder.
3. **Place each figure beside its explanation:** right after the paragraph that first discusses it, with the caption stating the takeaway. Keep equations, words and figures in the same step, not split into "intuition", "derivation" and "figure" parts. Never point to a figure in another section; redraw it or move the discussion next to it. In TeX, see [Deliver a file](deliver-file.md#write-the-tex).
4. **Label by layout, explained once.** One sentence at the start says the convention: unmarked text follows the lecture, a derivation box holds what is derived from it, and an Aside box holds what is added (a textbook variant, an outside result, an analogy, illustrative numbers). No other source labels in the text. In TeX, the notes templates define `derivation`, `aside`, `\notesmark` and `notescheck`.
5. **An error in the lecture: the text uses the corrected form, marked.** Put a footnote mark beside the corrected expression; no colored text. Each chapter ends with a short Notes check listing, for each mark, the lecture's form, the correction and the reason. Mention it in the text only when it would confuse the reader (for example, coefficients that make the example nonstationary). Correct only what is checked, by derivation or by the source elsewhere; when unsure, keep the lecture's form and mark it as a question in the Notes check.
6. **Use a table or diagram where a comparison is the point:** models, methods or cases side by side (for example, what each model predicts in the same case), placed where the comparison is made.

**Connect the steps.**

- **One roadmap, at the start of the document:** the question, the steps posed as questions, and the task the reader will be able to do. In a long document it also serves as the table of contents. For a multi-lecture guide, make it a one-page visual map or table: each lecture, the question it answers, the example it uses and how it leads to the next. This is the only opening: when the course has its own overview diagram, combine it with the chapter table on that one page, never as a second opening figure. Do not repeat a roadmap box at the start of each chapter.
- **Between steps,** a connecting passage: what the last step left open and how the next answers it. If two steps could swap without changing a word, the connection is missing.
- **Check-yourself questions,** in every handout: two or three variants of the task, each changing one parameter or assumption and asking which step changes and why (the idea, not a derivation the text left out), with short answers after all of them. In a multi-chapter guide they close each chapter, with its key idea in one or two sentences and a bridge to the next chapter; in a single handout they come before the recap.
- **One recap, at the end of the document,** that shows how the steps fit together, so the reader can retell the story, plus the one limitation that matters. Link another lecture ([Connect](explain.md#how-do-these-connect)) where it helps.

**Check as the newcomer.** Read the draft start to finish. Fix any term used before it is defined, step that needs something not yet built, swappable steps, figure away from its paragraph, or step that ends without meaning. Cut what the reader does not need: examples after minor terms, derivation steps nobody would miss, repeated paragraphs, background off the storyline, boilerplate captions, status chatter. Then solve one check-yourself variant using only the text: every step it needs must be in the text or its derivation box; if one is missing, add it there, not to the answer. Confirm the central claim under the stated assumptions; in a file, check the rendered pages.

## More depth, teaching from zero, a whole course or exam preparation

The same procedure scales; only the amount per step changes.

- **Detailed handout** (medium difficulty; on request, and the default for a written exam review): follows the lecture's formulas and derivations closely, with the key derivations written out (in derivation boxes where long), the course's own numbers worked by hand, and a second example for the one or two hardest ideas.
- **Teaching from zero:** start the storyline lower; missing prerequisites become steps of their own, in the lecture's notation. In chat, teach one step per turn and end it with one variant question; go on when the student's answer shows the step is understood, checking it as in [Check](check.md).
- **A whole course:** find the one question the course answers, and let each chapter solve the part the previous one could not. The opening roadmap is the course map; materials are mapped as in [Course](course.md).
- **Exam preparation**, in chat or as a written review (a written review is a detailed handout, above): first check the verified syllabus or instructor materials for whether the course has exams at all; if it has none, say so and prepare for its actual assessments (problem sets, presentation, report). Build it from the verified course scope and worked practice questions: the exact methods, shortcuts derived under their assumptions, and the one or two traps most relevant to the covered material. Do not assume past coverage predicts the exam. Practice questions follow [Check](check.md#quiz-me).

## Homework in a lecture

When the student attached or asked for Homework, bring it into notes only where it sharpens a step, and do not reproduce a whole solution set unless that is the authorized task.

1. Link the problem to its lecture: task or part, source locator, linked model or equation, the skills tested and the economic question. Homework date and scope are evidence about the course, not the whole syllabus. Save a [Homework Map](../templates/homework-map.md) only when a reusable record helps (onboarding, exam preparation).
2. Use it to show why a concept matters: what students must compute, compare, derive or explain. Notation mapping and labeling a question's origin follow [Solve](solve.md).

## Coverage

Say in the chat reply, not in the document, which pages were actually reviewed; a lecture read in part is reported as such (states in [Course](course.md#progressive-verification-states)). Keep figure paths reproducible; a [Figure Index](../templates/figure-index.md) of source figures only when it helps or the student asks.
