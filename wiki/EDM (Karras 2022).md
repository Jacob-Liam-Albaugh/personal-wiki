---
type: paper
area: ml
areas: [ml, stochastic]
wikis: [ml]
source-ref: "Karras et al. 2022, NeurIPS 35, §2-5, Tables 1-2, Algs. 1-2"
tags: [diffusion, generative]
authors: ["[[Tero Karras]]", "[[Miika Aittala]]", "[[Timo Aila]]", "[[Samuli Laine]]"]
year: 2022
venue: "Advances in NeurIPS 35 (NeurIPS 2022)"
file: "[[papers/Diffusion/Karras et al - Elucidating the Design Space of Diffusion-Based Generative Models.pdf]]"
---

# EDM (Karras 2022)

**Summary**: Recasts VP, VE and DDIM diffusion as one ODE in noise level σ, then separates the design choices into sampling, preconditioning and training. Each choice is tuned on its own:
- a Heun 2nd-order sampler with a ρ = 7 step schedule;
- σ(t) = t, s(t) = 1;
- preconditioning c_skip, c_out, c_in, c_noise;
- a log-normal training σ distribution and a matching loss weight;
- an optional, separately tuned stochastic "churn" sampler.

The result is FID 1.79 on CIFAR-10 (conditional) at 35 NFE, and 1.36 on ImageNet-64.

**Authors**: Tero Karras, Miika Aittala, Timo Aila, Samuli Laine (NVIDIA) · **Year**: 2022 · **File**: [[papers/Diffusion/Karras et al - Elucidating the Design Space of Diffusion-Based Generative Models.pdf]]

Printed pages match PDF pages (13 pp.):
- main text pp. 1-10;
- references pp. 11-12;
- checklist p. 13.

The appendices (B-F: derivations, B.6 preconditioning, hyperparameters) are not in this PDF. Code: github.com/NVlabs/edm.

---

## Problem

- Diffusion papers bundle theory, sampler, network and training into one package, so it is unclear which choice matters (§1 p. 1).
- Goal: a common frame in which each component can be changed on its own (§2 pp. 2-3).

## Method

- **Common ODE** (eq. 1 p. 2):

```
dx = -σ'(t) σ(t)
     ∇_x log p(x; σ(t)) dt
```

  - General form with scaling s(t): Table 1 p. 3.
  - Denoiser loss: eq. 2 p. 3.
  - Score from denoiser (eq. 3 p. 3):

```
∇ log p(x; σ)
  = (D(x; σ) - x) / σ²
```

- **Table 1 p. 3**: VP, VE, iDDPM/DDIM and EDM written in the same terms. Rows cover the sampler, the network and preconditioning, and training.
- **Deterministic sampling** (§3 pp. 4-6):
  - Alg. 1 p. 5: Heun 2nd order. Drop lines 6-8 for Euler.
  - Step schedule (eq. 5 p. 5):

```
σ_i = ( σmax^(1/ρ)
  + i/(N-1)
  · (σmin^(1/ρ) - σmax^(1/ρ)) )^ρ
ρ = 7
```

  - σ(t) = t and s(t) = 1, as in DDIM. Trajectories are near-straight (Fig. 3 p. 6).
  - NFE cut by 7.3× (VP), 300× (VE), 3.2× (DDIM) at equal FID (p. 6).
- **Stochastic sampling** (§4 pp. 6-8):
  - Alg. 2 p. 7: add noise (γ_i), then a Heun step. SDE family: eq. 6 p. 6.
  - Knobs: S_churn, S_tmin, S_tmax, S_noise. γ_i = S_churn/N inside [S_tmin, S_tmax], clamped (p. 8).
  - Too much churn loses detail and drifts colours. The paper blames a non-conservative D_θ (p. 8).
- **Preconditioning and training** (§5 pp. 8-10):

```
D(x;σ) = c_skip x
  + c_out F(c_in x; c_noise)   (eq. 7 p. 8)
```

  - Effective target of F_θ: eq. 8 p. 9.
  - EDM choices (Table 1 p. 3):

```
c_skip = σd² / (σ² + σd²)
c_out  = σ σd / sqrt(σ² + σd²)
c_in   = 1 / sqrt(σ² + σd²)
c_noise = ln(σ) / 4
λ(σ) = (σ² + σd²) / (σ σd)²
ln σ ~ N(Pmean, Pstd²)
Pmean = -1.2, Pstd = 1.2
σd = 0.5
σmin = 0.002, σmax = 80
```

  - c_in and c_out give unit-variance inputs and targets; c_skip minimises error amplification. Derivation: App. B.6 (not in this PDF).
  - Non-leaky augmentation conditions the network on the augmentation (config F).

## Results

- **Table 2 p. 9**, FID by training config (deterministic sampler):

| Config | C10 cond VP | C10 uncond VP |
|---|---|---|
| A baseline | 2.48 | 3.01 |
| B hyperparams | 2.18 | 2.51 |
| C capacity | 2.08 | 2.31 |
| D precond | 2.09 | 2.29 |
| E loss | 1.88 | 2.05 |
| F augment | 1.79 | 1.97 |

  - NFE: 35 (CIFAR-10), 79 (FFHQ, AFHQv2 64²).
  - VE drops from 3.11 to 1.79 conditional; FFHQ VE from 25.95 to 2.53.
- **ImageNet-64** (p. 10):
  - the sampler alone on the pre-trained ADM model: 2.07 → 1.55;
  - retrained with EDM training: 1.36.
- Figures:
  - Fig. 2 p. 4: FID against NFE for the sampler steps;
  - Fig. 4 p. 8: the stochastic sampler ablation;
  - Fig. 5 p. 10: training σ distribution against loss.

## Limitations

- Stochastic-sampler parameters are heuristic and set per case by grid search (p. 8).
- The non-conservative denoiser is suggested, not proved (p. 8).
- Choices may need re-tuning at higher resolution (§6 p. 10).
- Compute: about 250 MWh on V100s for the project (societal impact, p. 10).
- How stochastic sampling interacts with the training objective is left open (p. 10).

## Connections

- One frame for [[DDPM (Ho 2020)]], [[Improved DDPM (Nichol 2021)]], [[DDIM (Song 2021)]] and [[Score SDE (Song 2021)]].
- [[Noise schedule]]: σ(t) = t, ρ-schedule at sampling, log-normal at training.
- [[Score matching]]: denoiser-score link, eq. 3.
- Follow-ups:
  - [[EDM2 (Karras 2024)]] keeps the EDM formulation and fixes the network;
  - [[Min-SNR weighting (Hang 2023)]] uses the EDM Heun sampler.
- [[Diffusion models]]: overview.
- Not in wiki:
  - Dhariwal & Nichol 2021 (ADM);
  - Karras 2020 (ADA augmentation);
  - Song 2020 (NCSN++ / DDPM++ networks).

%% refs:start %%
**Cites in this wiki**: [[Classifier-free guidance (Ho 2022)]], [[DDIM (Song 2021)]], [[DDPM (Ho 2020)]], [[Improved DDPM (Nichol 2021)]], [[Score SDE (Song 2021)]]
**Cited by in this wiki**: [[EDM2 (Karras 2024)]], [[Inflationary flows (de Albuquerque 2024)]], [[Min-SNR weighting (Hang 2023)]], [[PISD (Gallon 2026)]]
%% refs:end %%

**Sources**: `papers/Diffusion/Karras et al - Elucidating the Design Space of Diffusion-Based Generative Models.pdf`.
**Last updated**: 2026-11-30

---

## Related pages
- [[EDM2 (Karras 2024)]]
- [[Min-SNR weighting (Hang 2023)]]
- [[Score SDE (Song 2021)]]
- [[DDIM (Song 2021)]]
- [[Noise schedule]]
- [[Diffusion models]]
