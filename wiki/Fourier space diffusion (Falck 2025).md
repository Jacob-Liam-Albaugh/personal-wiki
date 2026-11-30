---
type: paper
area: ml
areas: [ml, stochastic]
wikis: [ml]
source-ref: "Falck et al. 2025, arXiv:2505.11278, §2-4, App. A-B"
tags: [diffusion, generative, signals]
authors: ["[[Fabian Falck]]", "[[Teodora Pandeva]]", "[[Kiarash Zahirnia]]", "[[Rachel Lawrence]]", "[[Richard E. Turner]]", "[[Edward Meeds]]", "[[Javier Zazo]]", "[[Sushrut Karmalkar]]"]
year: 2025
venue: "arXiv:2505.11278v1 (Microsoft Research preprint)"
file: "[[papers/Diffusion/Falck et al - A Fourier Space Perspective on Diffusion Models.pdf]]"
---

# Fourier space diffusion (Falck 2025)

**Summary**: In Fourier space, DDPM's white noise drowns the high frequencies of power-law data faster and earlier than the low ones. That makes the reverse step non-Gaussian at high frequencies, so they are generated badly. The fix is to noise each frequency in proportion to its signal variance (EqualSNR). FID stays about the same and high-frequency fidelity is clearly better.

**Authors**: Fabian Falck, Teodora Pandeva, Kiarash Zahirnia, Rachel Lawrence, Richard Turner, Edward Meeds, Javier Zazo, Sushrut Karmalkar · **Year**: 2025 · **File**: [[papers/Diffusion/Falck et al - A Fourier Space Perspective on Diffusion Models.pdf]]

Printed page = PDF page (41 pp). Main-text eqs. 1-7; appendix eqs. 8-14.

---

## Problem

- Images, video, audio and proteins have Fourier variance $C_i$ that decays as a power law in frequency (§1, pp. 1-3).
- With $y_t = F x_t$, DDPM noise stays white in Fourier space (eq. 4, p. 3; App. A.1.3 p. 13). The per-frequency SNR is

```
s_t(i) = abar_t C_i / (1 - abar_t)    (eq. 6, p. 3)
```

- High frequencies have low SNR at every $t$, so they are noised first and generated last (Fig. 2 p. 4).

## Method

- **Gaussian assumption fails**: $q(y_{t-1}\mid y_t)$ is far from Gaussian where SNR falls fast.
  - Prop. 1 p. 4, informal; Prop. 3 pp. 17-18 gives a TV lower bound.
  - KL to the best Gaussian (§3.1, p. 5, Fig. 3):
    - DDPM: low freq 3.1e-4, high freq 1.8e-2.
    - EqualSNR: 1.0e-4 and 1.3e-4.
- **General forward process** (Def. 2 pp. 5-6 = Def. 3, eqs. 8-9 pp. 13-14):

```
y_t = sqrt(abar_t) y_0
    + sqrt(1 - abar_t) eps
eps ~ CN(0, Sigma)
s_t(i) = abar_t C_i
       / ((1 - abar_t) Sigma_ii)
```

  - EqualSNR: $\Sigma_{ii} = c\,C_i$ (variance-preserving at $c=1$).
  - FlippedSNR: $\Sigma_{ii} = C_i/C_{d-i}$ (p. 14).
- **Lemma 1** (p. 16): equal SNR in every direction iff $\mathrm{Cov}(s) = c\,\mathrm{Cov}(\epsilon)$.
- **Calibration** (A.3 p. 14): choose the EqualSNR $\bar\alpha_t$ so its SNR equals the frequency-average DDPM SNR.
- **Training**, Alg. 1 p. 6:
  - The network runs in pixel space, $\hat y_0 = (F\circ f_\theta)(F^{-1}y_t, t)$.
  - Loss $\lVert C^{-1/2}(y_0-\hat y_0)\rVert^2$.
  - Prop. 2 p. 15: this is ELBO maximisation.
- **Sampling**, Alg. 2 p. 6: DDIM run in Fourier space, starting from $y_T \sim \mathcal{CN}(0, C)$.

## Results

Data: CIFAR10 32², CelebA 64², LSUN Church 128². Training: 800k steps, cosine schedule, HF Diffusers UNet (p. 21).

Reverse mirrors forward (Fig. 4 p. 7; Figs. 22-27 pp. 33-38). DDPM generates high frequencies last; EqualSNR generates all frequencies at the same rate.

**Table 1 (p. 7)**: Clean-FID, T = 50/100/200/1000. Row labels as printed.

| Row | CIFAR10 | CelebA | LSUN |
|---|---|---|---|
| DDPM sched. | 18.63/18.01/17.68/17.7 | 10.10/8.72/8.30/8.62 | 29.36/25.36/24.03/23.22 |
| EqualSNR (cal.) | 16.00/15.91/15.76/15.73 | 9.45/8.79/8.62/8.56 | 19.42/19.75/19.90/19.80 |
| DDPM (cal.) | 16.64/14.69/14.07/13.85 | 12.65/7.88/6.54/6.59 | 40.31/26.4/22.05/20.09 |
| EqualSNR | 15.44/14.56/14.13/13.63 | 12.99/11.64/10.96/10.37 | 27.13/25.68/24.81/24.05 |

- Text p. 8: overall on par. On LSUN, calibrated EqualSNR beats every DDPM variant. EqualSNR saturates at smaller T.
- Table 4 p. 22 gives torcheval FID; the values differ but the layout is the same.

**Table 2 (p. 7)**: real-vs-generated classifier on the top 5/15/25% frequency bands (CIFAR10). Its features are a spectral slope and intercept (Dzanic 2020). Chance is 0.5.
- DDPM accuracy: 0.624 / 0.643 / 0.654.
- EqualSNR accuracy: 0.516 / 0.521 / 0.518.
- Low-band control, Table 3 p. 21: both near chance.
- Spectral profiles: Fig. 5 p. 8.

**Dots** (Fig. 6 p. 8; App. B.3 p. 20): sparse white pixels on 32² images. DDPM over-generates dots; EqualSNR gets the count right. The dot range is 46-50 on p. 8 but 48-50 on p. 20.

**FlippedSNR** fails to train for every schedule and T tried (p. 29).

## Limitations

App. B, p. 19:
- Largest images are 128².
- FlippedSNR failure is not proven to be fundamental.
- Only imaging benchmarks are tested.

Elsewhere:
- FID may miss high-frequency defects (p. 8).
- The §3.1 analysis covers the stochastic DDPM sampler. The DDIM case is only claimed (p. 6).
- The classifier is deliberately weak (p. 7).

## Connections

- Concepts:
  - [[Spectral diffusion]]: a diffusion forward process designed in Fourier space.
  - [[Noise schedule]]: a schedule per frequency rather than one scalar.
  - [[Diffusion models]], [[DDPM]], [[DDIM]], [[ELBO]].
- Baselines and samplers: [[DDPM (Ho 2020)]] (the white-noise baseline), [[DDIM (Song 2021)]] (sampler in Alg. 2), [[Score SDE (Song 2021)]].
- Fourier side: [[Fourier transform]], [[Power spectrum estimation]]. The $C_i$ are a diagonal prior power spectrum, as in [[Information field theory]]. Wiki note: that link is not made in the paper.
- [[Spectral bias]] ([[Spectral bias (Rahaman 2019)]]): the network-side counterpart of the frequency hierarchy.
- [[PISD (Gallon 2026)]]: also runs diffusion in spectral space, for PDE fields.
- Not in wiki: Dieleman 2024 blog ("diffusion is spectral autoregression"), the paper's motivation; Gerdes 2024 (GUD), which proposes EqualSNR concurrently; Rissanen 2022 (inverse heat dissipation); Kingma 2021 (VDM).

%% refs:start %%
**Cites in this wiki**: [[Score SDE (Song 2021)]], [[Spectral bias (Rahaman 2019)]], [[U-Net paper (Ronneberger 2015)]]
%% refs:end %%

**Sources**: `papers/Diffusion/Falck et al - A Fourier Space Perspective on Diffusion Models.pdf`.
**Last updated**: 2026-11-30

---

## Related pages
- [[Spectral diffusion]]
- [[Noise schedule]]
- [[Diffusion models]]
- [[DDPM (Ho 2020)]]
- [[DDIM (Song 2021)]]
- [[Spectral bias]]
- [[Fourier transform]]
- [[Improved DDPM (Nichol 2021)]]: source of the cosine schedule used in training (p. 21)
