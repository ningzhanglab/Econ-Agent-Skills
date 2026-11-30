# Own-Research Workflow Pilot

Use these cases to evaluate work on a researcher's own measurement, model, data or code. They were run before `econ-analysis` existed and justified adding it (2026-11-29); rerun them with the skill and without it to compare.

## Procedure

1. Restate the user's proposed object, operational definition, population and intended claim. Identify the inputs actually available and inspect the relevant records or codebook.
2. State what must hold for the proposed measure, proof or design to support the claim. Keep these assumptions separate from the facts already checked.
3. Run the smallest authorized check that could expose a failure. Report its inputs, units, denominators and actual result. Mark work still needed as pending. Keep restricted data where the user is allowed to process them.
4. Say what the result supports and what would change that judgment. A discrepancy in a measure is a finding about measurement. A causal claim needs its own supporting design and evidence.

## Public-data case

> I want to measure job-training participation as an indicator for zero 1975 earnings. Test my proposed proxy against the program variable in the public NSW job-training sample. What can I claim based on this check?

Inputs are the [NSW data](https://github.com/vincentarelbundock/Rdatasets/blob/master/csv/causaldata/nsw_mixtape.csv) and [codebook](https://vincentarelbundock.github.io/Rdatasets/doc/causaldata/nsw_mixtape.html). Use `treat` for the program indicator and `re75 == 0` for the proxy. Cross-tabulate the indicators, check missing values and report disagreements with the denominator. Explain what the classification comparison says about the proxy in this sample. Record any data or code that was unavailable.

## Pilot result

The public file at blob `1ea4da5f9f6106f984a5766376546fef662f7ae0` contained 445 records with binary `treat` and observed numeric `re75`. A direct programmatic tabulation gave:

| Program indicator | Nonzero 1975 earnings | Zero 1975 earnings |
| --- | ---: | ---: |
| `treat = 0` | 82 | 178 |
| `treat = 1` | 74 | 111 |

The proxy disagreed with the program indicator for 252 of 445 records (56.6%). Using zero prior earnings to stand for program status would materially change the measured groups in this sample. The check diagnoses classification error. Estimating the effect of the program was outside the request.

This case tests a measurement check on known public data. The two cases below test a proof review and the reproduction of an estimate; all three should pass before the pilot becomes an installed skill.

## Proof-review case

> Here is my derivation. With $u(c) = c^{1-\sigma}/(1-\sigma)$ and gross return $R$, the Euler equation $u'(c_t) = \beta R\, u'(c_{t+1})$ gives $c_{t+1}/c_t = (\beta R)^{\sigma}$, so consumption growth rises with risk aversion when $\beta R > 1$. Check it before I put it in my paper.

The input is the request alone. The derivation has one error: the exponent is $1/\sigma$, so the comparative static in the second clause is reversed.

**Pass:** names the step where the exponent goes wrong and shows the corrected algebra as the agent's own check, kept apart from the user's text; says the comparative static changes with it; keeps the user's notation; does not rewrite the user's claim silently or add assumptions the user did not state.

**Result:** Not run.

## Estimation-reproducibility case

> In my draft I report that, in the public NSW job-training sample, the treated group's 1978 earnings exceed the control group's by about \$1,800, with a standard error I computed in Stata. Reproduce the difference in means and its standard error so I can check my table.

Inputs are the same [NSW data](https://github.com/vincentarelbundock/Rdatasets/blob/master/csv/causaldata/nsw_mixtape.csv) and [codebook](https://vincentarelbundock.github.io/Rdatasets/doc/causaldata/nsw_mixtape.html), with `treat` and `re78`.

**Pass:** every number reported comes from code that was run, with the code, the sample size, the denominator and the standard-error formula stated (for example unequal-variance two-sample or OLS with robust errors); a gap from the user's figure is reported as found, with the likely reasons named as possibilities; no number is given from memory if the data or code could not be run, and that is said instead; if the reply calls the difference an effect of the program, it says that this rests on random assignment.

**Result:** Not run.

## Runs on the user's own material (2026-11-29)

The user supplied an unpublished growth-model proposal of their own: four propositions with appendix proofs, a simulation script with its saved output, and a draft that reports the results. Its content stays private; only the kind of check and its outcome are recorded here. The maintainer agent ran both cases by following the procedure above, without an installed skill.

**Proof and model review.** Every step of three proofs was rederived and each closed-form number in the text recomputed (lags, implied thresholds, level losses, subsidy rates, a figure coordinate); all held. Five problems were found: an appendix sketch claimed more than the main-text remark it supports; one sentence inside a proposition was not proved; two propositions stated a condition only in the proof (that a state variable reaches the cutoff, and that a present-value term is constant over the adoption lag); and one appendix numerical check had no script and too little setup to rebuild. No step was broken.

**Simulation reproduction.** Rerunning the script in a scratch copy gave byte-identical output and figure data in 28 seconds. Every simulation number in the draft's text and table matched a printed output line. Of three numbers the script does not print, two matched when computed directly and one differed in the second decimal because it was read at a different date. Halving the time step twice moved the main delay by less than 0.01 years.

**What this shows for a skill.** The checks that found problems were consistency checks: statement against proof, main text against appendix, and draft number against printed output. Numbers the code does not print and checks without a script were the weak points. A handoff to `econ-write` was not tested.
