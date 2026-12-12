---
type: paper
area: physics-informed
areas: [physics-informed, bayesian, operators]
wikis: [ml]
source-ref: "Meng, Yang, Mao, del Águila Ferrandis, Karniadakis 2022, J. Comput. Phys. 457, 111073, §2-3, App. A-E"
tags: [physics-informed, bayesian, generative, mcmc, operators, uq]
authors: ["[[Xuhui Meng]]", "[[Liu Yang]]", "[[Zhiping Mao]]", "[[José del Águila Ferrandis]]", "[[George Em Karniadakis]]"]
year: 2022
venue: "Journal of Computational Physics 457 (2022) 111073, doi:10.1016/j.jcp.2022.111073"
file: "[[papers/Physics Informed Architectures/Meng et al - Learning functional priors and posteriors from data and physics.pdf]]"
---

# Learning functional priors and posteriors (Meng 2022)

**Summary**: The method works in two stages.
1. A physics-informed GAN (PI-GAN, WGAN-GP) learns a functional prior from historical snapshots. The PDE enters through a PINN or a DeepONet.
2. On new sparse, noisy data, NUTS samples the posterior of the low-dimensional GAN latent $\xi$ under a physics-informed likelihood.

The learned priors beat GP, B-PINN and MAML baselines and give sensible uncertainty from very few sensors.

**Authors**: Xuhui Meng, Liu Yang, Zhiping Mao, José del Águila Ferrandis, George Em Karniadakis · **Year**: 2022 · **File**: [[papers/Physics Informed Architectures/Meng et al - Learning functional priors and posteriors from data and physics.pdf]]

Printed page = PDF page (22 pp). The first two authors contributed equally (p. 1).

---

## Problem

- Extrapolate or infer a physical field from a few gappy, noisy measurements, with uncertainty quantification.
- Use many historical snapshots of the same physics as prior knowledge (§1 pp. 2-3; Fig. 1 p. 3).
- Data setup: eqs. 1-3, p. 4. The PDE $\mathcal N_x u = f$ has boundary operator $\mathcal B_x$. Snapshots are $T_j = (U_j, F_j, B_j)$.
- Inference runs in latent space: for example 40 dimensions, against 2,701 BNN weights (p. 3).

## Method

- **PI-GAN prior** (§2.1, pp. 4-6): WGAN-GP losses (eqs. 4-6, p. 5), with λ = 0.1 and a 5:1 discriminator:generator update ratio. Physics enters in one of two ways:
  - **PINN** (eq. 7 p. 5): $\tilde u = G_\eta(x;\xi)$, $\tilde f = \mathcal N_x G_\eta$, $\tilde b = \mathcal B_x G_\eta$.
  - **DeepONet** (eqs. 8-9 p. 6; Fig. 3): generators produce $f$ (and $b$). A pretrained DeepONet $\tilde S$ maps them to $u$, so the method needs no PDE residual.
- **Posterior** (§2.2, eqs. 10-11 p. 7):

```
P(xi | D) ∝ P(D_u|xi) P(D_f|xi)
            P(D_b|xi) N(xi; 0, I)
```

  - Each likelihood factor is Gaussian. NUTS draws M = 1,000 samples of $\xi$, which are pushed through the generator.
- **Generator** (§2.3 p. 7): $G(x;\xi) = \tilde g(x)\cdot\tilde h(\xi)$. The form is inspired by the Karhunen-Loève expansion, with a ResNet-like $h(\xi) = \xi + h^*(\xi)$.
- App. B (pp. 17-19): this generator makes NUTS about 15 min, against about 8 h for the PI-GAN generator of Yang 2020.
- Hyperparameters: Tables D.1-D.2, p. 20.

## Results

Mostly plots; few numbers.
- **§3.1 Meta-learning sine** (pp. 8-10, Fig. 4): $u = A\sin\omega x$; the test task is $\sin 10x$ from 4 noisy points.
  - MAML gets the phase but not the amplitude. GPR is bounded but has wide uncertainty. PI-GAN is accurate with a small std.
  - Every method fails on the out-of-prior test $0.95\sin 12.5x$.
- **§3.2 PINN, diffusion-reaction** (pp. 10-11, Figs. 5-6): $0.01u_{xx} - k_r u^3 = f$.
  - Forward problem: errors are far smaller than B-PINN's.
  - Inverse problem, $k_r = 0.4e^{-u}$: errors within 2 std.
- **§3.3 Fractional diffusion with DeepONet** (pp. 12-13, Fig. 7): true $\alpha$ = 1.4523, predicted 1.5187 ± 0.1333 (p. 13).
- **§3.4 2D Darcy flow with DeepONet** (pp. 13-14, Fig. 8): $K = \exp(\text{KL, 100 terms})$; errors within 2 std.
- **§3.5 Marine riser** (pp. 14-16, Figs. 9-11): NDP experimental data, sliding-window snapshots (Fig. 2). Error is lower with 3 sensors than with 1.
- **Robustness**: Student-t noise (App. E p. 21) and M = 100 to 10,000 (Fig. D.15 p. 21) give similar results.

## Limitations

- A prior trained in Wasserstein distance need not give a correct conditional or posterior.
  - App. C (pp. 19-20) gives a counterexample where $Q_n \to T$ but every conditional is a Dirac delta.
  - Vanilla HMC can underestimate uncertainty (p. 16, p. 20).
- No posterior guarantee; it works empirically with the right generator and sampler (p. 20).
- The right latent size $d_\xi$ is open; 20-100 works in practice (p. 19).
- Out-of-prior truths cannot be recovered (p. 10).
- Mini-batch extensions (SG-HMC, flows) are claimed, not shown (p. 1).

## Connections

- [[Physics-informed prior]]: the prior is learned from data plus physics rather than chosen.
- [[GAN]] with a Wasserstein critic ([[Wasserstein distance]]); see [[GAN paper (Goodfellow 2014)]].
- PDE encoders: [[PINN]] / [[PINNs (Raissi 2019)]]; [[DeepONet]] / [[DeepONet (Lu 2021)]].
- Sampler: [[NUTS]] ([[Hamiltonian Monte Carlo]]).
- Generator form: [[Karhunen-Loève expansion]]. Darcy case: [[Darcy flow]].
- Baselines: [[Gaussian process]] regression and [[Bayesian neural networks]] (B-PINN, Yang 2021, not in the wiki). MAML (Finn 2017) is not in the wiki either.
- Same idea in deep learning: [[Good functional prior for BDL (Tran 2022)]]. It also matches a functional prior with a Wasserstein critic, but in the BNN weight space rather than a GAN latent.
- Context: [[Physics-informed ML review (Karniadakis 2021)]].

%% refs:start %%
**Cites in this wiki**: [[DeepONet (Lu 2021)]], [[Good functional prior for BDL (Tran 2022)]], [[PINNs (Raissi 2019)]]
**Cited by in this wiki**: [[IFT for engineering inverse problems (Alberts 2024)]], [[Mercer priors for BNNs (Alberts 2026)]], [[PIFT (Alberts 2023)]]
%% refs:end %%

**Sources**: `papers/Physics Informed Architectures/Meng et al - Learning functional priors and posteriors from data and physics.pdf`.
**Last updated**: 2026-11-30

---

## Related pages
- [[Physics-informed prior]]
- [[GAN]]
- [[DeepONet]]
- [[PINN]]
- [[NUTS]]
- [[Good functional prior for BDL (Tran 2022)]]
