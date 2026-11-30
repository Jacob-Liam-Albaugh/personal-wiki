---
type: paper
area: ml
areas: [ml, stochastic]
wikis: [ml]
source-ref: "Nichol & Dhariwal 2021, ICML (PMLR 139), §2-6; Supplementary §1-8"
tags: [diffusion, generative]
authors: ["[[Alex Nichol]]", "[[Prafulla Dhariwal]]"]
year: 2021
venue: "Proceedings of the 38th ICML, PMLR 139, 2021"
file: "[[papers/Diffusion/Nichol, Dhariwal - Improved Denoising Diffusion Probabilistic Models.pdf]]"
---

# Improved DDPM (Nichol 2021)

**Summary**: Small changes to DDPM give competitive log-likelihoods while keeping sample quality. The changes are:
- learned reverse variances, interpolated between $\beta_t$ and $\tilde\beta_t$;
- a hybrid loss $L_{simple} + \lambda L_{vlb}$;
- a cosine noise schedule;
- importance-sampled $L_{vlb}$.

Learned variances also allow sampling in 50-100 steps instead of 4000. Against BigGAN-deep, it reaches similar FID with much higher recall.

**Authors**: Alex Nichol, Prafulla Dhariwal (equal contribution, OpenAI) · **Year**: 2021 · **File**: [[papers/Diffusion/Nichol, Dhariwal - Improved Denoising Diffusion Probabilistic Models.pdf]]

No printed page numbers; pages here are PDF pages.
- Main paper: 10 pp, eqs. 1-18.
- Supplement: separate PDF, `... - Supplementary.pdf`, 8 pp. It is the anonymous ICML submission version, with line numbers in the margin. Its tables and figures restart at 1, so this page writes "Supp. Table 1".

---

## Problem

- DDPM ([[DDPM (Ho 2020)]]) has good FID but weak log-likelihood. ImageNet 64² NLL is 3.77 bits/dim, against about 3.4-3.5 for the best models (Table 3 p. 6).
- Open questions (§1 p. 1):
  - Does DDPM cover all modes?
  - Does it scale to diverse data such as ImageNet?
  - Can images be sampled in few steps?
- DDPM review (§2 pp. 2-3):
  - forward process: eqs. 1-2;
  - marginal $q(x_t|x_0)$: eq. 8;
  - posterior $\tilde\mu_t, \tilde\beta_t$: eqs. 9-11;
  - VLB: eqs. 4-7;
  - $L_{simple}$: eq. 13.

## Method

All of §3 uses T = 4000; this alone takes ImageNet NLL from 3.99 to 3.77 (p. 3).

- **Learned variance** (§3.1 pp. 3-4):
  - Fig. 1 p. 3: $\tilde\beta_t/\beta_t \approx 1$ except near t = 0.
  - Fig. 2 p. 3: the first few steps dominate the VLB.
  - Parameterisation:

```
Sigma_theta = exp( v log beta_t
   + (1-v) log beta~_t )   (eq. 14)
```

  - $v$ is a network output, one per dimension, unconstrained.

- **Hybrid loss** (eq. 15 p. 4):

```
L_hybrid = L_simple
         + lambda L_vlb
lambda = 0.001
```

  - Stop-gradient on $\mu_\theta$ inside $L_{vlb}$, so $L_{vlb}$ only trains $\Sigma_\theta$.
  - Ablation of λ and the stop-gradient: Supp. Table 1 p. 1.

- **Cosine schedule** (§3.2 p. 4):

```
abar_t = f(t) / f(0)
f(t) = cos^2( (t/T + s)/(1+s)
              * pi/2 )   (eq. 16)
beta_t = 1 - abar_t/abar_{t-1}
clip beta_t <= 0.999
s = 0.008
```

  - Motivation: the linear schedule is nearly pure noise in its last quarter at 64² and 32² (Fig. 3 p. 4).
  - Skipping up to 20% of the reverse process barely hurts FID (Fig. 4 p. 4).
  - Fig. 5 p. 4 compares $\bar\alpha_t$ for the two schedules.
  - The linear schedule still works better at 256² (Supp. §2 p. 2).

- **Importance-sampled $L_{vlb}$** (§3.3 pp. 4-5):
  - Fig. 7 p. 5: $L_{vlb}$ has much higher gradient noise than $L_{hybrid}$.

```
L_vlb = E_{t~p_t}[ L_t / p_t ]
p_t ∝ sqrt(E[L_t^2])   (eq. 17)
```

  - $E[L_t^2]$ is kept as a history of the last 10 values per t. Sampling is uniform until every t has 10 values.
  - It does not help $L_{hybrid}$ (p. 5).

- **Fast sampling** (§4 p. 6):
  - Sample on a subsequence S of timesteps, with variances recomputed by eq. 18.
  - Learned $\Sigma_\theta$ rescales automatically because it interpolates between $\beta$ and $\tilde\beta$.
  - Striding: K evenly spaced reals in [1, T], rounded to integers.

- **Architecture** (Supp. §1 p. 1):
  - U-Net as in Ho 2020, with 4 attention heads and attention at both 16² and 8².
  - Timestep conditioning is $\mathrm{GroupNorm}(h)(w+1)+b$.
  - ImageNet 64² model: 120M parameters, about 39 GFLOPs per forward pass.
  - Adam, lr $10^{-4}$, batch 128, EMA 0.9999.
- **Class conditioning** (§5 p. 7): a class embedding is added to the timestep embedding.

## Results

**Table 1 (p. 5)**: ImageNet 64², NLL bits/dim / FID.

| Iters | Sched. | Loss | NLL | FID |
|---|---|---|---|---|
| 200K | lin, T=1K | simple | 3.99 | 32.5 |
| 200K | lin | simple | 3.77 | 31.3 |
| 200K | lin | hybrid | 3.66 | 32.2 |
| 200K | cos | simple | 3.68 | 27.0 |
| 200K | cos | hybrid | 3.62 | 28.0 |
| 200K | cos | vlb | 3.57 | 56.7 |
| 1.5M | cos | hybrid | 3.57 | 19.2 |
| 1.5M | cos | vlb | 3.53 | 40.1 |

All rows have T = 4K except the first.

- **Table 2 (p. 5)**, CIFAR-10, 500K iterations:
  - best NLL: cosine + $L_{vlb}$, 2.94 (FID 11.47);
  - best FID: linear + $L_{simple}$, 2.90.
- **Table 3 (p. 6)**, against other likelihood models. NLL bits/dim, ImageNet / CIFAR:
  - Improved DDPM: 3.53 / 2.94.
  - DDPM: 3.77 / 3.70.
  - Sparse Transformer: 3.44 / 2.80.
  - Competitive with convolutional models, behind transformers.
- **Fewer steps** (Fig. 8 p. 6):
  - $L_{hybrid}$ is near-optimal at 100 steps.
  - Fixed-variance $L_{simple}$ degrades far more.
  - DDIM is better below 50 steps and worse above. Same on LSUN bedroom 256² (Supp. Fig. 1 p. 2).
  - NLL with fewer steps: Supp. §5 p. 3, Fig. 5. Each t from 1 to T/K must be included, or NLL degrades.
- **Against GANs** (Table 4 p. 7), class-conditional ImageNet 64², 250 steps:

| Model | FID | Prec. | Recall |
|---|---|---|---|
| BigGAN-deep | 4.06 | 0.86 | 0.59 |
| Small (100M) | 6.92 | 0.77 | 0.72 |
| Large (270M) | 2.92 | 0.82 | 0.71 |

- **Scaling** (§6, Fig. 10 p. 8):
  - Base widths 64/96/128/192 channels (30M-270M parameters).
  - FID follows a power law in compute, $4.00 + (2.5\times10^{-25} C)^{-0.22}$.
  - NLL fits a power law less cleanly.
- **Supplement**:
  - ImageNet 256², two-stage (64² model plus upsampler): FID 12.3; single-stage 31.5; BigGAN-deep 7.0 (Supp. Table 2 p. 2).
  - Ensemble of $\theta_{hybrid}$ (middle steps) and $\theta_{vlb}$ (first and last 100 steps): FID 19.9, NLL 3.52 (Supp. §4 p. 3, Fig. 3).
  - Overfitting: CIFAR-10 and class-conditional ImageNet 64² overfit in FID. The cosine schedule overfits sooner. Remedy: early stopping and dropout (Supp. §6-7 p. 4, Figs. 6-7).

## Limitations

- $L_{vlb}$ gives the best NLL but much worse FID (Tables 1-2). The split is explained in Supp. Fig. 3: $\theta_{vlb}$ is better at the ends of the process, $\theta_{hybrid}$ in the middle.
- Still behind transformer models in NLL (Table 3).
- NLL scaling is unclear: irreducible loss or overfitting (pp. 7-8).
- The cosine form is arbitrary; any similar shape should work (p. 4).
- The unconditional ImageNet 64² FID uses 10K samples, which biases it upward (Supp. p. 1).

## Connections

- Base model: [[DDPM]], [[DDPM (Ho 2020)]]; the objective is an [[ELBO]] built from [[KL divergence]] terms.
- [[Noise schedule]]: this paper introduces the cosine schedule. [[Fourier space diffusion (Falck 2025)]] trains with it.
- Fast sampling against [[DDIM]] / [[DDIM (Song 2021)]], which was concurrent work (§4, §7).
- [[Score SDE (Song 2021)]]: concurrent work. The probability-flow ODE gives exact likelihood; its predictor-corrector sampling needs a tuned SNR (§7 p. 8).
- [[Score matching]], [[NCSNv2 (Song 2020)]]: the score-based view (§1).
- [[GAN]]: precision and recall comparison (§5).
- [[U-Net]] / [[U-Net paper (Ronneberger 2015)]]: the backbone.
- [[Diffusion models]]: overview.
- Not in wiki:
  - Sohl-Dickstein 2015 (original diffusion);
  - Kynkäänniemi 2019 (improved precision/recall);
  - McCandlish 2018 (gradient noise scale);
  - Dhariwal & Nichol 2021 (guided diffusion, the follow-up).

%% refs:start %%
**Cites in this wiki**: [[Adam paper (Kingma 2015)]], [[DDIM (Song 2021)]], [[NCSNv2 (Song 2020)]], [[Score SDE (Song 2021)]], [[VAE paper (Kingma 2014)]]
**Cited by in this wiki**: [[Classifier-free guidance (Ho 2022)]], [[EDM (Karras 2022)]], [[EDM2 (Karras 2024)]], [[Min-SNR weighting (Hang 2023)]]
%% refs:end %%

**Sources**: `papers/Diffusion/Nichol, Dhariwal - Improved Denoising Diffusion Probabilistic Models.pdf`, `papers/Diffusion/Nichol, Dhariwal - Improved Denoising Diffusion Probabilistic Models - Supplementary.pdf`.
**Last updated**: 2026-11-30

---

## Related pages
- [[DDPM (Ho 2020)]]
- [[DDPM]]
- [[Noise schedule]]
- [[DDIM (Song 2021)]]
- [[Diffusion models]]
- [[Fourier space diffusion (Falck 2025)]]
- [[EDM (Karras 2022)]]
- [[Min-SNR weighting (Hang 2023)]]
