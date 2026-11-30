---
type: paper
area: ml
areas: [ml, stochastic]
wikis: [ml]
source-ref: "Wang, Dou et al. 2026, Nat. Commun. 17:5749, eqs. 1-9, Theorems 1-3, Figs. 1-6"
tags: [diffusion, generative, operator-learning, pde]
authors: ["[[Sifan Wang]]", "[[Zehao Dou]]", "[[Siming Shan]]", "[[Tong-Rui Liu]]", "[[Lu Lu]]"]
year: 2026
venue: "Nature Communications 17:5749 (2026)"
file: "[[papers/Diffusion/Wang et al - FunDiff - Diffusion Models Over Function Spaces for Physics-Informed Generative Modeling.pdf]]"
---

# FunDiff (Wang 2026)

**Summary**: Generative modelling of continuous functions. Two stages:
1. A **function autoencoder** (FAE) maps discretised fields of any resolution to a fixed latent. Its decoder can be queried at any coordinate.
2. A rectified-flow **DiT** is trained in that latent space.

Physics enters only through the FAE: either as hard constraints in the decoder (periodic embedding, stream function, symmetrisation) or as a PDE-residual loss. The diffusion model never sees the physics.

The theory bounds the W1 error in function space as autoencoder error plus Lip(D) times the latent W1 error. It gives rates for RKHS and Barron balls and a matching minimax lower bound for the RKHS case, up to a poly(log log n) gap.

**Authors**: Sifan Wang, Zehao Dou (equal contribution), Siming Shan, Tong-Rui Liu, Lu Lu (Yale; École des Ponts) · **Year**: 2026 (received 7 Jul 2025) · **File**: [[papers/Diffusion/Wang et al - FunDiff - Diffusion Models Over Function Spaces for Physics-Informed Generative Modeling.pdf]]

Printed pages match PDF pages (15 pp.). The Supplementary (proofs C.1-C.4, baseline details D.1, Figs. S1-S6, notation Table S1) is not in this PDF. Code: github.com/sifanexisted/fundiff.

---

## Problem

- Diffusion and flow matching handle discrete data. Physics needs continuous fields that can be evaluated anywhere and obey physical laws (pp. 1-2).
- Existing function-space diffusion theory works at fixed discretisation and struggles with variable resolution (p. 2).
- Physics-informed diffusion (DiffusionPDE, PIDM) puts PDE residuals on discretised outputs. This adds discretisation error, and residuals can be undefined when states are unobserved (p. 2, p. 6).

## Method

- **Reduction to vectors** (p. 2):
  - encoder E: F → R^D;
  - decoder D: R^D → F;
  - run a vector generative oracle O(D, n) on the codes, then push its output through D.
- **Error split** (eq. 1 p. 3):

```
W1(P, P̂) ≤ E‖f − D∘E(f)‖₂
         + Lip(D) · W1(p, p̂)
```

  - First term: autoencoder error. Second: decoder robustness times the latent density error.
  - The latent dimension D trades reconstruction against the curse of dimension (p. 3).
- **Rates** (pp. 3-4):
  - Theorem 1, RKHS unit ball, polynomial decay μ_i ≍ i^(−2β):

```
W1 ≲ (log log n / log n)^β
```

  - Under exponential decay, a rate in (log n)^(γ/(1+γ)) is given; see Theorem 1 p. 3 for the exact form.
  - Theorem 2, Barron space with a two-layer ReLU decoder:

```
W1 ≲ sqrt( d log d / log n )
```

  - Theorem 3: minimax lower bound (1/log n)^β on the RKHS ball. It matches Theorem 1 up to poly(log log n).
  - All proofs are in the Supplementary (not in this PDF).
- **Architecture** (Fig. 1 p. 5; Methods pp. 12-13):
  - Encoder: ViT patches with interpolated positional embeddings, then a Perceiver cross-attention onto N learned latent queries, then L Transformer blocks.
  - Decoder: CViT-style cross-attention. Embedded query coordinates attend to the latents. Coordinates are embedded by Fourier features or grids.
  - Latent model: DiT with AdaLN-Zero.
  - Conditioning: encode coarse data c with the frozen FAE and add it to the input, z̃₁ = z₁ + E(c) (p. 12).
- **Training** (pp. 12-13):
  - Stage 1, FAE reconstruction MSE on randomly sampled query points.
  - Inputs are downsampled at random (1, 2, 4, 8) for resolution invariance.
  - Stage 2: freeze the FAE and train the DiT with rectified flow (eq. 9 p. 13):

```
z_τ = (1−τ) z1 + τ z0
L = E‖ z1 − z0 − g(z_τ, τ) ‖²
τ ~ U[0,1]
```

  - Sampling: ODE solve with 20-50 NFE (Runge-Kutta), then decode at any resolution.
  - Settings: 8-layer encoder, 4-layer decoder, 8 DiT blocks, width 256, AdamW. FAE batch 16 with 4096 query points; DiT batch 128 for 10^5 iterations (p. 13).
- **Physics priors in the FAE** (pp. 4-5):
  - PDE-residual loss on the decoded function, with derivatives by autodiff.
  - Periodicity: coordinate embedding [cos x, sin x, cos y, sin y] (eq. 4 p. 8).
  - Divergence-free flow: decode a stream function ψ, then u = ∂ψ/∂y, v = −∂ψ/∂x (eq. 3 p. 8).
  - Symmetry: average the decoder over reflections (p. 10):

```
D̂(z,x,y) = D(z,x,y)
  + D(z,1−x,y) + D(z,x,1−y)
  + D(z,1−x,1−y)
```

## Results

- **1D damped sinusoids** (Fig. 2 p. 6): with n = 16 to 256 training functions, the fitted parameter distributions approach the true uniforms. Shown as support for the theory.
- **Kolmogorov flow**, Re = 1000 (Fig. 3 p. 8):
  - Unconditional samples have near-zero divergence with the ψ-decoder.
  - Spectra match up to wavenumber O(10²), with spurious high-frequency energy beyond.
  - Reconstruction from noisy, low-resolution data beats FNO, ViT, UNet, CViT, DPOT, CNextU-Net, AViT, DPS, DiffusionPDE and Spatially-Aware Diffusion (Figs. 3c-e).
  - The divergence-free variant has lower error.
- **Burgers**, ν = 0.001 (Fig. 4 p. 9):
  - Loss weights w_data = 100, w_physics = 1 (p. 8).
  - Relative L2 under 10%; PDE residuals O(10⁻²).
  - Robust to 5× downsampling.
  - Removing the physics loss raises both error and residual (Fig. 4d).
- **Linear elasticity** (Lippmann-Schwinger RVE, Fig. 5 p. 10):
  - Upsamples 32² to 256² with exact symmetry; relative L2 5.12%.
  - A discrete-pixel autoencoder baseline breaks the symmetry (Supp. Fig. S6, not in this PDF).
- **Turbulent mass transfer** (RANS, Fig. 6 p. 11): infers pressure and obstacle SDF from noisy, sparse velocity, conditioned on the velocity latent.

## Limitations

- Spurious high-frequency energy in Kolmogorov samples (p. 8).
- Physics constraints act as FAE regularisers. Samples follow the data distribution; FunDiff is not a PDE solver (p. 2, p. 5).
- Only regular rectangular grids. Complex geometries and multiphysics are left as future work (pp. 11-12).
- The theory assumes an ideal vector oracle and RKHS or Barron support. The trained ViT/Perceiver FAE is not shown to meet these assumptions **[unverified]**.
- Proofs and baseline details are only in the Supplementary.

## Connections

- [[PISD (Gallon 2026)]] cites FunDiff as a possible learned encoder–decoder for its spectral diffusion.
- Latent rectified flow: [[Flow matching]], [[Flow matching tutorial (Chen 2024)]].
- Function-space data handling: [[Neural operator]], [[DeepONet (Lu 2021)]], [[FNO (Li 2021)]].
- Physics-residual loss as in [[PINN]]. Benchmark: [[Burgers equation]].
- Baseline for inverse problems: [[Diffusion posterior sampling]].
- Diffusion priors for turbulence: [[Generative priors for turbulence (Wang 2026)]].
- Theory tools: [[Wasserstein distance]], [[RKHS]].
- Building blocks: [[Transformer]], [[Fourier features (Tancik 2020)]].
- [[Diffusion models]]: overview.
- Not in wiki:
  - Peebles & Xie 2023 (DiT);
  - Liu 2023 (rectified flow);
  - Jaegle 2021 (Perceiver);
  - Wang 2025 (CViT);
  - Huang 2024 (DiffusionPDE);
  - Bastek 2025 (PIDM);
  - Lim 2025 and Pidstrigach 2024 (function-space diffusion);
  - Dupont 2022 (functa).

%% refs:start %%
**Cites in this wiki**: [[Attention is all you need (Vaswani 2017)]], [[Fourier features (Tancik 2020)]], [[Neural operator (Kovachki 2022)]], [[SIREN paper (Sitzmann 2020)]], [[U-Net paper (Ronneberger 2015)]], [[VAE paper (Kingma 2014)]]
**Cited by in this wiki**: [[PISD (Gallon 2026)]]
%% refs:end %%

**Sources**: `papers/Diffusion/Wang et al - FunDiff - Diffusion Models Over Function Spaces for Physics-Informed Generative Modeling.pdf`.
**Last updated**: 2026-11-30

---

## Related pages
- [[PISD (Gallon 2026)]]
- [[Flow matching]]
- [[Neural operator]]
- [[Generative priors for turbulence (Wang 2026)]]
- [[Diffusion models]]
