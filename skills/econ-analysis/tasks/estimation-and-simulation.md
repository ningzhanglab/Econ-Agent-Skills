# Estimation and Simulation

Running or reproducing the user's regressions, calibrations and simulations, checking a draft's numbers against the code that produced them, and checking robustness.

## Defaults

- **Reproduce before extending:** rerun the existing code before any new specification.
- **Specification as written:** the user's sample, variables, controls, fixed effects and standard errors, unless they ask for another.
- **Precision:** report numbers to the precision the output gives, and round only as the user's table does.

## Reproduce

1. **Rerun in a scratch copy.** Record the command, the software and package versions where available, the seed and the run time. Compare the new output with the saved output, byte for byte when the format allows, and report every difference.
2. **Trace each number in the draft** (text, tables, figure notes) to an output line. List numbers that match, numbers that differ, and numbers the code does not print. Compute a number the code does not print directly and say how; flag one that cannot be computed from the files.
3. **Name what has no code.** A result or check described in the draft with no script in the user's files cannot be reproduced; say so rather than rebuilding it from a guessed setup.

## Check the numerics

- **Convergence:** rerun the main result with a finer grid, a smaller time step or a tighter tolerance, and report how much it moves.
- **Nested cases:** check a special case with a known answer, such as the frictionless or zero-parameter version, or an analytical solution.
- **Benchmarks:** compare with a published benchmark only when its value comes from the user's material or is verified with `econ-research`.

## Empirical specifications

- State the estimating equation, the sample size, the clustering and the standard-error formula used.
- Keep the baseline apart from robustness checks, and both apart from threats to identification.
- Call an estimate an effect only as far as the design identifies one, and name the assumption it rests on.

## Report

Lead with whether the results reproduce. Then the differences and untraced numbers with their locations, the numerical checks and how much each moved the result, and what the estimates or simulations support under which assumptions. Include the code or command for every number reported.
