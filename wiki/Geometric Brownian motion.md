---
type: definition
area: stochastic
areas: [stochastic, me697]
wikis: [classes, ml, lab]
source-ref: "ME 697 book, sinverse/sodes/03_stochastic_exponential_growth.ipynb"
tags: [sampling, uq, inverse-problems]
---

# Geometric Brownian motion

> [!definition] Geometric Brownian motion (GBM) (source: sinverse/sodes/03_stochastic_exponential_growth.ipynb)
> The [[Stochastic differential equation]] with multiplicative noise:

$$
dX_t = \mu X_t\,dt + \sigma X_t\,dW_t.
$$

It models stochastic exponential growth: the relative increment has constant drift $\mu$ and constant volatility $\sigma$.

## Log transform
By Itô's lemma, $Y=\ln X$ satisfies

$$
dY_t = \Big(\mu-\tfrac{\sigma^2}{2}\Big)dt + \sigma\,dW_t.
$$

So $Y$ is [[Brownian motion]] with drift, and $X$ is lognormal. With $\theta=\mu-\sigma^2/2$, increments on a grid are independent:

$$
\Delta Y_i \sim N\big(\theta\,\Delta t_i,\ \sigma^2\Delta t_i\big).
$$

## Maximum likelihood
Minimizing the negative log-likelihood gives closed forms:

$$
\hat\theta = \frac{\sum_i \Delta Y_i}{\sum_i \Delta t_i},
$$

$$
\hat\sigma^2 = \frac1N\sum_i\frac{(\Delta Y_i-\hat\theta\,\Delta t_i)^2}{\Delta t_i},
$$

$$
\hat\mu = \hat\theta + \tfrac12\hat\sigma^2.
$$

With $R$ replicate series the sums run over replicates too and the denominators become $R\sum\Delta t$ and $RN$.

> [!example] Cancer-cell growth
> Counts from Johnson et al. (PLOS Biology), seeding levels near 2, 4 and 10 cells. Fit on the 10-cell series for $t<250$ h: $\hat\mu=0.010$, $\hat\sigma=0.073$. The prediction median tracks the trend, but sample paths do not resemble individual replicates, so a richer model is needed (source: 03_stochastic_exponential_growth.ipynb). Initial conditions are lognormal, fitted from data, and the prediction to 350 h uses 1000 simulations (median, 95% interval); the file is `cancer_growth.csv`.

## Simulation
[[Euler-Maruyama method]]: $X_{t+\Delta t}=X_t+\mu X_t\Delta t+\sigma X_t\sqrt{\Delta t}\,Z$, run with `lax.scan`. Zero counts must be replaced (the book uses $10^{-6}$) before taking logs.

**Wiki note**: the notebook text gives the increment variance as $\sigma^2X\Delta t$; it should be $\sigma^2X^2\Delta t$. Euler-Maruyama can go negative for large steps while the exact GBM stays positive, which is another reason to use the log form for fitting **[unverified]**.

**Examples**: [[Tumour growth (GBM)]] (see [[Examples catalogue]])
## Lognormal drift (Enßlin)
If the log-price $s$ is a Wiener process, $\langle e^{s^f}\rangle=e^{s^t+\Sigma/2}$ with $\Sigma=\int_t^fdt'\,\sigma^2$: variance of the log-price gives a positive drift of the price (source: Ensslin - Information Theory & Information Field Theory.pdf, §10.1.4, pp. 118-119; PDF pages). See [[Wiener process]].

**Covered in**: ASML book sinverse/sodes (ME 697 6.1); Enßlin IT & IFT ch. 10.1.4 (pp. 117-119)
**Sources**: `text_books/Machine Learning & Statistics/advanced-scientific-machine-learning/book/sinverse/sodes/03_stochastic_exponential_growth.ipynb`, `text_books/Machine Learning & Statistics/Ensslin - Information Theory & Information Field Theory.pdf`.
**Last updated**: 2026-11-21

---

## Related pages
- [[Stochastic differential equation]]
- [[Ornstein-Uhlenbeck process]] · [[Euler-Maruyama method]] · [[Brownian motion]] · [[Wiener process]]
- [[Lognormal Poisson model]] (a different lognormal construction: log-density Gaussian)
