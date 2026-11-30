---
type: definition
area: stochastic
areas: [stochastic, math]
wikis: [ml]
source-ref: "Song et al. 2021, App. D.1, eqs. 35-37, pp. 16-17"
tags: [sampling, pde]
---

# Fokker-Planck equation

> [!definition] Kolmogorov forward equation (Song et al. 2021, eq. 35, p. 16)
> For $dx=f(x,t)\,dt+G(x,t)\,dw$ the marginal density $p_t$ obeys
> $$\partial_tp_t=-\sum_i\partial_i[f_ip_t]+\tfrac12\sum_{i,j}\partial_i\partial_j\Big[\textstyle\sum_kG_{ik}G_{jk}\,p_t\Big]$$
>
> (source: `papers/Stochastic Methods/Kingma, Song, Sohl-Dickstein, Kumar, Ermon, Poole - Score-Based Generative Modeling Through Stochastic Differential Equations.pdf`, p. 16)

**Intuition**: the SDE moves particles; Fokker-Planck moves the density. Drift transports it and diffusion spreads it.

## As a continuity equation
Song et al. pull the diffusion term into the drift (eqs. 36-37):
$$\partial_tp_t=-\nabla\cdot(\tilde f\,p_t)$$
$$\tilde f=f-\tfrac12\nabla\cdot[GG^\top]-\tfrac12GG^\top\nabla\log p_t$$
This is a Liouville equation with no diffusion, so the ODE $\dot x=\tilde f$ has the same marginals. That ODE is the [[Diffusion models#Probability-flow ODE|probability-flow ODE]]. Song et al. credit the idea to Maoutsa et al. 2020.

Song et al. also note that for non-affine drift, the DSM transition kernel can be got by solving this equation (p. 5).

## Where it appears
- [[Score SDE (Song 2021)]].
- [[Inflationary flows (de Albuquerque 2024)]]: Gaussian smoothing $p_0*\mathcal N(0,C(t))$ solves the equation with zero drift and $GG^\top=\dot C$ (eqs. 3, 5; App. A.1).
- [[Diesel PM as OU process (Bolt 2026)]]: the Gaussian Green's function of the OU Fokker-Planck equation gives the exact transition likelihood used for training.
- [[Brownian motion]]: Einstein's diffusion equation for the particle density is the simplest case (source: Einstein 1905, eq. 10, [[Brownian movement (Einstein 1905)]]).
- Random initial data: for $\dot x=f(x,t)$ with $x_0\sim p_0$ the density of $X_t$ obeys

  $$\partial_t p=-\nabla\cdot(f\,p),\qquad p(x,0)=p_0(x)$$

  derived from a flux balance on a volume $V$ and the divergence theorem. It is not the general form (that needs SDEs) and is hopeless to solve in high dimension. The exponential-decay example $\dot x=-\lambda x$, $x_0\sim\mathcal N(\mu_0,\sigma_0^2)$ gives $\partial_t p=\lambda\,\partial_x(x\,p)$ and a Gaussian $p$, checked against Monte Carlo: [[Sensitivity analysis]] (source: `up/sensitivity_analysis/05_fokker_planck.ipynb`).
- Wiki note: for $\dot x=-\lambda x$ the book gives

  $$\sigma_t^2=\sigma_0^2e^{-2\lambda t}+\tfrac{\mu_0^2}{2\lambda}(1-e^{-2\lambda t})$$

  The map is linear, so the variance is $\sigma_0^2e^{-2\lambda t}$ and the extra term does not belong. The notebook code uses the same wrong formula.
- Naming: with no diffusion term the equation is the Liouville (continuity) equation.
- [[Ornstein-Uhlenbeck process]] and [[Geometric Brownian motion]] are SDEs whose densities obey a Fokker-Planck equation (Wiki note; the book does not state it) (source: sinverse/sodes).
- [[Brownian motion]]: Einstein's diffusion equation for the particle density is the simplest case (source: Einstein 1905, eq. 10, [[Brownian movement (Einstein 1905)]]).

**Examples**: [[Exponential decay ODE with random inputs]] (see [[Examples catalogue]])
**Covered in**: ASML book up/sensitivity_analysis (ME 697 2.1)
**Sources**: `papers/Stochastic Methods/Kingma, Song, Sohl-Dickstein, Kumar, Ermon, Poole - Score-Based Generative Modeling Through Stochastic Differential Equations.pdf`.
**Last updated**: 2026-11-06

---

## Related pages
- [[Diffusion models]] · [[Langevin dynamics]] · [[SDE-BNN (Xu 2022)]]
