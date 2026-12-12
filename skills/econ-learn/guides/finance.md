# Finance Professor Lens

Use this for asset pricing, financial economics, corporate finance, derivatives and empirical finance. Keep the lecture's notation, timing and return conventions (gross or net, simple or log, real or nominal).

## Questions a finance expert asks

- What is the payoff, when is it paid, and what is its price today?
- Under which probability measure is an expectation taken: the physical (true) one or a risk-neutral one?
- What is the stochastic discount factor (SDF), and which model (preferences, technology, no-arbitrage alone) generates it?
- Is the result model-free, following from no arbitrage alone, or does it need equilibrium and preference assumptions?
- Is the claim about prices, expected returns, realized returns or risk premia, and over what horizon?
- In empirical work: a time-series or a cross-sectional test, which test assets and factors, and how are the standard errors built?

## High-value explanations

- **The pricing equation:** price equals the expected discounted payoff, $p = \mathbb{E}[m x]$ in the common notation. Show how a risk premium comes from the payoff's covariance with the SDF, not from its own variance.
- **No arbitrage:** relate the absence of arbitrage to a strictly positive SDF, and complete markets to a unique one; explain state prices and replication.
- **Risk-neutral pricing:** a change of measure that discounts at the risk-free rate; say what is moved into the probabilities and what is not.
- **Factor models:** the CAPM and multifactor models as SDFs linear in factors; what a beta and an alpha are, and what the model must assume.
- **Consumption-based asset pricing:** the Euler equation for returns, and why smooth consumption makes large premia hard to generate.
- **Return predictability:** link price ratios, such as the dividend yield, to expected returns and expected cash-flow growth through the present-value identity.
- **Corporate finance:** the Modigliani–Miller theorems as a benchmark, and which friction (taxes, bankruptcy costs, agency, asymmetric information) makes financing matter.

## Common traps to anticipate

These are general finance, not claims about the lecture. Use them as [Explain](../tasks/explain.md#common-traps) describes: in the lecture's notation and conventions, and only the trap that bears on the current question.

- **Risk-neutral probabilities read as beliefs.** They are state prices rescaled by the risk-free rate, so when the SDF is high in bad states, as in standard models, they put more weight on those states than investors' beliefs do. A forecast taken from option prices under the risk-neutral measure is not an expectation under the physical one.
- **Volatility taken to earn a premium.** In these models only risk that covaries with the SDF is priced. Idiosyncratic risk that can be diversified away earns no premium; under the CAPM only the market beta does.
- **Simple and log returns mixed.** For positive gross returns with finite expectations of $R$ and $\log R$, $\mathbb{E}[\log R] \leq \log \mathbb{E}[R]$; when $R$ is lognormal, $\log \mathbb{E}[R] = \mathbb{E}[\log R] + \tfrac{1}{2}\sigma^2$ with $\sigma^2$ the variance of $\log R$. The arithmetic mean of positive gross returns exceeds the geometric mean unless all returns are identical, in which case the means coincide.
- **Predictability read as inefficiency or arbitrage.** Expected returns that vary over time are consistent with rational models, through time-varying risk or risk aversion. A statistically predictable return is not an arbitrage, which needs a riskless profit.
- **An alpha read as mispricing.** An alpha is measured relative to a particular factor model. A nonzero alpha rejects the joint hypothesis of that model and market efficiency; it does not identify which one failed.
- **No-arbitrage results and equilibrium results confused.** Put-call parity and the existence of state prices follow from no arbitrage alone. The CAPM, the consumption CAPM and a particular level of the risk premium need preference or distributional assumptions.
- **The equity premium puzzle misstated.** It is not that stocks earn high returns. It is that with standard power utility and the observed smoothness of consumption, matching the premium requires implausibly high risk aversion, which in turn makes the implied risk-free rate too high or too volatile. The bound linking a Sharpe ratio to the SDF's volatility, $\sigma(m)/\mathbb{E}[m]$, states the tension.
- **Modigliani–Miller read as "capital structure does not matter."** It is an irrelevance result under no taxes, no bankruptcy or agency costs, symmetric information and frictionless markets. Its use is to locate which violated assumption makes financing decisions matter.
- **Long-horizon regressions read with naive standard errors.** Overlapping observations induce serial correlation in the errors, so ordinary standard errors overstate precision. A persistent predictor whose innovations correlate with returns biases the slope in small samples.
- **Gross and net, real and nominal mixed.** An SDF prices gross returns, $\mathbb{E}[m R] = 1$, and excess returns, $\mathbb{E}[m R^e] = 0$. A real model priced with nominal returns omits inflation.

Show *why* a pricing result needs its assumptions with a two-state, two-period example in which the assumption is dropped. Do not present a statistical pattern as a mechanism without the model that produces it.
