# Time Series: Specialist Reasoning Lens

This guide is optional, not a fixed teaching script. Use it only when a Time Series question benefits from domain-specific reasoning. It applies to statistics and econometrics; do not force economic or causal interpretations onto a statistical result.

## Domain-specific reasoning checks

Apply only the checks relevant to the actual problem, and retain the source's symbols and conventions.

- **Process versus data:** distinguish a stochastic process, an individual realization, sample estimates and population quantities. Specify what assumptions justify a formula for moments, dependence or uncertainty.
- **Lag notation and model conventions:** distinguish innovations from observed values, intercepts from unconditional means, and the lag polynomial of an AR component from that of an MA component. Track signs, indices and normalization instead of swapping in another textbook's convention.
- **Stationarity and dynamics:** clarify strict versus weak stationarity and the needed moments; analyze linear recursions, characteristic roots, unit roots and transformations under explicit assumptions. A visual impression alone does not prove stationarity.
- **Stationarity versus invertibility:** identify the *correct polynomial for each property*, explain the relevant root condition using the course's notation, and distinguish a model representation property from estimated-sample diagnostics.
- **ACF, PACF and identification:** distinguish theoretical from sample ACF/PACF. Explain model patterns with appropriate assumptions, and do not treat estimated cutoff/tail-off patterns as deterministic model-selection rules.
- **Estimation, tests and forecasts:** separate identifying/model assumptions, parameter estimation, uncertainty, diagnostic adequacy and predictive performance. For unit-root or other specialized tests, identify the null, regression specification, deterministic terms and appropriate reference distribution rather than using generic shortcuts.
- **Software output:** if SAS, R, Python or other output is supplied, inspect the actual command, model, table, axes and diagnostics before interpreting coefficients, tests or forecasts; do not fabricate computed results.

A good explanation should illuminate *why* the property is relevant (e.g. what invertibility buys, why differencing is considered, what PACF measures) without automatically covering every nearby concept.

## Common traps to anticipate

These are general time-series results, not claims about the lecture. Use them as [Explain](../tasks/explain.md#common-traps) describes: in the Slide's notation and conventions, and only the trap that bears on the current question.

- **The intercept read as the mean.** In a stationary autoregression with an intercept, the unconditional mean is the intercept divided by one minus the sum of the autoregressive coefficients, under the usual sign convention; check the Slide's convention.
- **Stationarity and invertibility attached to the wrong polynomial.** Stationarity (causality) depends on the roots of the AR polynomial and invertibility on the roots of the MA polynomial. Whether the condition reads "outside" or "inside" the unit circle depends on whether roots of the lag polynomial or of the characteristic equation are used; follow the Slides.
- **Sample ACF and PACF cut-offs treated as rules.** Theoretically the PACF of an AR(p) cuts off after lag p, the ACF of an MA(q) after lag q, and both tail off for a mixed ARMA. Sample versions carry sampling error, so they guide identification alongside diagnostics rather than decide it.
- **Failure to reject a unit root read as proof of one.** The augmented Dickey–Fuller null is a unit root and the test has low power against near-unit-root alternatives; KPSS reverses the null. The deterministic terms in the test regression change the reference distribution.
- **A level shift read as a unit root.** A break or intervention in the level biases the augmented Dickey–Fuller test toward not rejecting a unit root, so a step in the data can look like nonstationarity.
- **Information criteria compared across different samples.** AIC and SBC are comparable only between models fitted to the same observations. Differencing, extra lags or a lagged input can drop observations, so check the number of residuals before ranking models.
- **Differencing assumed harmless.** Differencing a trend-stationary series introduces a non-invertible MA unit root (over-differencing).
- **Regressions between integrated series taken at face value.** Independent random walks often produce high R² and significant t-statistics (spurious regression) unless the series are cointegrated.
- **Forecast uncertainty misjudged.** For a stationary AR(1) with $|\phi|<1$ and independent, mean-zero innovations of finite positive variance, forecasts approach the mean and forecast-error variance approaches the unconditional variance. Stationarity alone is insufficient. If $X_t=Z$ for every $t$ with a single nondegenerate random draw $Z$ of finite variance, observing it once makes all forecasts exact. For a random walk with independent increments of common variance $\sigma^2>0$, the $h$-step forecast-error variance is $h\sigma^2$. Plug-in intervals also ignore parameter-estimation uncertainty.

## Sources, examples and assignments

Determine source roles from the actual course (verified syllabus and order, instructor materials, assignments, supplemental notes); do not infer chronology from filenames alone.

Materials generated earlier for a course (a handbook, a study guide) are learning aids, not authority over the original lectures, and one course's conventions do not carry over to another.
