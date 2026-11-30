---
type: paper
area: ift
areas: [ift, bayesian]
wikis: [ml]
source-ref: "Knollmüller & Enßlin 2019, arXiv:1901.11033v3, §2-8"
tags: [vi, ift, bayesian]
authors: ["[[Jakob Knollmüller]]", "[[Torsten A. Enßlin]]"]
year: 2019
venue: "arXiv:1901.11033v3 (30 Jan 2020), JMLR template; final venue [unverified]"
file: "[[papers/IFT/Knollmüller, Enßlin - Metric Gaussian Variational Inference.pdf]]"
---

# MGVI (Knollmüller 2019)

**Summary**: Gaussian VI in standardised coordinates $\xi$ (standard-normal prior). The covariance is not optimised: it is set to the inverse Fisher metric at the current estimate, $\Xi = (J^\dagger I_d J + 1)^{-1}$. Only the mean is optimised, by a sampled KL and natural gradient. Samples come from implicit operators and CG, so the covariance is never stored and cost is linear. The paper's experiments go above 1M parameters and match HMC more closely than ADVI or Laplace.

**Authors**: Jakob Knollmüller, Torsten A. Enßlin · **Year**: 2019 · **File**: [[papers/IFT/Knollmüller, Enßlin - Metric Gaussian Variational Inference.pdf]]

Printed page = PDF page (51 pp, no appendices). The method summary is on concept page [[Metric Gaussian variational inference]], from Enßlin's book §17. This page indexes the original paper.

---

## Problem

- Full-covariance Gaussian VI is quadratic in dimension; mean-field VI ignores correlations (§1 pp. 1-4).
- §3 (pp. 5-7): the implicit covariance fixed point, eqs. 14-15, can lose positive definiteness.
- Eq. 33 (p. 10) is the LR-ADVI-like approximation. It is positive definite but dense.

## Method

- **Standardisation** (§4, eqs. 18-25 p. 8): $\theta = f(\xi)$ through the inverse CDF, so

```
H(d, xi) = H(d | f(xi))
         + 1/2 xi^T xi      (eq. 25)
```

  - N+M parameterisation (eqs. 28-29 p. 9): exact only for $f(\xi) = g(R\xi)$ with $g$ pointwise.
- **Fisher metric as covariance** (§5):
  - Likelihood metric $I_d$: eq. 34 p. 11.
  - Prior metric in $\xi$ is the identity (eq. 40 p. 13).
  - Push-forward $I_d(\xi) = J^\dagger I_d(f(\xi)) J$ (eq. 43 p. 13).
  - So:

```
Xi(xi^) = ( J^T I_d(f(xi^)) J
            + 1 )^{-1}
(eq. 46 p. 13; = eqs. 57, 68)
```

  - Validity (§5.3 pp. 14-15): Cramér-Rao curvature terms X are dropped (eq. 44), and the Bernstein-von Mises limit applies (eq. 48).
- **Sampling** (§6.1, eqs. 58-63 pp. 16-17):
  - Draw $n \sim \mathcal G(0, I_d)$ and $\eta \sim \mathcal G(0,1)$.
  - Form $\Delta\phi = J^\dagger n + \eta$, then solve $\Delta\xi = \Xi\,\Delta\phi$ by CG.
  - Antithetic $\pm\Delta\xi$ pairs: eqs. 64-65 p. 18.
- **Optimisation** (§7, eqs. 69-75 pp. 19-20):
  - The KL is a sample average in the mean only; the entropy term is constant.
  - Step: natural gradient with the sample-averaged metric (eqs. 74-75), with a line search.
- **Algorithm 1**, p. 21:
  - Outer loop: redraw samples at $\hat\xi$. Inner loop: optimise the mean.
  - Start at small noise, not 0, which can give vanishing gradients (p. 20).
- Metrics (eqs. 76-78, pp. 23-24): RMS against HMC; average significance (≈1 if calibrated); predictive likelihood.

## Results

Implemented in NIFTy5 (p. 25).
- **§8.1 Poisson log-normal GP** (pp. 24-33): 128 latent parameters, HMC reference.
  - **Table 1 (p. 28)**, RMS against HMC:

| | MGVI | fc-ADVI | mf-ADVI | Laplace |
|---|---|---|---|---|
| mean | 0.041 | 0.076 | 0.16 | 0.17 |
| std | 0.023 | 0.080 | 0.42 | 0.032 |

  - Speed (p. 31, Fig. 6): over an order of magnitude faster than mf-ADVI, two orders faster than HMC, four faster than fc-ADVI.
  - Correlation matrices: Fig. 3 p. 29.
- **§8.2 Binary GP classification** with a learned non-parametric power spectrum (pp. 33-40):
  - 1024² GP field plus spectrum parameters, over 1M in total.
  - Against mf-ADVI only. MGVI's std captures the checkerboard data layout (Fig. 8 p. 37) and is about 10× faster (p. 36).
  - Meta-parameters (pp. 39-40, Fig. 10):
    - about 9 CG steps is enough;
    - 2-4 samples is too few, more than 8 is fine;
    - one antithetic pair works but is noisy.
- **§8.3 NMF on Frey faces** (pp. 40-42, Fig. 11): MGVI converges in about 40 s; mf-ADVI takes about 200 s and has worse sample predictivity.
- **§8.4 Hierarchical logistic regression**, 1988 polls (pp. 42-47):
  - Table 2 p. 46, RMS of the mean against HMC: MGVI 0.0047, fc-ADVI 0.015, mf-ADVI 0.035, Laplace 0.13.
  - Full model (Fig. 14): MGVI starts slowly under weak priors.

## Limitations

- Needs continuous parameters and a Fisher metric with an accessible eigenbasis; the posterior must be roughly Gaussian and $f$ locally near-linear (p. 3).
- Unimodal only; it fails under strong nonlinearity (p. 18).
- Curvature terms are dropped (p. 13). The lower bound in eq. 39 is approximate (p. 12).
- Slow start under weak prior plus strong likelihood. Suggested fixes: shrink the samples early, or warm-start with mf-ADVI (p. 47).
- No meta-parameter recipe (p. 39). Uses the full data set; no mini-batching (p. 48).

## Connections

- Concept: [[Metric Gaussian variational inference]], with the book version in Enßlin §17.
- Successor: [[Geometric variational inference]], which replaces the Gaussian with a coordinate transform.
- VI background: [[Variational inference]], [[KL divergence]], [[ELBO]], [[Reparameterization trick]].
- Metric and solver: [[Fisher information]], [[Conjugate gradient]].
- Compared against: [[Laplace approximation]] and [[Hamiltonian Monte Carlo]] (reference). ADVI (Kucukelbir 2017) is not in the wiki.
- IFT context: [[Information field theory]], [[Correlated field model]] (the §8.2 learned power spectrum), [[Wiener filter]].
- Not in wiki: Amari 1997 (natural gradient), Papandreou & Yuille 2010 (perturbation sampling), Giordano 2018 (LR-ADVI), NIFTy (Selig 2013; Arras 2019).

%% refs:start %%
**Cited by in this wiki**: [[IFT for UQ of differential equations (Hao 2024)]], [[IFT for engineering inverse problems (Alberts 2024)]], [[MAP uniqueness in IFT (Alberts 2025)]], [[Neural information field filter (Hao 2025)]], [[PIFT (Alberts 2023)]]
%% refs:end %%

**Sources**: `papers/IFT/Knollmüller, Enßlin - Metric Gaussian Variational Inference.pdf`.
**Last updated**: 2026-11-30

---

## Related pages
- [[Metric Gaussian variational inference]]
- [[Geometric variational inference]]
- [[Variational inference]]
- [[Fisher information]]
- [[Information field theory]]
