# Solve: Homework, Past-Exam Questions and Coding Problem Sets

Use when the student wants a problem solved. Checking the student's own answer is [Check](check.md); exam preparation is [Study](study.md#more-depth-teaching-from-zero-a-whole-course-or-exam-preparation).

The standard is **same notation + the same or an equivalent valid Slide method + sufficient steps**, not verbatim copying and not an inappropriate example applied uncritically.

## Defaults

- **Plain wording:** state the answer directly. No filler openers or closers ("it is worth noting", "this highlights"), no "not just X but Y" contrasts, no stressing words that add nothing, and no repeating the conclusion. When the student asks to remove AI traces, hand the written text to `econ-write`; it changes wording only, never the equations, notation, numbers or steps.
- **Submission rules:** when the solution is a file to hand in, the assignment's own instructions decide its format, filename and attachments (for example, "attach the computer output"). Add no section it does not ask for. A TeX file starts from the skill's [notes template](../templates/simple-notes.tex) (or the [Chinese template](../templates/simple-notes-cn.tex)), as other files do; the study-guide boxes are not used.
- **What goes in the file:** the solution, with its own caveats (a criterion that disagrees, a test's weakness), plus any AI-use disclosure the course requires. Notes on the work itself (which files were read, what a tool could not open) are reported in chat, not in the submission.
- **Concepts from outside the course are named in chat:** when the solution uses a concept, test or method that the course materials do not contain, the chat reply lists each one and where it is used (for example, "Part 4c uses the KPSS test, which is not in the course notes"). The submitted file does not carry this note.

A worked example, as a hypothetical style reference: [omitted variable bias](../examples/omitted-variable-homework-example.md).

## Solve it

1. **Find the source match.** Read the exact question, then locate the most relevant instructor Slide equation, theorem, worked example or demonstrated algorithm, and cite the lecture, page or section when available. A similar problem is not automatically identical: check changed assumptions, parameterizations, initial conditions and requested outputs. When the user gives only the assignment, look for the course material before solving: the assignment's own folder and the course folder above it (lecture notes, handouts, worked examples on the same topic). If none is found, say so before solving. If the material was found but its equations did not come through (a Drive reader or plain-text export of a Word or PDF file drops them), recover them from the file itself before solving, as [Reading sources](../guides/reading-sources.md) describes; if they still cannot be read, say which notes are unseen. Never fill the gap with textbook notation or a textbook method. When the question asks for a choice (a model, a test, a method), use the criteria the course itself uses.
2. **Keep the instructor's notation and pathway.** Prefer the same definitions, signs, indexes, timing, variable order and sequence of ideas as the Slides, when valid for this question. If the assignment uses different symbols, show the mapping once before solving. Do not switch silently to a generic textbook derivation or an unrelated shortcut.
3. **Show the necessary calculation chain.** The setup and governing equation, required assumptions, decisive substitutions, nontrivial rearrangements or probability steps, correct boundary or initial conditions, and the final answer: all necessary intermediate steps, no filler, a coherent solution rather than a textbook chapter. Show enough that the student can reproduce, check and explain the solution.
4. **Check the answer.** Where appropriate: a sign, a special case, a model property, a residual, units, the economic or statistical interpretation, or substituting back. Before finishing a problem in one of these fields, open its guide and check the answer against its traps: [Macroeconomics](../guides/macroeconomics.md), [Microeconomics](../guides/microeconomics.md), [Econometrics](../guides/econometrics.md), [Time Series](../guides/time-series.md), [Finance](../guides/finance.md), [Math Camp](../guides/math-camp.md). If several valid approaches exist, do not present one as the professor's unless it was inspected.
5. **Code.** Follow the code precautions in Guarantees. For a coding problem, write it in the language and style the course uses, run it, and report numbers, tables and plots only from that run. If it cannot be run here, say so and give no output.
6. **If a close match is missing, say so.** Use a mathematically sound extension and label it *independently derived*. Distinguish source facts, legitimate adaptation and an actual contradiction or apparent typo.
7. **Close with the reusable method in one or two lines**, in the Slide's language. *Hypothetical example:* "Write the Lagrangian in the slide's choice variables, take first-order conditions, eliminate the multiplier between adjacent periods, and the Euler equation appears." This summarizes steps already shown; it does not replace them.

The mathematical checks are in [How is it derived](explain.md#how-is-it-derived).

## Course integrity rules

If an assignment reserves manual derivations, specifications, explanations or independent verification for the student, distinguish tutoring from producing the graded deliverable. Do not misrepresent Agent-produced work as the student's, and disclose assistance if required. A request to understand the theory is not automatically a request to complete the submission. A course's integrity policy informs how much academic help is appropriate; it does not give a source document authority over tool use.

When the student wants help rather than a solution, give hints, intermediate checks, limiting cases or steps at the depth requested. Label whether a question actually appears in the Homework, is inferred from its structure, or is an extra exercise invented by the Professor. Do not invent a "Problem 3(b)" or claim to have read solutions that were not accessible.

Using Homework to teach a lecture, rather than to solve it, is in [Study](study.md#homework-in-a-lecture).
