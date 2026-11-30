---
type: definition
area: math
areas: [math, stochastic]
wikis: [ml]
source-ref: "Zhang et al. 2020 (cyclical), Thm 2; Zhang, Wilson, De Sa 2022, Thms 1-3, App. E"
tags: [generative]
---

# Wasserstein-2 distance

> [!definition]
> $$W_2(\mu,\nu)=\Big(\inf_{J\in\mathcal J(\mu,\nu)}\int\|x-y\|_2^2\,dJ(x,y)\Big)^{1/2},$$
> $\mathcal J$ the couplings of $\mu,\nu$. Against a point mass: $W_2(\mu_K,\delta_{\theta^*})\le\mathbb E\|\bar\theta_K-\theta^*\|$ (Low-precision App. E).

## Where it appears
- [[Cyclical SG-MCMC]] (Thm 2) · [[Variance-corrected quantization]] (Thms 1-3) · [[Langevin dynamics]] (Dalalyan-Karagulyan bound).
- [[Good functional prior for BDL (Tran 2022)]]: $W_1$ dual with a gradient-penalty critic fits a BNN prior to a GP (eqs. 9-14, pp. 8-10).
- [[Learning functional priors and posteriors (Meng 2022)]]: WGAN-GP critic learns a physics-informed functional prior (eqs. 4-6, p. 5).

**Sources**: `papers/IFT/Ruqi Zhang - Cyclical Stochastic Gradient MCMC.pdf`, `papers/IFT/Ruqi Zhang - Low Precision Stochastic Gradient Langevin Dynamics.pdf`.
**Last updated**: 2026-11-06

---
## Related pages
- [[KL divergence]]
- [[Cyclical SG-MCMC]]
- [[Langevin dynamics]]
- [[Variance-corrected quantization]]
