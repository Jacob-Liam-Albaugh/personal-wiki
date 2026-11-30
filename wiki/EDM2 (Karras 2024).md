---
type: paper
area: ml
areas: [ml, stochastic]
wikis: [ml]
source-ref: "Karras et al. 2024, CVPR, §2-5, Tables 1-3"
tags: [diffusion, generative]
authors: ["[[Tero Karras]]", "[[Miika Aittala]]", "[[Jaakko Lehtinen]]", "[[Janne Hellsten]]", "[[Timo Aila]]", "[[Samuli Laine]]"]
year: 2024
venue: "CVPR 2024, pp. 24174-24184"
file: "[[papers/Diffusion/Karras et al - Analyzing and Improving the Training Dynamics of Diffusion Models.pdf]]"
---

# EDM2 (Karras 2024)

**Summary**: Keeps the [[EDM (Karras 2022)]] formulation and redesigns the ADM U-Net so that activation, weight and update magnitudes stay balanced during training. The main tools are:
- forced weight normalisation;
- magnitude-preserving (MP) layers;
- an inverse-sqrt learning rate.

FID on ImageNet-512 (latent diffusion) falls from 8.00 to 2.56 at equal compute. The paper also introduces **post-hoc EMA**: the EMA length is chosen after training, from stored snapshots. Best results: ImageNet-512 FID 1.81, ImageNet-64 FID 1.33.

**Authors**: Tero Karras, Miika Aittala, Jaakko Lehtinen, Janne Hellsten, Timo Aila, Samuli Laine (NVIDIA, Aalto) · **Year**: 2024 · **File**: [[papers/Diffusion/Karras et al - Analyzing and Improving the Training Dynamics of Diffusion Models.pdf]]

Printed pages 24174-24184 are PDF pp. 1-11. Pages below are PDF pages. The appendices (layer definitions, App. C; EMA derivations) are not in this PDF. Code: github.com/NVlabs/edm2.

---

## Problem

- Training diffusion networks is chaotic: activation and weight magnitudes drift and grow, and layers learn at uneven effective rates (§1-2 pp. 1-2; Fig. 3 p. 4).
- EMA length strongly affects FID, but tuning it means retraining (§3 p. 5).
- Setup: ImageNet-512 in the latent space of the SD VAE, with 64×64×4 latents (§2 p. 2).

## Method

- **Table 1 p. 2**, ImageNet-512 FID without guidance:

| Config | Change | FID |
|---|---|---|
| A | EDM baseline (ADM U-Net) | 8.00 |
| B | minor improvements | 7.24 |
| C | architectural streamlining | 6.96 |
| D | MP learned layers | 3.75 |
| E | control effective lr | 3.02 |
| F | remove group norms | 2.71 |
| G | MP fixed-function layers | 2.56 |

- B includes loss weighting learned as uncertainty, after Kendall et al. (§2 p. 2).
- C includes cosine attention.
- D: weight normalisation, so each layer keeps the magnitude of its activations in expectation (§2.2 pp. 3-4).
- E (§2.3 p. 4):
  - forced weight normalisation (weights renormalised after each step);
  - inverse-sqrt learning-rate decay:

```
α(t) = α_ref
  / sqrt( max(t/t_ref, 1) )
```

- F: pixel norm replaces group norm.
- G (§2.4 p. 5):
  - MP-SiLU: divide by 0.596;
  - MP-add with blend t = 0.3;
  - MP-concat;
  - learned output gains.
- **Post-hoc EMA** (§3 pp. 5-6):
  - Power-function EMA (eq. 1 p. 5):

```
θ̂_γ(t) = (γ+1)/t^(γ+1)
   ∫_0^t τ^γ θ(τ) dτ
```

  - Per-step update (eq. 2 p. 5):

```
β_γ(t) = (1 - 1/t)^(γ+1)
```

  - Length as relative width (p. 5):

```
σ_rel = (γ+1)^(1/2)
  (γ+2)^(-1) (γ+3)^(-1/2)
```

  - Two EMAs are stored per snapshot: γ1 = 16.97 and γ2 = 6.94 (σ_rel 0.05 and 0.10).
  - A snapshot every ~8M images (4096 iterations).
  - Any σ_rel is reconstructed afterwards by least squares over the snapshots (p. 6).

## Results

- **Table 2 p. 7**, ImageNet-512 FID, NFE 63:

| Model | no CFG | w/ CFG | Mparams |
|---|---|---|---|
| XS | 3.53 | 2.91 | 125 |
| S | 2.56 | 2.23 | 280 |
| M | 2.25 | 2.01 | 498 |
| L | 2.06 | 1.88 | 777 |
| XL | 1.96 | 1.85 | 1119 |
| XXL | 1.91 | 1.81 | 1523 |

  - The previous record was StyleGAN-XL at 2.41 (p. 1).
- **Table 3 p. 8**, ImageNet-64 (pixel space, no CFG), NFE 63: S 1.58, M 1.43, L 1.33, XL 1.33. EDM's training gave 1.36.
- **EMA studies**:
  - Fig. 5 p. 7: the optimal σ_rel differs by config and model size, and the FID curve sharpens as the configs improve.
  - Fig. 6 p. 8: the optimal EMA length differs with and without guidance.
  - With the inverse-sqrt rate, the optimal σ_rel ∝ 1/(α_ref² t_ref) (p. 8).
- An XS unconditional model is enough as the CFG guide (p. 7).

## Limitations

- Results are mainly on ImageNet. Text-to-image and other domains are untested (§5 p. 8).
- The MP rules are derived for this U-Net; the paper says the approach should carry over to other architectures but does not test it (§5 p. 8) **[unverified]**.
- The magnitude analysis is empirical. Derivations are in appendices not included here.

## Connections

- Builds on [[EDM (Karras 2022)]]: same σ-ODE, preconditioning and sampler.
- Guidance: [[Classifier-free guidance (Ho 2022)]].
- Loss weighting across noise levels: compare [[Min-SNR weighting (Hang 2023)]].
- Backbone: [[U-Net]] (ADM variant).
- Optimiser: [[Adam paper (Kingma 2015)]].
- [[Diffusion models]]: overview.
- Not in wiki:
  - Dhariwal & Nichol 2021 (ADM);
  - Rombach 2022 (latent diffusion, SD VAE);
  - Kendall 2018 (uncertainty loss weighting);
  - Salimans & Kingma 2016 (weight normalisation).

%% refs:start %%
**Cites in this wiki**: [[Adam paper (Kingma 2015)]], [[Attention is all you need (Vaswani 2017)]], [[Classifier-free guidance (Ho 2022)]], [[DDIM (Song 2021)]], [[Dropout paper (Srivastava 2014)]], [[EDM (Karras 2022)]], [[Fourier features (Tancik 2020)]], [[Improved DDPM (Nichol 2021)]], [[Score SDE (Song 2021)]], [[U-Net paper (Ronneberger 2015)]]
%% refs:end %%

**Sources**: `papers/Diffusion/Karras et al - Analyzing and Improving the Training Dynamics of Diffusion Models.pdf`.
**Last updated**: 2026-11-30

---

## Related pages
- [[EDM (Karras 2022)]]
- [[Min-SNR weighting (Hang 2023)]]
- [[Classifier-free guidance (Ho 2022)]]
- [[Diffusion models]]
