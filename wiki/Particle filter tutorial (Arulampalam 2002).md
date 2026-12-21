---
type: paper
area: stochastic
areas: [stochastic, bayesian]
wikis: [ml]
source-ref: "Arulampalam, Maskell, Gordon, Clapp 2002, A Tutorial on Particle Filters for Online Nonlinear/Non-Gaussian Bayesian Tracking, IEEE Trans. Signal Process. 50(2):174-188"
tags: [bayesian, sampling, inverse-problems]
authors: ["[[M. Sanjeev Arulampalam]]", "[[Simon Maskell]]", "[[Neil Gordon]]", "[[Tim Clapp]]"]
year: 2002
venue: "IEEE Transactions on Signal Processing 50(2):174-188, February 2002"
file: "[[papers/Stochastic Methods/Arulampalam, Maskell, Gordon, Clapp - A Tutorial on Particle Filters for Online Nonlinear Non-Gaussian Bayesian Tracking.pdf]]"
---

# Particle filter tutorial (Arulampalam 2002)

**Summary**: The standard implementer's tutorial on particle filters. It goes from the Kalman filter and its approximations to sequential importance sampling, then treats the SIR, auxiliary and regularised filters as special cases of one scheme. Every algorithm has pseudo-code, and all are compared with the extended Kalman filter on one scalar problem.

**Authors**: M. Sanjeev Arulampalam, Simon Maskell, Neil Gordon, Tim Clapp · **Year**: 2002 · **File**: [[papers/Stochastic Methods/Arulampalam, Maskell, Gordon, Clapp - A Tutorial on Particle Filters for Online Nonlinear Non-Gaussian Bayesian Tracking.pdf]]

Page numbers are the printed ones (174–188); PDF page = printed page − 173.

---

## Problem
Estimate a hidden state online from noisy measurements, when the dynamics or measurements are nonlinear or the noise is non-Gaussian (p. 174). The models are assumed known (eqs. 1–2, p. 175):

$$x_k = f_k(x_{k-1}, v_{k-1}), \qquad z_k = h_k(x_k, n_k)$$

The exact recursion predicts, then updates (eqs. 3–4, p. 175):

$$p(x_k\mid z_{1:k-1}) = \int p(x_k\mid x_{k-1})\,p(x_{k-1}\mid z_{1:k-1})\,dx_{k-1}$$

$$p(x_k\mid z_{1:k}) \propto p(z_k\mid x_k)\,p(x_k\mid z_{1:k-1})$$

The integral has a closed form only in special cases.

| Method | When it applies | Weakness | Where |
|---|---|---|---|
| [[Kalman filter]] | Linear dynamics and measurements, Gaussian noise: optimal | Assumptions rarely hold | §III-A, p. 176 |
| Grid-based | Finite, discrete state space: optimal | Assumptions rarely hold | §III-B, p. 176 |
| Extended Kalman | Mild nonlinearity | Posterior always Gaussian; poor if bimodal or heavily skewed | §IV-A, p. 177 |
| Approximate grid | Low dimension | Cost rises dramatically with dimension; grid fixed in advance | §IV-B, p. 177 |
| Particle filter | General | Degeneracy and impoverishment | §V, pp. 177–183 |

## Method
**Sequential importance sampling (SIS).** Draw each particle from an importance density $q$, then correct its weight (eq. 48, p. 178):

$$w_k^i \propto w_{k-1}^i\,\frac{p(z_k\mid x_k^i)\,p(x_k^i\mid x_{k-1}^i)}{q(x_k^i\mid x_{k-1}^i, z_k)}$$

**Degeneracy.** The weight variance can only increase over time, so eventually one particle carries nearly all the weight (p. 179). The effective sample size measures this (eq. 51):

$$\widehat{N_{eff}} = \frac{1}{\sum_i (w_k^i)^2}$$

There are two cures: a good importance density, and resampling.

- **Optimal density** (eqs. 52–53, p. 179): sample from $p(x_k\mid x_{k-1}^i, z_k)$. The weight then depends only on $p(z_k\mid x_{k-1}^i)$. It is available for finite state spaces, and for nonlinear dynamics with linear Gaussian measurements (eqs. 54–61). Otherwise approximate it by local linearisation or the unscented transform.
- **Prior as density** (eqs. 62–63): sample from the dynamics and weight by the likelihood. Simplest and most common.

> [!algorithm] Generic particle filter (Algorithm 3, p. 180)
> 1. For each particle, draw $x_k^i \sim q(x_k\mid x_{k-1}^i, z_k)$.
> 2. Update its weight with eq. 48, then normalise all weights.
> 3. Compute the effective sample size.
> 4. If it is below the threshold $N_T$, resample and set all weights equal.
>
> The authors prefer systematic resampling: simple, and linear in the number of particles (Algorithm 2, p. 180).

**What resampling costs** (p. 180). It limits parallelism. It also duplicates particles, called sample impoverishment: with very small process noise all particles collapse to one point within a few iterations. Smoothed estimates taken from the particle paths degenerate for the same reason.

### Variants (pp. 181–183)

| Filter | Change to the generic scheme | Use when | Avoid when |
|---|---|---|---|
| SIR (Algorithm 4) | Prior as density, resample every step | You want the simplest filter | Likelihood is peaked, or there are outliers: it moves without seeing $z_k$ |
| Auxiliary (Algorithm 5) | Resample first, favouring particles whose predicted point fits $z_k$ | Process noise is small | Process noise is large |
| Regularised (Algorithm 6) | Resample from a kernel-smoothed density, so particles are not duplicated | Impoverishment is severe | High dimension; no longer guaranteed to approach the posterior asymptotically |

The auxiliary filter scores each particle by a point $\mu_k^i$, such as the mean of its prediction, then corrects (eqs. 71–72, p. 182). Here $i^j$ is the parent of particle $j$:

$$q(i\mid z_{1:k}) \propto p(z_k\mid \mu_k^i)\,w_{k-1}^i, \qquad w_k^j \propto \frac{p(z_k\mid x_k^j)}{p(z_k\mid \mu_k^{i^j})}$$

Compute means and covariances before resampling, not after (p. 183).

## Results
One scalar benchmark (eqs. 79–83, p. 183), with process variance 10 and measurement variance 1. The squared measurement hides the sign of the state, so the posterior is often bimodal.

$$x_k = \frac{x_{k-1}}{2} + \frac{25\,x_{k-1}}{1+x_{k-1}^2} + 8\cos(1.2k) + v_{k-1}, \qquad z_k = \frac{x_k^2}{20} + n_k$$

RMSE over 100 Monte Carlo runs, with 50 particles or 50 grid cells and resampling at every step (Table I):

| Filter | RMSE |
|---|---|
| Extended Kalman | 23.19 |
| Approximate grid | 6.09 |
| Regularised | 5.55 |
| SIR | 5.54 |
| Auxiliary | 5.35 |
| "Likelihood" | 5.30 |

- The extended Kalman filter picks the wrong mode or sits between modes, and can be overconfident. That is hard to detect online (p. 184).
- The particle filters are close to each other. The authors warn that RMSE is "not exceptionally meaningful" for a multimodal posterior.
- The "likelihood" filter samples from the likelihood and weights by the dynamics (Appendix, pp. 186–187). It was built for this problem only.
- Conclusion (p. 186): the choice of importance density is the critical design step.

## Limitations
- Models are known. There is no parameter estimation; the paper says static parameters need other approaches, because zero process noise suits particle filters badly (footnote 5, p. 180).
- No convergence theory and no smoothing algorithms.
- Resample-move is called the authors' method of choice against impoverishment, but is not described in detail (p. 180).
- The evidence is one scalar example.
- Wiki note: eq. 61 prints the covariance of the optimal weight as $Q_{k-1}+H_kR_kH_k^T$. For a linear Gaussian measurement it should be $H_kQ_{k-1}H_k^T+R_k$. This looks like a typo; do not code the printed form.

## Connections
- [[Particle filter]]: the book's bootstrap filter is SIR here.
- [[Particle filter tutorial (Dhayalkar 2025)]]: gentler, SIR only. Read it first.
- [[Particle filtering and smoothing tutorial (Doucet 2008)]]: the next step up, with smoothing and block sampling. It warns that weighting the auxiliary filter by a point estimate, as done here, can give very large or infinite variance (its §4.2).
- [[Kalman filter]]: the optimal linear Gaussian case, and the extended version used as baseline.
- [[Particle MCMC (Andrieu 2010)]]: handles the unknown parameters left out here.
- Not in wiki: Gordon, Salmond & Smith 1993 (SIR); Pitt & Shephard 1999 (auxiliary filter); Musso, Oudjane & LeGland 2001 (regularised filter); Gilks & Berzuini 2001 (resample-move); Doucet, Godsill & Andrieu 2000 (optimal density); van der Merwe et al. 2000 (unscented particle filter).

%% refs:start %%
**Cited by in this wiki**: [[Particle filter tutorial (Dhayalkar 2025)]], [[Particle filtering and smoothing tutorial (Doucet 2008)]]
%% refs:end %%

**Sources**: `papers/Stochastic Methods/Arulampalam, Maskell, Gordon, Clapp - A Tutorial on Particle Filters for Online Nonlinear Non-Gaussian Bayesian Tracking.pdf`.
**Last updated**: 2026-12-21

---

## Related pages
- [[Particle filter]] · [[Kalman filter]] · [[Stochastic state-space model]]
- [[Particle filter tutorial (Dhayalkar 2025)]] · [[Particle filtering and smoothing tutorial (Doucet 2008)]]
- [[Particle MCMC]] · [[Particle MCMC (Andrieu 2010)]]
