---
type: paper
area: stochastic
areas: [stochastic, bayesian]
wikis: [ml]
source-ref: "Doucet & Johansen, A Tutorial on Particle Filtering and Smoothing: Fifteen years later, version 1.1, December 2008 (typographical corrections March 2012)"
tags: [bayesian, sampling, inverse-problems]
authors: ["[[Arnaud Doucet]]", "[[Adam M. Johansen]]"]
year: 2008
venue: "Tutorial, version 1.1 (December 2008, corrected March 2012)"
file: "[[papers/Stochastic Methods/Doucet, Johansen - A Tutorial on Particle Filtering and Smoothing Fifteen Years Later.pdf]]"
---

# Particle filtering and smoothing tutorial (Doucet 2008)

**Summary**: Presents nearly every [[Particle filter]] as one generic Sequential Monte Carlo (SMC) algorithm, sampling plus resampling, applied to different target distributions. Covers the bootstrap filter, auxiliary filters, resample-move, block sampling, Rao-Blackwellised filters and three ways to smooth. Model parameters are assumed known throughout.

**Authors**: [[Arnaud Doucet]], [[Adam M. Johansen]] · **Year**: 2008 · **File**: [[papers/Stochastic Methods/Doucet, Johansen - A Tutorial on Particle Filtering and Smoothing Fifteen Years Later.pdf]]

---

Page numbers are the printed ones; the PDF page is the printed page plus 2. The file name `DJ11` suggests the 2011 handbook chapter version **[unverified]**.

## Problem
A hidden Markov process is seen through noisy observations (§2, eqs. 1-2):

$$
X_1\sim\mu,\qquad X_n\mid x_{n-1}\sim f,\qquad Y_n\mid x_n\sim g.
$$

The aim is the path posterior $p(x_{1:n}\mid y_{1:n})$ and the marginal likelihood $p(y_{1:n})$, updated as each observation arrives. The paper calls this path posterior "filtering"; the usual filter $p(x_n\mid y_{1:n})$ is its last marginal. Closed forms exist for finite state spaces and for linear Gaussian models ([[Kalman filter]]), not in general (§2).

## Method

### Generic SMC (§3, pp. 7-19)
Targets grow in dimension with $n$ (eq. 19):

$$
\pi_n(x_{1:n}) = \frac{\gamma_n(x_{1:n})}{Z_n}.
$$

> [!algorithm] One SMC step
> 1. Sample $x_n^{(i)}\sim q_n(x_n\mid x_{1:n-1}^{(i)})$.
> 2. Multiply the weight by the incremental weight $\alpha_n$.
> 3. Resample if the effective sample size is low.

The incremental weight is eq. 30:

$$
\alpha_n = \frac{\gamma_n(x_{1:n})}{\gamma_{n-1}(x_{1:n-1})\,q_n(x_n\mid x_{1:n-1})}.
$$

- **Without resampling** this is sequential importance sampling. The estimate of $Z_n$ is unbiased, but its variance typically grows exponentially in $n$.
- **Resampling** adds noise now and buys stability later (p. 13). Multinomial, residual and systematic schemes are compared; systematic is the most used and usually, not always, the best.
- **Estimate before resampling**, from the weighted set (eq. 33), not after (eq. 34).
- **Resample only when needed**: when the effective sample size drops below a threshold, typically $N/2$ (p. 15):

$$
\mathrm{ESS} = \Big(\sum_{i=1}^N (W_n^{(i)})^2\Big)^{-1}.
$$

### Particle filters as special cases (§4, pp. 19-34)
Set $\gamma_n(x_{1:n})=p(x_{1:n},y_{1:n})$. The weight becomes (§4.1, p. 20):

$$
\alpha_n = \frac{g(y_n\mid x_n)\,f(x_n\mid x_{n-1})}{q(x_n\mid y_n,x_{n-1})}.
$$

| Variant | Idea | Watch for |
|---|---|---|
| Bootstrap (prior proposal) | $q=f$, so the weight is $g(y_n\mid x_n)$ | ignores $y_n$ when proposing |
| Optimal proposal (eq. 39) | $q=p(x_n\mid y_n,x_{n-1})$ | still fails if $p(y_n\mid x_{n-1})$ varies a lot (§4.3) |
| Auxiliary filter (§4.2) | SMC on a target that includes $\tilde p(y_{n+1}\mid x_n)$, eq. 41 | $\tilde p$ must be more diffuse than the true predictive |
| Resample-move (§4.4) | MCMC move on the last $L$ states after resampling | restores diversity, does not cut the number of resampling steps |
| Block sampling (§4.5) | re-propose the last $L$ states with the new data | needs a good block proposal |
| Rao-Blackwellised (§4.6) | integrate out the linear Gaussian part with Kalman filters | needs that conditional structure |

The common auxiliary-filter shortcut, a point estimate $g(y_n\mid\mu(x_{n-1}))$ for the predictive, can give very large or infinite variance (§4.2).

### Smoothing (§5, pp. 34-36)

| Method | Cost | Notes |
|---|---|---|
| Fixed-lag (eq. 47) | almost free | lag of about 20-50 worked in their experiments; biased even as $N\to\infty$ |
| Forward filtering, backward sampling | $O(NT)$ per path | gives joint paths |
| Forward-backward smoothing (eq. 49) | $O(N^2T)$ | marginals; reuses the filter's particles |
| Generalised two-filter (eq. 50) | $O(N^2T)$, reducible to $O(NT)$ | best when later data move the estimate a lot |

## Results
- **Why resampling matters** (pp. 12, 17): for a product of normals with proposal variance 1.2 and $n=1000$, a relative variance of 0.01 needs about 2×10²³ particles without resampling and about 10,000 with it. The authors say this factorised target flatters SMC.
- **Stochastic volatility, 1000 particles** (Figs. 2-6): without resampling, a few tens of particles carry the weight by step 10 and one dominates by step 50. With resampling the filter tracks well, but smoothed estimates of early states from the same particles are unreliable.
- **Convergence** (pp. 16-18): under mixing conditions the relative variance of the likelihood estimate is bounded by $C\,n/N$ and the error of the filtering marginal does not grow with $n$. The constants typically grow polynomially or exponentially with the state dimension.

## Limitations
- **Path degeneracy** (p. 18): repeated resampling eventually leaves one distinct ancestor for any early state, so the path posterior is poor even when the current marginal is good.
- Well-behaved weights do not prove the filter works (p. 22).
- High-dimensional states remain hard (§6).
- **Unknown static parameters are not covered** (§6, p. 37). Treating them as states makes the transition degenerate and breaks these algorithms.
- Not a first introduction or a cookbook: the authors send complete beginners elsewhere (p. 1).

## Connections
- [[Particle filter]]: the book's bootstrap filter is the $q=f$ case with resampling at every step.
- [[Particle filter tutorial (Dhayalkar 2025)]]: gentler; read it first if importance sampling is new.
- [[Particle filter tutorial (Arulampalam 2002)]]: pseudo-code for the SIR, auxiliary and regularised filters; read it between the two.
- [[Particle MCMC (Andrieu 2010)]]: takes up the unknown-parameter problem left open here, by running SMC inside MCMC.
- [[SMC² (Chopin 2013)]]: the same problem with a second SMC over the parameters.
- [[Kalman filter]]: exact building block of the Rao-Blackwellised filter.
- Not in wiki: Gordon, Salmond & Smith 1993 (bootstrap filter); Pitt & Shephard 1999 (auxiliary filter); Gilks & Berzuini 2001 (resample-move); Doucet, Briers & Senecal 2006 (block sampling); Del Moral 2004 (convergence theory).

%% refs:start %%
**Cites in this wiki**: [[Particle filter tutorial (Arulampalam 2002)]]
**Cited by in this wiki**: [[Particle MCMC (Andrieu 2010)]]
%% refs:end %%

**Sources**: `papers/Stochastic Methods/Doucet, Johansen - A Tutorial on Particle Filtering and Smoothing Fifteen Years Later.pdf`.
**Last updated**: 2026-12-21

---

## Related pages
- [[Particle filter]] · [[Kalman filter]] · [[Stochastic state-space model]]
- [[Particle MCMC]] · [[Markov chain Monte Carlo]]
- [[Particle filter tutorial (Dhayalkar 2025)]] · [[Particle filter tutorial (Arulampalam 2002)]] · [[Particle MCMC (Andrieu 2010)]] · [[SMC² (Chopin 2013)]]
