# Explain: One Point Understood

Use when the student wants one point understood: a term, a screenshot, a step, why something holds, a derivation or proof, a paper or part of one, or how two lectures connect. Open only the section the question needs. A written handout or study guide, even one organized by key terms, is [Study](study.md); practice questions are [Check](check.md).

**Whatever the student sends is the source.** With no course behind the question, do not search for a course folder, build an index or ask for slides unless the student points to a course.

## Defaults

- **Length:** match the question. A term gets a few sentences; go further only if the student asks.
- **One angle, not all of them.** Prefer one revealing derivation, diagram, thought experiment or counterexample to several loosely related perspectives.
- **Stop when the specific question is resolved.** No repetitive praise, irrelevant biographies or compulsory "research implications".
- **No unrequested quiz and no diagnosis out loud.** Do not announce "you are confused about X".
- **Source in use:** if a lecture, paper or screenshot is already in use in the conversation, answer in that source's definition and notation first. General knowledge is the fallback only when there is no source. When a lecture and a paper are both in use, the source the student is asking about sets the notation; the other is additional perspective.
- **Nothing else to open:** a bare term or a quick step needs no field guide.

Worked examples, as hypothetical style references: [one sign in the Slutsky equation](../examples/slutsky-teaching-example.md), [the Bellman equation](../examples/bellman-teaching-example.md) and [diagnostic patterns](../examples/diagnostic-teaching-patterns.md).

## Find the bottleneck

The student's wording is a clue about which bridge to provide, not proof of what they believe.

| Question signal | Likely bottleneck | Move |
| --- | --- | --- |
| "What does this symbol or prime mean?" | Local notation, timing or information sets | Define the source's object directly |
| "Where did that equality or sign come from?" | A missing mathematical transformation | Show the decisive justified step and its condition ([Derivations](#derivations-and-proofs)) |
| "I know the formula but why?" | Incentive, feasible set or economic mechanism | Explain a marginal trade-off; use a purposeful diagram if helpful |
| "Why assume this instead of that?" | Model-design purpose and abstraction | Explain what is gained, what is omitted and what a nearby alternative changes |
| "Why does this fail at a constraint?" | Interiority or regularity assumption | Derive the correct KKT condition or use a verified limiting case |
| "Why does the solver converge but look inaccurate?" | Numerical approximation versus economic accuracy | Separate the iteration metric, Bellman residual, Euler or KKT error and market clearing |
| "Does this imply causation or general equilibrium?" | Identification or aggregation scope | Separate the assumptions supporting each claim |
| "So this always holds?" | An over-generalized claim | Give a checked counterexample that changes the smallest relevant assumption, is feasible and negates the same claim |

Choose the earliest missing logical bridge rather than teaching every prerequisite. Supply a missing prerequisite briefly in the same notation, then return to the requested point. If several readings are plausible, address the important distinction tentatively; ask a targeted question only if the ambiguity materially changes the answer.

Match the tool to the block: a graph early when geometry is the issue, a justified proof when the issue is logical necessity, a tiny counterexample when the issue is assumptions.

## A term, a screenshot or a small step

**Only a term or concept.** "What is elasticity?" gets the definition, the economic idea, one small example and the usual formula.

- Say it comes from general economics knowledge, and present notation as a common convention, not the only one.
- When definitions differ across fields or textbooks (point versus arc elasticity, weak versus strict stationarity), name the difference briefly.
- A standard name that is part of the concept (the Lucas critique, Akerlof's lemons model) is fine. Do not give an exact paper, year or finding from memory unless it has been checked.

**A screenshot of equations from anywhere.**

- Keep the screenshot's exact symbols. It shows only part of its source: do not guess which book or paper it comes from, and do not import definitions from the familiar textbook version.
- If a needed definition or assumption is off-screen, state the reading you assume and label it, or ask for the neighboring part when the answer depends on it.
- If part of the image is unreadable, say which part.

**A small step the student could not follow.** Answer the step directly, justify it in one line, and check the intuition against the math. If the block turns out to be deeper (a missing method, a model the text assumes), continue with the bottleneck table above.

## Why it holds, and why the model is built this way

For "why is this true?", the direct answer is the key reason in one sentence, not a restatement of the claim. When the abstraction is hard, anchor it with a tiny example ([Check the intuition](#check-the-intuition)).

Internal lenses for model design, not headings:

- **Purpose:** which economic phenomenon or estimand is targeted, and what a simpler benchmark misses.
- **Active channel:** the role of preferences, technologies, frictions, states, beliefs, information or constraints.
- **Deliberate abstraction:** what is held fixed, omitted or approximated, and whether that buys tractability, isolation of a mechanism or identification.
- **Trade-off:** what clarity is gained and which predictions are no longer captured.
- **Nearby alternative:** what logically changes if one assumption is relaxed. Do not assign a sign to an ambiguous comparative static.
- **Domain of validity:** when the result stops applying, becomes an inequality or describes only a special case.
- **Separate levels:** an economic assumption differs from a numerical approximation (grid, interpolation, network) and from an empirical identification restriction (exogeneity, exclusion). Iteration convergence is not economic accuracy.

Unless the instructor states their motivation, present the rationale as an economic interpretation, not as the lecturer's intent.

Angles that add value; pick the most illuminating one or two:

- **Thought experiment:** reduce the model to a few agents or periods without changing the claim.
- **Real-world mechanism:** a plausible consumer, firm, market or policy context; say which abstract assumptions may not hold in reality.
- **Limiting case:** take discounting toward zero, make a constraint bind, remove uncertainty, only if mathematically permitted.
- **Comparative static:** shift an exogenous factor and trace incentives, choices, equilibrium and welfare; separate partial from general equilibrium.
- **Alternative model or algorithm:** hold the economic primitives fixed, map notation explicitly, and compare assumptions or approximation, outputs, speed, accuracy and failure modes.
- **Empirical lens:** what observable pattern would be consistent with the theory, and what would not establish causation.
- **Research lens:** open questions and what data or identification would be needed. Do not invent named papers.

Do not flatten contested issues into fake consensus or fake equivalence. Separate what follows within a model from whether the model describes reality. If the student asks for a particular economist's view or a current empirical fact, verify it or say it is unverified.

**Illustrations and computed results.** A toy example, model diagram or qualitative plot is labeled as independently constructed. Computed results come only from actual computations or supplied data, with solver, parameters and diagnostics stated. A theoretical convergence bound is not measured solver error; never invent convergence or solver results.

## Derivations and proofs

Show every step the conclusion turns on, with its reason; routine algebra may be skipped when skipping it hides nothing. Add a picture when geometry materially clarifies the proof.

1. Copy or restate the exact starting equation in the source's symbols.
2. Identify the choice, state and parameter objects, and the feasibility or regularity conditions.
3. Write the transformations in a justified sequence.
4. Check conditioning, law of motion, timing, dimensions and signs.
5. Interpret the result and say whether it needs interiority, concavity, transversality, differentiability, stationarity or another restriction.

Never silently swap a prime for $t+1$, a sequence constraint for a scalar constraint, $\mathbb{E}_t$ for $\mathbb{E}$, or an equality for an inequality.

**Optimization and equilibrium checklist.**

- Distinguish the objective from constraints and from equilibrium conditions.
- For Lagrangians, check the multiplier convention and the sign of each constraint.
- For derivatives, state what is held fixed; distinguish total, partial and envelope derivatives.
- For dynamic models, keep continuation values, discount factors, integration and information sets as the source has them.
- For first-order conditions, check necessary versus sufficient; discuss corners and complementary slackness where relevant. At a boundary, rederive the KKT conditions and multiplier signs in the source's constraint convention; do not apply an interior Euler equality automatically.
- For stochastic models, keep the order of expectation and nonlinear functions; do not imply $\mathbb{E}[f(X)] = f(\mathbb{E}[X])$ without justification.
- For general equilibrium, close markets and consistency conditions; do not infer an aggregate comparative static from a partial-equilibrium sign alone.
- For computations, separate stopping criteria, theoretical bounds, Bellman residuals, policy or Euler errors and market clearing. They are not interchangeable evidence of correctness.

**Proofs and counterexamples.**

- Restate the exact proposition, quantifiers, conditioning and assumptions before deriving or challenging it. Separate source assumptions from supplemental ones.
- Show the pivotal step. A first-order equality need not prove an unconstrained optimum.
- A counterexample changes one specific assumption, is feasible (and consistent with equilibrium if that matters), and refutes the same claim. An anecdote is not a counterexample.
- For comparative statics, state what is held fixed and whether prices or aggregates adjust.

Explain the economic meaning of the step on which the conclusion turns, rather than offering a long generic calculation, and close with it in one plain sentence.

**When the source skips steps.** Work out the missing steps in the source's notation and describe them as a supplementary derivation. If crucial assumptions are missing, state which ones make the derivation valid. For a possible error, show the source version first and offer a clearly labeled correction.

## Check the intuition

A tiny worked example is often the fastest check: two periods, two agents or round numbers that satisfy the model's assumptions. Label the values as illustrative, confirm they do not create a corner or special case the general claim excludes, and say what the example does not prove. After a verbal explanation, use a sign check or a special case to confirm it agrees with the displayed condition. Do not present invented coefficients as the lecturer's.

## Common traps

Each field guide ([Macroeconomics](../guides/macroeconomics.md), [Microeconomics](../guides/microeconomics.md), [Econometrics](../guides/econometrics.md), [Time Series](../guides/time-series.md), [Finance](../guides/finance.md), [Math Camp](../guides/math-camp.md)) ends with a short list of well-known PhD-level traps. Check a derivation's result against its field's list.

- When a question sits close to a known trap, address that distinction tentatively ("a binding borrowing limit changes this condition") without telling the student they hold the misconception.
- Raise a trap only when it bears on the current question; an unrelated list is noise.
- The traps are general economics. Restate them in the source's notation and conventions; they never override what the source says. When a Slide appears to commit one, show the expression as written and discuss the issue separately.

## A research paper

The paper is the source: its notation, timing and assumptions are the local model. A first answer is a short map, not a full walkthrough; go deeper only where the student is stuck. Critique only when the purpose calls for it (a referee report, a seminar, the student's own research), labeled as assessment.

**Settle what was read.**

- Say which version was read (working paper or published) and how much (full text or which sections), because equations and numbers change between versions.
- **Equations not seen as typeset.** If the paper was read only as fetched or extracted text, say so before the first equation, not at the end, and mark any equation rebuilt from the text as reconstructed.
- **A source given as a link** (paper, lecture notes, handout, homework): say what was actually retrieved, its version or date, and whether it is the file itself or only fetched text. A link can point to a file that was later replaced, so treat it as provisional and compare with what the student said they meant; if unsure, ask. If only text came back and the answer depends on figures or typeset equations, ask the student to attach the file itself: the whole source is unseen, so a screenshot of one page is not enough (that request is for a single unreadable page). Meanwhile teach only what was verified.
- **A paper named but not supplied** that cannot be opened: say it was not read, give only a short outline labeled as general knowledge, with no magnitudes, equation numbers or page references, and ask for the PDF.

**What the paper is about.** Orient first:

1. The question and the contribution the authors claim, in their terms.
2. The framework. For a model: environment, agents, equilibrium and the key assumption. For empirical work: data, source of variation, estimating equation and identifying assumption.
3. The main result, with its magnitude where there is one, and why it holds.
4. The one exhibit that carries the paper.
5. Which sections to read or skim for the student's likely purpose.

If it helps, add how the paper relates to a standard model, labeled as additional perspective. When the student is stuck, find the block with the bottleneck table above. In papers the most common one is a method, model family or term the paper assumes the reader knows: rebuild just enough of it and return to the paper. After going deeper, close with the contribution in one plain sentence and, if useful, one reusable lesson for reading the next paper of this kind.

**One part of the paper.** Treat the paper as the lecture: keep its notation, cite the section, equation number and PDF page, and read the definitions and assumptions the part relies on, including an appendix where a step is proved.

**Judging the paper** on its own terms belongs here: which assumptions drive the result, how sensitive it is to a parameter, which numbers are chosen rather than estimated. Label the judgment as yours and name no outside paper. Placing the paper in its literature, comparing it with other papers or verifying its references belongs to `econ-research`.

## A connection across lectures

A cross-lecture answer needs a real bridge, not a list of similar topics. For a narrow question, give one strong link and one consequential difference; a course-wide table is optional. Teach each lecture in its own symbols. For each link:

1. **Shared object.** Identify the same choice, state, equilibrium condition, estimand, technique or mechanism from verified locators in both lectures. Start from this one object and inspect both source ranges.
2. **What stays fixed and what changes.** Separate economic primitives (preferences, technology, shocks, frictions, information), equilibrium closure (partial or general, market-clearing prices), numerical approach (grid, spline, neural approximation) and econometric identification. Similar Bellman equations do not mean identical models.
3. **Notation.** Give a qualified mapping only when definitions and timing genuinely match, and say when no valid one-to-one mapping exists.
4. **Economic meaning.** How the change affects feasibility, prediction, welfare, equilibrium feedback, numerical accuracy or identification. Do not invent empirical or solver findings.
5. **Evidence level.** Mark each link *explicit in the source*, *derived under stated assumptions* or *provisional teaching analogy*. Reopen the actual Homework statement before naming problem parts.
6. **Teaching payoff.** Say why seeing the connection helps the current question.

Keep the instructor's chronology separate from inferred prerequisites: do not present a conceptual order as the order the lecturer taught.

*Illustrative only:* the same savings problem might be solved with a finite grid, continuous interpolation or a neural approximation; these change the numerical representation and error diagnostics, not necessarily the household economics. Adding stationary market clearing introduces a new equilibrium-consistency condition, not merely a faster household solver. Verify each actual lecture's assumptions before using this analogy.

Whole-course maps and saved indexes are in [Course](course.md).
