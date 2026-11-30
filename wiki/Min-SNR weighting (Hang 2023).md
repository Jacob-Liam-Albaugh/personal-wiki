---
type: paper
area: ml
areas: [ml, stochastic]
wikis: [ml]
source-ref: "Hang et al. 2023, ICCV, §3-4, Theorem 1, Tables 1-5"
tags: [diffusion, generative]
authors: ["[[Tiankai Hang]]", "[[Shuyang Gu]]", "[[Chen Li]]", "[[Jianmin Bao]]", "[[Dong Chen]]", "[[Han Hu]]", "[[Xin Geng]]", "[[Baining Guo]]"]
year: 2023
venue: "ICCV 2023, pp. 7441-7451"
file: "[[papers/Diffusion/Hang et al - Efficient Diffusion Training via Min-SNR Weighting Strategy.pdf]]"
---

# Min-SNR weighting (Hang 2023)

**Summary**: Treats diffusion training as multi-task learning, one task per timestep. The tasks' gradients conflict, which slows convergence. The paper approximates a Pareto-optimal weighting with a clipped SNR weight:

```
w_t = min{ SNR(t), γ }
γ = 5
```

Training converges 3.4× faster than the baseline weighting. FIDs: ImageNet-256 2.06 (a new record at the time), ImageNet-64 2.28, CelebA-64 1.60.

**Authors**: Tiankai Hang, Shuyang Gu, Chen Li, Jianmin Bao, Dong Chen, Han Hu, Xin Geng, Baining Guo (Southeast Univ., Microsoft Research Asia) · **Year**: 2023 · **File**: [[papers/Diffusion/Hang et al - Efficient Diffusion Training via Min-SNR Weighting Strategy.pdf]]

Printed pages 7441-7451 are PDF pp. 1-11. Pages below are PDF pages. The supplement (proof of Theorem 1, training details) is not in this PDF.

---

## Problem

- Diffusion training converges slowly (§1 p. 1).
- Fine-tuning on one range of timesteps hurts the others, so timestep tasks conflict (Fig. 2 p. 3).
- Exact Pareto weighting (MGDA-style) per iteration is unstable and costly (Fig. 3 p. 4; §1 p. 2).

## Method

- **Setup** (§3.1 p. 3): x0-prediction loss with SNR(t) = α_t²/σ_t² (eq. 5 p. 3).
- **Pareto view** (§3.2-3.3 pp. 3-5):
  - Ideal update direction: eqs. 6-11.
  - Theorem 1 (p. 4): the min-norm combination of per-task gradients gives Pareto stationarity, after Désidéri. Proof in the supplement.
  - Solved approximately by gradient descent over the weights (eqs. 12-13 p. 5).
  - Fig. 4 p. 5: Min-SNR-γ gets close to the solved Pareto objective without solving it.
- **Min-SNR-γ** (§3.4 p. 5): cap the SNR weight at γ. Low-noise steps are no longer over-weighted.
- **Other targets** (p. 6):

```
ε-pred: w_t = min{ γ/SNR(t), 1 }
v-pred: w_t = min{SNR(t), γ}
              / (SNR(t) + 1)
```

  - With ε-prediction, the SNR strategy reduces to the constant weight.
- **Training setup** (§4 pp. 5-6):
  - ViT (U-ViT style) and U-Net backbones;
  - ImageNet-256 in LDM latent space;
  - T = 1000 with the cosine schedule of [[Improved DDPM (Nichol 2021)]];
  - sampling with the EDM Heun sampler [[EDM (Karras 2022)]] and classifier-free guidance.

## Results

- **Convergence** (Figs. 5-6 p. 6):
  - Fig. 5: Min-SNR-γ converges fastest for x0, ε and v prediction.
  - ε-prediction with the const or Max-SNR-γ weight diverges.
  - Fig. 6: per-timestep losses under each weighting.
  - About 3.4× faster convergence (Fig. 1 p. 1).
- **Ablations**:
  - Table 1 p. 7: U-Net backbone;
  - Table 2 p. 7: choice of γ **[unverified]**.
- **Final FID** (Tables 3-5 p. 8):
  - CelebA 64² unconditional, U-Net 59M: 1.60;
  - ImageNet 64² conditional, ViT-L 269M: 2.28;
  - ImageNet 256² conditional, ViT-XL 451M, x0-prediction with Min-SNR-5: 2.06.

## Limitations

- γ is a hand-set hyperparameter (default 5). Its sensitivity is in the ablations only.
- The Pareto link is approximate. Min-SNR-γ is compared to the solved objective empirically (Fig. 4), not derived.
- The Theorem 1 proof and setup details are in the supplement, which is not in this PDF.

## Connections

- Loss weighting over noise levels; compare EDM's λ(σ) and log-normal σ in [[EDM (Karras 2022)]], and the learned weighting in [[EDM2 (Karras 2024)]].
- [[Noise schedule]]: SNR(t) is set by the schedule; the cosine schedule is from [[Improved DDPM (Nichol 2021)]].
- [[DDPM (Ho 2020)]]: L_simple is the constant-weight ε case.
- Guidance: [[Classifier-free guidance (Ho 2022)]].
- [[Diffusion models]]: overview.
- Not in wiki:
  - Sener & Koltun 2018 (multi-task as multi-objective);
  - Désidéri 2012 (MGDA);
  - Bao 2023 (U-ViT);
  - Rombach 2022 (LDM);
  - Salimans & Ho 2022 (v-prediction).

%% refs:start %%
**Cites in this wiki**: [[Adam paper (Kingma 2015)]], [[Classifier-free guidance (Ho 2022)]], [[EDM (Karras 2022)]], [[Improved DDPM (Nichol 2021)]], [[U-Net paper (Ronneberger 2015)]]
%% refs:end %%

**Sources**: `papers/Diffusion/Hang et al - Efficient Diffusion Training via Min-SNR Weighting Strategy.pdf`.
**Last updated**: 2026-11-30

---

## Related pages
- [[EDM (Karras 2022)]]
- [[EDM2 (Karras 2024)]]
- [[Improved DDPM (Nichol 2021)]]
- [[Noise schedule]]
- [[Diffusion models]]
