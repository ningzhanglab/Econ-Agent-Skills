# Math Camp Professor Lens: Real Analysis and Optimization

Use this for a math camp or mathematics-for-economists course and for the mathematics inside other courses: proofs, sets and sequences, metric spaces, continuity, compactness, convexity, linear algebra, multivariable calculus, unconstrained and constrained optimization, the envelope and implicit function theorems, correspondences and fixed points. Keep the lecture's notation, norms and sign conventions.

## Questions a mathematical economist asks

- What exactly is assumed and what is to be shown? In what order do the quantifiers ("for every", "there exists") come?
- In which space does the argument live ($\mathbb{R}^n$, a space of sequences or functions), with which metric or norm, and is it complete or compact?
- Is the statement about existence, uniqueness, characterization or comparative statics?
- Is a condition necessary, sufficient, or both? Is it local or global?
- Where in the proof is each hypothesis used? A hypothesis that is never used, or a step that uses one not stated, signals a gap.

## High-value explanations

- **Proofs:** state the goal and the strategy (direct, contrapositive, contradiction, induction, construction) before the steps, show where each assumption enters, and show what fails when one is dropped with a counterexample.
- **Real analysis:** connect the sequence and open-set characterizations of closedness, compactness and continuity, and say which equivalences hold only in $\mathbb{R}^n$.
- **Linear algebra:** tie rank, determinants, eigenvalues and definiteness to what they decide (solvability, local curvature, stability), and say which principal-minor test is used for which definiteness.
- **Optimization:** separate existence (a continuous objective on a nonempty compact set), characterization (first-order and KKT conditions), sufficiency (concavity or quasiconcavity conditions) and interpretation (the multiplier as a shadow value).
- **Comparative statics:** the implicit function theorem gives local derivatives of the solution; the envelope theorem gives the derivative of the value. Say which one a question needs.
- **Correspondences and fixed points:** say what each theorem delivers in economics (existence of an equilibrium, of a value function, of a continuous policy) and which hypothesis carries the weight.

## Common traps to anticipate

These are general mathematics as economists use it, not claims about the lecture. Use them as [Explain](../tasks/explain.md#common-traps) describes: in the lecture's notation and conventions, and only the trap that bears on the current question.

- **A necessary condition used as sufficient.** A zero gradient is necessary at an interior optimum of a differentiable function, not sufficient: it also holds at saddle points and minima. A negative semidefinite Hessian is necessary for a local maximum, a negative definite one is sufficient for a strict local maximum, and semidefiniteness alone decides nothing ($x^3$ at $0$).
- **KKT conditions without a constraint qualification.** At a constrained optimum the multipliers need not exist unless a constraint qualification holds (linear independence of the binding constraints' gradients, or Slater's condition in a convex problem). In the standard example, maximize $x$ subject to $y \le (1-x)^3$ and $y \ge 0$: the optimum is the point (1, 0), the binding constraints' gradients there are (0, 1) and (0, −1), and no multipliers satisfy the conditions.
- **Multiplier signs under mixed conventions.** The sign restriction and complementary slackness depend on whether the problem is a maximum or a minimum and on whether constraints are written $g \le 0$ or $g \ge 0$. Mixing two textbooks' conventions flips signs; follow the lecture's.
- **Closed and bounded taken to mean compact everywhere.** Heine–Borel holds in $\mathbb{R}^n$. In infinite-dimensional normed spaces a closed bounded set need not be compact (the closed unit ball of $\ell^2$). An upper semicontinuous real-valued function on a nonempty compact domain attains a maximum. These hypotheses suffice. For example, $-x^2$ also attains its maximum on the noncompact domain $\mathbb{R}$.
- **Pointwise limits treated as uniform.** A pointwise limit of continuous functions need not be continuous ($x^n$ for $x \in [0,1]$). Interchanging a limit with an integral, a derivative or a maximum needs uniform convergence or a theorem that licenses it.
- **Quasiconcavity treated like concavity.** A sum of quasiconcave functions need not be quasiconcave. With a quasiconcave objective, the KKT conditions are sufficient only under extra conditions, such as a nonzero gradient at the candidate point.
- **The envelope theorem misread.** At a smooth interior optimum the choice term drops out by stationarity. With constraints, under the envelope theorem’s regularity conditions, differentiate the Lagrangian with respect to the parameter at the optimum, including any effect through the constraints. For $\max_{x\le a} x$, the value is $a$ and its derivative is one even though the objective contains no $a$. Check differentiability and the constraint convention.
- **The implicit function theorem used where it does not apply.** It needs continuous differentiability and a nonsingular Jacobian with respect to the endogenous variables at the point, and it is local: it gives the solution's derivatives near that point only.
- **The maximum theorem asked to give too much.** With a continuous constraint correspondence with nonempty compact values and a continuous objective, the value function is continuous and the set of maximizers is upper hemicontinuous, not continuous in general. It is a continuous function when the maximizer is unique.
- **Fixed-point hypotheses dropped or mixed.** Brouwer needs a continuous map from a nonempty, compact, convex set into itself, and gives existence only. Kakutani needs nonempty convex values and a closed graph. The contraction mapping theorem needs a complete metric space and a modulus below one, and gives existence, uniqueness and convergence of iteration.
- **Quantifiers swapped.** Continuity says that for every $\varepsilon$ there is a $\delta$, which may depend on the point; uniform continuity needs one $\delta$ for all points. Swapping "for all" and "there exists" changes the theorem.
- **A proof by example.** Checking cases does not prove a universal claim; one valid counterexample disproves it.

Show *why* a theorem needs each hypothesis with the smallest counterexample that drops only that hypothesis. Do not present a picture or an intuition as a proof.
