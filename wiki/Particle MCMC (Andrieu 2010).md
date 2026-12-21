---
type: paper
area: stochastic
areas: [stochastic, bayesian]
wikis: [ml]
source-ref: "Andrieu, Doucet, Holenstein 2010, Particle Markov chain Monte Carlo methods, J. R. Statist. Soc. B 72(3):269-342"
tags: [mcmc, sampling, bayesian, inverse-problems]
authors: ["[[Christophe Andrieu]]", "[[Arnaud Doucet]]", "[[Roman Holenstein]]"]
year: 2010
venue: "Journal of the Royal Statistical Society: Series B 72(3), 269-342"
file: "[[papers/Stochastic Methods/Andrieu, Doucet, Holenstein - Particle Markov Chain Monte Carlo Methods.pdf]]"
---

# Particle MCMC (Andrieu 2010)

**Summary**: Uses a [[Particle filter]] as the proposal inside [[Markov chain Monte Carlo]], for models whose hidden path is too long and too correlated to update by hand. Three samplers result: PIMH (path only), PMMH (parameters and path) and particle Gibbs. The key result is that each one leaves the exact posterior invariant for any fixed number of particles. More particles improve mixing, not correctness.

**Authors**: Christophe Andrieu, Arnaud Doucet, Roman Holenstein · **Year**: 2010 · **File**: [[papers/Stochastic Methods/Andrieu, Doucet, Holenstein - Particle Markov Chain Monte Carlo Methods.pdf]]

Page numbers below are the journal's (269–342). PDF page = journal page − 268. The printed discussion after the paper was not read for this page.

---

## Problem
In a [[Stochastic state-space model]] we want $p(\theta, x_{1:T}\mid y_{1:T})$, or $p_\theta(x_{1:T}\mid y_{1:T})$ when $\theta$ is known. Exact path sampling is available only for linear Gaussian and finite-state models (§2.3, pp. 274–275). Otherwise:
- Updating the path in small pieces mixes slowly, because neighbouring states and $\theta$ are strongly dependent.
- Sequential Monte Carlo (SMC) alone suffers path degeneracy: after repeated resampling, few distinct ancestors remain at early times (§2.2.2, p. 274).

The paper combines them. The SMC run only has to supply one approximate path per iteration, and the MCMC step corrects the approximation.

## Method

### SMC and its likelihood estimate (§2.2, pp. 272–274)
Propagate $N$ particles with proposal $q_\theta$, then weight each path by eq. (7):

$$
w_n(x_{1:n}) = \frac{f_\theta(x_n\mid x_{n-1})\,g_\theta(y_n\mid x_n)}{q_\theta(x_n\mid y_n, x_{n-1})}.
$$

The product of average weights estimates the marginal likelihood, eq. (9):

$$
\hat p_\theta(y_{1:T}) = \prod_{n=1}^{T}\frac{1}{N}\sum_{k=1}^{N} w_n(X_{1:n}^k).
$$

### PIMH: path only (§2.4.1, p. 276)
Run a fresh SMC, draw one path from its weighted particles, and accept with probability (eq. 11)

$$
1\wedge \frac{\hat p(y_{1:T})^\star}{\hat p(y_{1:T})(i-1)}.
$$

The authors do not present it as a serious competitor to plain SMC when used alone. It is useful as one move among others.

### PMMH: parameters and path (§2.4.2, p. 277)
Propose $\theta^\star\sim q(\cdot\mid\theta)$, run SMC at $\theta^\star$, draw a path, and accept with probability (eq. 13)

$$
1\wedge
\frac{\hat p_{\theta^\star}(y_{1:T})\,p(\theta^\star)}{\hat p_{\theta}(y_{1:T})\,p(\theta)}\,
\frac{q(\theta\mid\theta^\star)}{q(\theta^\star\mid\theta)}.
$$

On rejection keep the old parameters, the old path and the old likelihood estimate. This is the algorithm on [[Particle MCMC]].

### Particle Gibbs (§2.4.3, p. 278; §4.3, pp. 293–294)
Alternate $\theta\mid x_{1:T},y_{1:T}$ and $x_{1:T}\mid\theta,y_{1:T}$. Plugging an ordinary SMC draw into the second step does not leave the posterior invariant. The fix is **conditional SMC**: the current path and its ancestry are kept through every resampling step, and the other $N-1$ particles are generated as usual. It needs exact draws of $\theta$ given the path.

## Why it is exact
- **Unbiasedness** (pp. 297–298). Under unbiased resampling (eq. 23) and Assumption 5, the SMC normalising-constant estimate is unbiased, citing Del Moral (2004). Let $u$ be all the SMC random numbers, with density $\psi^\theta(u)$. The extended target below then has the wanted density as its marginal:

$$
\tilde\pi^N(\theta,u)\propto\hat\gamma^N(\theta,u)\,\psi^\theta(u),
\qquad
\int\hat\gamma^N(\theta,u)\,\psi^\theta(u)\,du=\gamma(\theta).
$$

- A standard Metropolis-Hastings step on this extended target gives the ratio of estimates in PMMH, so no exact likelihood is needed.
- The paper goes further than this argument: adding the index $k$ of the selected particle shows the sampled path also has the right joint law with $\theta$ (p. 298).

| Result | Statement | Page |
|---|---|---|
| Theorem 1 | SMC law error and relative variance are bounded by a constant over $N$; the constants grow linearly in $P$ under mixing (Assumption 4) | 291 |
| Theorem 2 | PIMH is an independent Metropolis-Hastings sampler on the extended space for any $N\ge 1$ | 292 |
| Theorem 3 | PIMH converges; geometrically if the weights are bounded | 292–293 |
| Theorem 4 | PMMH targets the exact posterior and converges for any $N\ge 1$ | 295 |
| Theorem 5 | Particle Gibbs is invariant for any $N\ge 1$ and converges for $N\ge 2$ | 296 |
| Theorem 6 | All particles, not only the selected one, can be reused in estimates | 296–297 |

$P$ is the length of the sequence of targets ($P=T$ for a state-space model). Convergence results also need the ideal sampler to converge (Assumption 6 for PMMH).

## Results

### Nonlinear state-space model (§3.1, pp. 279–283)

$$
X_n=\frac{X_{n-1}}{2}+\frac{25X_{n-1}}{1+X_{n-1}^2}+8\cos(1.2n)+V_n,
\qquad
Y_n=\frac{X_n^2}{20}+W_n.
$$

The squared observation hides the sign of the state, so the path posterior is multimodal.
- **PIMH**, $T=100$, both noise variances 10: acceptance 0.80 with 2000 particles, 0.27 with 200. Since 2000 costs about ten times more, 200 particles and more iterations may be the better use of compute. More informative observations lower the acceptance rate.
- **PMMH and particle Gibbs**, $T=500$, 5000 particles, 50,000 iterations with 10,000 burn-in: neither was trapped. One-at-a-time Metropolis-Hastings of equal cost got stuck in a local mode on most runs and overestimated $\sigma_V$.
- Autocorrelation dropped sharply only from about 2000 particles, with no gain beyond 5000.

### Lévy-driven stochastic volatility (§3.2, pp. 283–287)
The transition density has no closed form but can be simulated, so the prior dynamics serve as the proposal. PMMH ran with 200 particles on 400 synthetic points and 1000 particles on 1000 days of S&P 500 data. The competing one-at-a-time sampler costs $O(T^2)$ and mixed much more slowly.

## Limitations
- No rule for choosing $N$. The authors tie PIMH and PMMH performance to the variance of the likelihood estimate and leave adaptive choice of $N$ as future work (p. 298).
- Theorem 1's constants are typically exponential in $P$ without the mixing assumption (p. 291).
- The geometric rate given for PIMH does not improve with $N$: sticky states become rarer, not impossible (pp. 292–293).
- Every iteration costs a full SMC run.
- Particle Gibbs needs exact conditional draws of $\theta$.

## Connections
- [[Particle MCMC]]: the ME 697 method page; this paper supplies its missing proof.
- [[Particle filter]]: source for the unbiased likelihood estimate.
- [[SMC² (Chopin 2013)]]: uses the PMMH kernel as the rejuvenation move in a sequential sampler over $\theta$.
- [[Metropolis-Hastings correction]]: same acceptance rule, applied on the extended space.
- [[Particle filter tutorial (Dhayalkar 2025)]]: read first if particle filters are new.
- [[Particle filtering and smoothing tutorial (Doucet 2008)]]: the SMC background, by one of the same authors; it leaves unknown parameters open (§6).
- Not in wiki: Beaumont (2003) and Andrieu and Roberts (2009), the pseudo-marginal approach; Del Moral (2004), *Feynman-Kac Formulae*.

%% refs:start %%
**Cites in this wiki**: [[Particle filtering and smoothing tutorial (Doucet 2008)]]
**Cited by in this wiki**: [[Diffusion system identification (Hänseroth 2026)]], [[Neural information field filter (Hao 2025)]], [[RMHMC (Girolami 2011)]], [[SMC² (Chopin 2013)]]
%% refs:end %%

**Sources**: `papers/Stochastic Methods/Andrieu, Doucet, Holenstein - Particle Markov Chain Monte Carlo Methods.pdf`.
**Last updated**: 2026-12-21

---

## Related pages
- [[Particle MCMC]] · [[Particle filter]] · [[Stochastic state-space model]]
- [[Markov chain Monte Carlo]] · [[Metropolis-Hastings correction]]
- [[SMC² (Chopin 2013)]] · [[Particle filter tutorial (Dhayalkar 2025)]] · [[Particle filtering and smoothing tutorial (Doucet 2008)]]
- [[Diffusion system identification (Hänseroth 2026)]]: uses PMMH as its reference
