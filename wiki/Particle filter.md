---
type: method
area: stochastic
areas: [stochastic, bayesian, me697]
wikis: [classes, ml, lab]
source-ref: "ME 697 book, sinverse/fs/02_filter.ipynb and 03_smoother.ipynb (dax package)"
tags: [inverse-problems, bayesian, sampling, uq]
---

# Particle filter

A sequential Monte Carlo method for filtering in a [[Stochastic state-space model]] when the state law is not Gaussian. The book uses the bootstrap filter and bootstrap smoother of the `dax` package (`BootstrapFilter`, `BootstrapSmoother`).

> [!algorithm] Bootstrap particle filter
> Keep $N$ particles $x_{t-1}^{(i)}$. For each step $t$:
> 1. Propagate: $x_t^{(i)}\sim p_\theta(x_t\mid x_{t-1}^{(i)},u_t)$.
> 2. Weight: $w^{(i)}\propto p_\theta(y_t\mid x_t^{(i)})$.
> 3. Resample particles in proportion to $w^{(i)}$.

The weighted particle set approximates $p(x_t\mid y_{1:t})$. The average weight at each step multiplies into an unbiased estimate $\hat Z$ of the likelihood $p_\theta(y_{1:T})$ (source: [[Particle MCMC (Andrieu 2010)]], pp. 297–298, citing Del Moral 2004). [[Particle MCMC]] relies on this.

## Smoother
The bootstrap smoother keeps whole trajectories and conditions on all data, giving $p(x_t\mid y_{1:T})$. The book uses 1000 trajectories (source: 03_smoother.ipynb).

## In the book
> [!example] Duffing oscillator
> 10,000 particles on $t\in[0,40]$, first 200 steps as training data. The credible band narrows as data arrive. Forecasting from the final filtered state loses the true state after a while (source: 02_filter.ipynb).
> The smoother beats the filter, most for the hidden velocity at early times, and more so with larger observation noise (source: 03_smoother.ipynb).

## Notes
- Beginner walk-through of the same bootstrap (SIR) filter, with the importance-sampling derivation, ESS-triggered resampling and a hand-worked five-particle example: [[Particle filter tutorial (Dhayalkar 2025)]].
- Better proposals, auxiliary filters, resample-move and block sampling, all as one SMC algorithm: [[Particle filtering and smoothing tutorial (Doucet 2008)]] §4.
- Pseudo-code for the SIR, auxiliary and regularised filters, with an RMSE comparison against the extended Kalman filter: [[Particle filter tutorial (Arulampalam 2002)]] §V–VI.
- Limits (source: [[Particle filtering and smoothing tutorial (Doucet 2008)]], p. 18): repeated resampling leaves early states with a single ancestor, and the error constants typically grow with the state dimension.
- Other smoothers (same source, §5): fixed-lag is nearly free but biased; forward-backward costs $O(N^2T)$.
- The smoother is the E-step workhorse of [[Expectation-maximization]].
- In the linear-Gaussian case the [[Kalman filter]] is exact and cheaper.
- [[SMC² (Chopin 2013)]] nests one filter per parameter particle; the filter's unbiased likelihood keeps the outer sampler exact.

**Examples**: [[Duffing oscillator examples]] (see [[Examples catalogue]])
**Covered in**: ASML book sinverse/fs (ME 697 6.2)
**Sources**: `text_books/Machine Learning & Statistics/advanced-scientific-machine-learning/book/sinverse/fs/02_filter.ipynb`, `03_smoother.ipynb`, `01_reading.md` (heading "Particle Filters" only), `text_books/Machine Learning & Statistics/advanced-scientific-machine-learning/book/sinverse/fs/intro.md`; `papers/Stochastic Methods/Dhayalkar - Particle Filter Made Simple.pdf`; `papers/Stochastic Methods/Arulampalam, Maskell, Gordon, Clapp - A Tutorial on Particle Filters for Online Nonlinear Non-Gaussian Bayesian Tracking.pdf`; `papers/Stochastic Methods/Doucet, Johansen - A Tutorial on Particle Filtering and Smoothing Fifteen Years Later.pdf`; `papers/Stochastic Methods/Andrieu, Doucet, Holenstein - Particle Markov Chain Monte Carlo Methods.pdf`.
**Further reading**: Särkkä 2013 ch. 7 (particle filter), ch. 11 (particle smoothers), `text_books/Machine Learning & Statistics/Sarkka - Bayseian Filtering and Smoothing.pdf`; Murphy PML2 ch. 13 (SMC), `text_books/Machine Learning & Statistics/Murphy - Probabilistic Machine Learning Advanced Topics.pdf`.
**Last updated**: 2026-12-21

---

## Related pages
- [[Stochastic state-space model]] · [[Kalman filter]] · [[Expectation-maximization]] · [[Particle MCMC]]
- [[Markov chain Monte Carlo]] · [[Euler-Maruyama method]]
- [[IFT state and parameter estimation (Hao 2024)]]
- [[Particle filter tutorial (Dhayalkar 2025)]] · [[Particle filter tutorial (Arulampalam 2002)]] · [[Particle filtering and smoothing tutorial (Doucet 2008)]] · [[Particle MCMC (Andrieu 2010)]]
