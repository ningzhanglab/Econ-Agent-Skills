# Measurement and Data

Validating a proxy or measure the user proposes, building or auditing an analysis sample, merging datasets and checking data quality.

## Defaults

- **Read the documentation first:** the codebook, the variable definitions and the user's own description of the sample.
- **Counts:** report the number of observations at every step, with the unit of observation.
- **Raw data stay untouched:** work on a copy or in memory, and save derived files only where the user asks.

## Procedure

1. **Inspect before analyzing.** Confirm the file, its version or download date, the unit of observation and the variables used. Check missing values, duplicates, impossible values, units and coding (for example a zero that means missing).
2. **Build the sample as a waterfall.** One row per filter or merge: the rule, observations kept, observations dropped. For a merge, report matched and unmatched observations on each side and the key used.
3. **Validate a proxy against what it stands for.** Compute directly, with denominators: a cross-tabulation, misclassification rates in each direction, and a correlation or agreement measure where it fits. Report the result for the population the user intends.
4. **Discuss measurement error as a possibility.** Say whether the error looks classical or related to the outcome, and what each case would do to a later estimate. A diagnosed classification error is a finding about measurement, not evidence about a causal effect.
5. **Keep restricted data local.** Report counts and summary results, never rows or confidential variable names, outside the environment where the user may process them, and suppress cells too small to share under the data's rules.

## Report

The waterfall table, the checks that found problems, the proxy's agreement statistics with denominators, and what the measure can and cannot support in the user's intended analysis. Name any variable, file or definition that was missing.
