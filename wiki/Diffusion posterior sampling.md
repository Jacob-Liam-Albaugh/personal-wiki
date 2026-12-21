---
type: method
area: ml
areas: [ml, bayesian]
wikis: [ml]
source-ref: "Wang 2026, eqs. 7, 14-21"
tags: [diffusion, generative, inverse-problems, bayesian, sampling]
---

# Conditioning generative priors (posterior sampling)

> [!algorithm] Three training-free variants (Wang 2026)
> Target $p_\theta(x|y)\propto p_\theta(x)\,p(y|x)$ with $p(y|x)\propto e^{-\frac12\|y-H(x)\|^2_{\Sigma^{-1}}}$ (eq. 7).
> - DPS: $\nabla\log p_\theta(x|y)\approx\nabla\log p_\theta(x)+\nabla\log p(y|\hat x_0)$, $\hat x_0$ the denoised estimate (eqs. 16-17).
> - Guided flow matching: $\frac{dx}{d\tau}=v_\theta+\lambda(\tau)\nabla\log p(y|\hat x)$ (eq. 18).
> - Source space: sample $x_0\sim p(x_0|y)\propto p_0(x_0)\,p(y|T_\theta(x_0))$, then $x_1=T_\theta(x_0)$ (eqs. 19-21). D-Flow SGLD (ref. 29, not read) samples this with SGLD.

> [!question]
> Wang gives no rule for choosing among the three (Sec. VII.C).

## Origin in the score-SDE paper
Song et al. 2021 already condition the reverse SDE (eq. 14, p. 9):
$$\nabla\log p_t(x\mid y)=\nabla\log p_t(x)+\nabla\log p_t(y\mid x)$$
For inverse problems they use $s_{\theta^*}(x,t)+\nabla_x\log p_t(\hat y(t)\mid x)$, with $\hat y(t)$ a noised copy of the data (eq. 50, p. 32). They demonstrate class-conditional sampling, inpainting and colorization. See [[Score SDE (Song 2021)]].

Wiki note: source-space conditioning has the same shape as PIFT — a prior pushed forward through a map, sampled with [[SGLD]].

## Where it appears
- [[Generative priors for turbulence (Wang 2026)]].
- [[PISD (Gallon 2026)]]: DPS with an extra PDE-residual term, and the GD guidance step replaced by a frequency-aware Adam step (Alg. 1). On inverse Poisson this cuts error from 49% to 14% (Table 12); FunDPS also improves with Adam (21% → 17%, Table 10).
- [[Flow matching tutorial (Chen 2024)]]: the same idea for flow models. The guided velocity is $u_t(x\mid y)=u_t(x)+\sigma_t^2\frac{d\log(\alpha_t/\sigma_t)}{dt}\nabla_x\log p_{Y|t}(y\mid x)$ with a heuristic likelihood score (slides 131-133); stated caveats are linear corruption, Gaussian paths and random failures (slide 134). D-Flow instead optimizes the source point through the flow (slides 135-140).
- [[Inflationary flows (de Albuquerque 2024)]]: a different route to a posterior, pushing uncertainty through an invertible pfODE or running HMC in its latent space (very slow: about 40 minutes per sample, App. B.6).
- [[FunDiff (Wang 2026)]]: DPS as a baseline for Kolmogorov and Burgers reconstruction (Figs. 3-4).
- [[Diffusion system identification (Hänseroth 2026)]]: the alternative, where conditioning is learned in training by random masks, not added at sampling time (§3-4).

**Sources**: `papers/IFT/Wang - Generative priors for spatiotemporal turbulence.pdf`, `papers/Stochastic Methods/Kingma, Song, Sohl-Dickstein, Kumar, Ermon, Poole - Score-Based Generative Modeling Through Stochastic Differential Equations.pdf`, `papers/Diffusion/Chen, Lipman, Ben-Hamu - Flow Matching Tutorial.pdf`.
**Last updated**: 2026-12-21

---

## Related pages
- [[Diffusion models]] · [[Flow matching]] · [[Information field theory]] · [[Spectral diffusion]]
