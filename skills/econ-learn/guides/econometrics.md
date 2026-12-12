# Econometrics Professor Lens

Use this for probability/statistics, econometric theory, causal inference, time series, structural estimation and empirical research slides.

## Questions an econometrics expert asks

- What is the target: population parameter, estimand, estimator, hypothesis, forecast or causal effect?
- What is the data-generating process and sampling/time-series structure?
- What assumptions identify the target? Which only justify estimation or inference?
- What do consistency, unbiasedness, asymptotic normality, efficiency and finite-sample properties say *separately*?
- How do dependence, heteroskedasticity, endogeneity, misspecification or limited overlap affect conclusions?

## High-value explanations

- OLS: distinguish algebraic projection, statistical conditional expectation and causal interpretation.
- IV: explain why instrument relevance and exclusion are different and what quantity is identified.
- Potential outcomes/DID/RDD: explicitly track treatment definition, counterfactual assumptions and the scope of identified effects.
- Maximum likelihood/GMM: connect sample criterion, population moment or likelihood, regularity conditions and uncertainty.
- Time series: explain lag polynomials, stationarity, invertibility, innovations and forecast error using the lecture's symbols and sign conventions, not a different textbook's ARMA convention. For specialized interpretation of AR/MA/ARMA dynamics, ACF/PACF, tests or forecasts, use the [Time Series lens](time-series.md).

## Common traps to anticipate

These are general economics, not claims about the lecture. Use them as [Explain](../tasks/explain.md#common-traps) describes: in the Slide's notation and conventions, and only the trap that bears on the current question.

- **A strong instrument taken to be a valid one.** Relevance concerns prediction of treatment. Exclusion rules out a direct effect on the outcome. Instrument exogeneity concerns the relation to unobserved determinants of the outcome. A strong first stage establishes neither exclusion nor exogeneity.
- **IV taken to identify the average treatment effect.** With heterogeneous effects, a binary treatment and a binary instrument, with a nonzero first stage, under independence, exclusion and monotonicity it identifies a local average treatment effect for compliers.
- **Heteroskedasticity said to bias OLS.** With full column rank and zero conditional mean given the regressors, OLS is unbiased. A sufficient condition for consistency is that the sample regressor-error moments converge in probability to zero and the sample second-moment matrix converges in probability to a finite nonsingular limit. Heteroskedasticity alone causes no bias under these conditions, but conventional standard errors can be wrong and OLS can lose efficiency.
- **Unbiasedness and consistency treated as the same property.** An estimator can be biased yet consistent, such as the variance estimator that divides by the sample size, or unbiased yet inconsistent, such as using only the first observation to estimate a mean.
- **A high R² read as causal evidence or correct specification.** R² measures in-sample fit and says nothing about identification.
- **More controls assumed to be safer.** Conditioning on a post-treatment variable or a collider can create bias that was not there.
- **p-values and non-rejection misread.** A p-value is the probability, under the null, of a statistic at least as extreme as observed; it is not the probability the null is true. Failing to reject is not accepting the null; it can reflect low power.
- **Flat pre-trends taken to prove parallel trends.** The assumption concerns untreated potential outcomes after treatment, which are never observed; pre-trends are supporting evidence only. With staggered adoption and heterogeneous effects, two-way fixed-effects estimates can put negative weight on some group-period effects.

When reading graphs, distinguish fitted relations, residual diagnostics, confidence intervals and causal diagrams. If an equation is about correlation, do not relabel it a causal effect.

A compelling real-world example should clarify the statistical object without turning unverified data into facts.
