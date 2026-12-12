# Study Example: One Gist-First Step (Illustrative, NOT an Actual Lecture)

This hypothetical macroeconomics example shows the *shape* of one step in a default (big-idea-first) handout. It is not attributed to a real course; the numbers are invented. Use it for the order and the density, not the topic: in a real handout the lecture's notation, example and conditions come first.

## The step as written

> **The problem.** Poorer countries often grow faster than rich ones. Why would having *less* capital make capital grow *faster*?
>
> **The idea.** Each extra machine adds less output than the one before (diminishing returns). A country with few machines gets a lot of output from each new one, so its savings build capital quickly; a country with many machines gets little, while wear and tear keeps rising with the stock.
>
> **By hand.** Take output per worker $y = \sqrt{k}$, saving rate $s = 0.2$ and depreciation $\delta = 0.1$ (illustrative numbers).
>
> | $k$ | saved, $s\sqrt{k}$ | worn out, $\delta k$ | change in $k$ | growth of $k$ |
> | --- | --- | --- | --- | --- |
> | 1 | 0.20 | 0.10 | $+0.10$ | 10% |
> | 2 | 0.28 | 0.20 | $+0.08$ | 4% |
> | 4 | 0.40 | 0.40 | $0$ | 0% |
> | 6 | 0.49 | 0.60 | $-0.11$ | $-2\%$ |
>
> Growth falls as $k$ rises and stops at $k = 4$; above it, capital shrinks back.
>
> **The picture.** *Figure: the curve $s\sqrt{k}$ and the straight line $\delta k$. Where the curve is above the line, $k$ grows; they cross at $k^* = 4$, the steady state. The vertical gap measures the change in capital. Divide it by $k$ to get growth. At $k=0.25$ the gap is only $0.075$, yet growth is 30%, compared with 10% at $k=1$.*
>
> **The formula.** In the lecture's symbols, with $\alpha$ the capital share,
> $$k_{t+1} - k_t = s k_t^{\alpha} - \delta k_t, \qquad \text{growth of } k = s k_t^{\alpha-1} - \delta, \qquad k^* = \left(\frac{s}{\delta}\right)^{1/(1-\alpha)}.$$
> With $\alpha = 1/2$ this gives $k^* = 2^2 = 4$, the table's answer.
>
> **What it means and when it holds.** With $k_0>0$, $0<\alpha<1$, $0<s\leq1$ and $0<\delta\leq1$, capital per worker converges to $k^*$. The percentage growth rate is higher at lower $k$. Countries with the same parameters here approach the same steady state. With different parameters their steady states can differ. This is *conditional convergence*.

**Check yourself:** raise the saving rate to $s = 0.3$. Which part of the step changes, and what is the new steady state? *Answer:* the curve moves up, so it meets the line later: $k^* = 3^2 = 9$, and growth at $k = 1$ doubles to 20%.

## What makes it gist-first

- It opens with a question in words; the only displayed formula comes after the table and the picture, and it is checked against the table.
- The hand example uses illustrative values the reader can verify in their head, labeled illustrative.
- The picture shows the idea (saving against wear and tear), not just data.
- The condition the result needs ($\alpha < 1$, same parameters) is kept, in plain words.
- Left out on purpose: the continuous-time derivation, the speed of convergence and the golden rule. They belong in a detailed handout, or in a derivation box if the task needs them.

## What the same step looks like when it is too dense

Opening with "Let $\dot k = s f(k) - (n + g + \delta)k$ with $f$ satisfying the Inada conditions", then linearizing around $k^*$ to get the convergence speed $\lambda = (1-\alpha)(n+g+\delta)$, before any number or picture. Every line is correct, but a newcomer learns the algebra and not why poor countries grow faster.
