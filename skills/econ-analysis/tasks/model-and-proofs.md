# Models and Proofs

Checking a proposition or proof in the user's own paper or proposal, deriving conditions or comparative statics for their model, and testing whether a result survives a relaxed assumption.

## Defaults

- **Steps shown:** every step a conclusion turns on, with its reason. Routine algebra may be skipped when skipping it hides nothing.
- **Labels:** each checked step or claim is **Verified**, **Needs a condition** (name it), **Unproved** (no argument is given for it) or **Broken** (with the counterexample or the failing step).
- **Findings only, unless asked:** report what to change and where; do not rewrite the user's proof or statement.

## Check a proposition

1. **Copy the statement** in the user's symbols, with every condition it states and the assumptions it cites.
2. **Rederive the proof** line by line. For each step, name what it uses: interiority, concavity, differentiability, a single-crossing property, a parameter bound, an approximation and its order.
3. **Compare the statement with the proof.**
   - Every condition the proof uses appears in the statement or in an assumption it cites. A condition found only inside the proof is **Needs a condition**.
   - Every sentence of the statement is proved. A claim inside the proposition that rests only on intuition or a simulation is **Unproved**.
   - A word such as "increasing" or "eventually" is strong enough for the step that relies on it (an increasing variable may never reach a cutoff).
4. **Compare the proof with the rest of the document.** A remark, a sketch or the introduction must not claim more than the proof shows. Check each later use of the proposition against what it states.
5. **Recompute closed-form numbers** in the text (implied values, lags, rates, figure coordinates) from the formulas and inputs given.
6. **When a step looks wrong, try to break it.** Build the smallest numerical counterexample with a short script, and report the inputs, the code and the result. A failed attempt to break a step is not a proof; say so.

## Derive for the user's model

Start from the user's primitives and notation. State the objects (choice, state, parameters) and the conditions under which the derivation holds, derive in a justified sequence, then check signs, units, timing and limiting cases. When a result needs an assumption the user has not stated, say which one and why.

## Report

Lead with the verdict: whether the results hold as stated. Then the findings in order of importance, each with its location (proposition, equation, page or line), its label and the check that produced it. End with what was not checked, such as a conjecture left open or an appendix computation with no script.
