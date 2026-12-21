---
type: paper
area: stochastic
areas: [stochastic, bayesian]
wikis: [ml]
source-ref: "Dhayalkar 2025, Particle Filter Made Simple, arXiv:2511.01281"
tags: [bayesian, sampling, inverse-problems]
authors: ["[[Sahil Rajesh Dhayalkar]]"]
year: 2025
venue: "arXiv:2511.01281 (stat.CO), November 2025"
file: "[[papers/Stochastic Methods/Dhayalkar - Particle Filter Made Simple.pdf]]"
---

# Particle filter made simple (Dhayalkar 2025)

**Summary**: A 26-page beginner tutorial on the bootstrap (SIR) [[Particle filter]]. It starts from where the [[Kalman filter]] breaks, derives the predict-weight-resample cycle from importance sampling, and covers effective sample size and adaptive resampling. It works a five-particle 1D tracking example by hand and gives Python for 1D and 2D constant-velocity tracking. Nothing here is new; its value is as a gentle first read.

**Authors**: Sahil Rajesh Dhayalkar · **Year**: 2025 · **File**: [[papers/Stochastic Methods/Dhayalkar - Particle Filter Made Simple.pdf]]

Page numbers below are PDF pages.

---

## Problem

The Kalman filter assumes linear dynamics and Gaussian noise. Nonlinear motion, nonlinear sensors, heavy-tailed noise or a multimodal posterior break it (§1.2, pp. 2-4). The tutorial aims to explain the particle filter, which makes no assumption about the shape of the posterior, to a reader new to the topic.

## Method

The belief is a set of $N$ weighted particles whose weights are non-negative and sum to one. Together they give an empirical approximation of the filtering posterior (§2.1, p. 5):
$$p(x_k \mid z_{1:k}) \approx \sum_{i=1}^{N} w_k^{(i)}\, \delta\big(x_k - x_k^{(i)}\big).$$

### SIR recursion (§3.1-3.2, pp. 8-10)

1. Initialise: draw $x_0^{(i)}$ from the prior and set equal weights.
2. Predict: propagate each particle through the motion model, $x_k^{(i)} \sim p(x_k \mid x_{k-1}^{(i)}, u_k)$.
3. Weight by the likelihood:
   $$\tilde w_k^{(i)} = w_{k-1}^{(i)}\, p(z_k \mid x_k^{(i)}).$$
4. Normalise the weights.
5. Resample $N$ particles with replacement, with probabilities $w_k^{(i)}$, then reset the weights to equal.
6. Estimate the state, for example by the weighted mean.

### Derivation (§3.3, pp. 10-11)

The derivation is sequential importance sampling. With a proposal $q$, the incremental weight is
$$w_k^{(i)} \propto w_{k-1}^{(i)}\, \frac{p(z_k \mid x_k^{(i)})\, p(x_k^{(i)} \mid x_{k-1}^{(i)})}{q(x_k^{(i)} \mid x_{k-1}^{(i)}, z_k)}.$$
SIR takes the transition density as the proposal, which leaves likelihood weighting. The paper calls resampling a numerical stabiliser rather than part of the probabilistic derivation (p. 11).

### Degeneracy and ESS (§3.4, pp. 11-12)

After a few steps, a handful of particles carry almost all the weight. The effective sample size measures this, and resampling is done only when it falls below a threshold, often $N/2$:
$$N_{\mathrm{eff}} = \Big(\sum_{i=1}^{N} \big(w_k^{(i)}\big)^2\Big)^{-1}.$$
The paper notes a trade-off: resampling too rarely lets degeneracy grow, and resampling too often loses diversity (p. 12).

## Results

- **Worked example** (Ch. 4, pp. 13-19): a 1D random walk with Gaussian noise, $N = 5$ particles, two time steps worked by hand with tables of particles and weights at each stage, then code.
- **2D tracking** (Ch. 5, pp. 20-25): a constant-velocity model with state $(p_x, p_y, v_x, v_y)$, a position-only sensor, and systematic resampling triggered by ESS. Python listing on pp. 24-25.
- No quantitative benchmarks; the figures and listings are illustrations.

## Limitations

- The worked examples are linear-Gaussian, the case where the Kalman filter is already exact, so they do not show the nonlinear advantage the text motivates.
- The curse of dimensionality is only named (p. 21). Rao-Blackwellisation and better proposals are deferred to a promised follow-up.
- Only the bootstrap proposal and multinomial or systematic resampling are covered. There is no smoothing, parameter estimation or convergence theory.
- It has five references. Gordon, Salmond and Smith (1993) and Arulampalam et al. (2002), [[Particle filter tutorial (Arulampalam 2002)]], are the primary sources.

## Connections

- [[Particle filter]]: the wiki's method page, built on the ME 697 bootstrap filter in `dax`. This tutorial gives the same algorithm with a slower derivation.
- [[Kalman filter]]: the linear-Gaussian baseline the paper starts from.
- [[Stochastic state-space model]]: the model class being filtered.
- [[SMC² (Chopin 2013)]], [[Particle MCMC]] and [[Particle MCMC (Andrieu 2010)]]: what to read next for parameter estimation with particle filters.
- Not in wiki: Gordon, Salmond, Smith (1993); Doucet, de Freitas, Gordon (2001).

%% refs:start %%
**Cites in this wiki**: [[Particle filter tutorial (Arulampalam 2002)]]
%% refs:end %%

**Sources**: `papers/Stochastic Methods/Dhayalkar - Particle Filter Made Simple.pdf`.
**Last updated**: 2026-12-21

---

## Related pages
- [[Particle filter]]
- [[Kalman filter]]
- [[Stochastic state-space model]]
- [[State space model]]
- [[SMC² (Chopin 2013)]]
- [[Particle MCMC]]
- [[Particle MCMC (Andrieu 2010)]]
- [[Particle filter tutorial (Arulampalam 2002)]]: the next step up, with pseudo-code
- [[Particle filtering and smoothing tutorial (Doucet 2008)]]: after that
