---
type: paper
area: bayesian
areas: [bayesian, gp, ml]
wikis: [ml]
source-ref: "Tran, Rossi, Milios, Filippone 2022, JMLR 23, §3-6, App. A-C"
tags: [bayesian, gp, mcmc, ml]
authors: ["[[Ba-Hien Tran]]", "[[Simone Rossi]]", "[[Dimitrios Milios]]", "[[Maurizio Filippone]]"]
year: 2022
venue: "Journal of Machine Learning Research 23 (2022) 1-56"
file: "[[papers/Bayesian/Tran et al - All You Need is a Good Functional Prior for Bayesian Deep Learning.pdf]]"
---

# Good functional prior for BDL (Tran 2022)

**Summary**: Gaussian weight priors on a BNN induce an uncontrolled prior over functions; deep nets, for example, give flat functions (Fig. 1). The paper tunes the weight-prior hyperparameters so that the induced functional prior matches a target hierarchical GP. The fit minimises a sample-based 1-Wasserstein distance with a Lipschitz critic (WGAN-GP style). Posteriors are sampled with SGHMC. They beat fixed priors, tempered posteriors, deep ensembles and empirical-Bayes baselines.

**Authors**: Ba-Hien Tran, Simone Rossi, Dimitrios Milios, Maurizio Filippone · **Year**: 2022 · **File**: [[papers/Bayesian/Tran et al - All You Need is a Good Functional Prior for Bayesian Deep Learning.pdf]]

Printed page = PDF page (56 pp). Tables 3 and 7-11 are garbled in the text extraction; read them in the PDF.

---

## Problem

- Weight-space priors such as $N(0,1)$ are chosen for convenience. Their functional implications are uncontrolled, and they get worse with depth (§1 pp. 1-3, Fig. 1).
- Related work: §2, pp. 4-5. It covers Flam-Shepherd's KL matching, fBNN (Sun 2019) and the cold-posterior debate (Wenzel 2020).

## Method

- **Target** (eq. 8 p. 7): a hierarchical GP with an RBF kernel (eq. 7). Both $\alpha$ and $l$ are LogNormal. Samples are drawn by Gibbs, hyperparameters first (p. 8).
- **Objective** (eqs. 12-13, p. 9): $W_1$ between $p_{nn}(f;\psi)$ and $p_{gp}$ at measurement points $X_M$, minimised over $\psi$.
  - Uses the Kantorovich-Rubinstein dual (eq. 11 p. 8; Thms 1-3 in App. C pp. 46-49).
  - Critic: an MLP with 2 × 200 hidden units and softplus.
  - Gradient penalty (eq. 14 p. 10), λ = 10.
- **Prior families** (§4.2 pp. 11-12):
  - GPi-G: per-layer Gaussian, reparameterised (eq. 15).
  - GPi-H: inverse-gamma hyperpriors on the layer variances (p. 11).
  - GPi-NF: 4 planar flows (eqs. 16-18 p. 12); used on MLPs only.
- **Algorithm 1** (p. 13):
  - Inner critic loop, $n_{Lip}$ = 200 (Adagrad); outer loop RMSprop (App. A p. 33).
  - $X_M$ = training inputs plus uniform points (p. 10).
  - Cost per step is $O(n_{Lip} N_s^2 N_M^3)$ (p. 13).
- **Posterior**: SGHMC (eqs. 5-6 p. 7), scale-adapted (App. A.3 pp. 34-35). Setup: 4 chains, R-hat < 1.1 (p. 14).
- **Why Wasserstein, not KL** (§5.3, eq. 19, Fig. 5, pp. 16-18): the KL needs the intractable entropy of $p_{nn}$. KL variants improve and then degrade; Wasserstein improves steadily. This is measured by MMD² to the target (App. A.8 p. 38).

## Results

- **1D regression** (Fig. 3 pp. 14-15) and **banana classification** (Fig. 4): GPi priors keep the target lengthscale and amplitude. Fixed priors are overconfident in data gaps.
- **UCI regression and classification** (Figs. 6-8, pp. 19-22): GPi priors are best on most datasets and beat deep ensembles. Tempering helps only over-parameterised models (Fig. 7).
- **CIFAR10, Table 2 (p. 24)**: accuracy % / NLL.

| Model | Deep ens. | Best fixed | GPi-H |
|---|---|---|---|
| LeNet5 | 71.13/0.8548 | FH 75.22/0.7209 | 76.51/0.6952 |
| PreResNet20 | 87.77/0.3927 | FG+TS 87.70/0.3956 | 88.20/0.3808 |
| VGG16 | 81.96/0.7759 | FH 86.03/0.4345 | 87.03/0.4127 |

- **Class prior on MNIST** (Fig. 9 pp. 22-23): fixed priors put almost all mass on one class; GPi priors spread it nearly uniformly.
- **Shift and OOD**:
  - Covariate shift, CIFAR10-C (Fig. 10): GPi-H beats deep ensembles at every corruption level.
  - Small data: Fig. 11.
  - OOD entropy, MNIST vs NotMNIST (Fig. 12): GPi priors do better; deep ensembles and tempered posteriors are overconfident.
- **Cross-validation and empirical Bayes** (§6.5 pp. 26-29):
  - Grid CV (6561 configurations, about 3 CPU-months) is only slightly better than GPi-G (Fig. 13).
  - GPi-G beats fBNN and Laplace-marglik priors (Figs. 14-15).
- **Active learning** (Fig. 16 p. 30): GPi priors learn faster.
- **MAP** (§6.7, Figs. 17-19): see the PDF.
- **Full-batch HMC** (NUTS) against SGHMC: Table 11, p. 42.

## Limitations

- GP targets are heuristic; there is no theory that they are better (p. 5).
- Extra cost before inference, with GP sampling $O(N_M^3)$ (p. 13).
- GPi-NF parameters grow as $O(K N_{bnn})$ (p. 13).
- GP and BNN classes must be compatible; smooth activations are needed (pp. 3, 5).
- Future work (p. 32): normalising-flow priors, latent-variable models, a cheaper Wasserstein optimisation.

## Connections

- Concepts:
  - [[Bayesian neural networks]]: the priors problem, surveyed in [[Priors in Bayesian deep learning (Fortuin 2022)]].
  - [[Gaussian process]], [[Neural network Gaussian process]], [[Wide networks as GPs (Matthews 2018)]], and [[Hierarchical Bayesian model]] (the target).
  - [[Wasserstein distance]] with a [[GAN]]-style critic; [[KL divergence]] as the rejected alternative.
  - [[Normalizing flows]] (GPi-NF), [[SGHMC]], [[Hamiltonian Monte Carlo]], [[Active learning]], [[Reparameterization trick]].
- Physics counterpart: [[Learning functional priors and posteriors (Meng 2022)]]. It learns a functional prior with a Wasserstein GAN from data plus physics, then runs MCMC in latent space.
- Not in wiki: Wenzel 2020 (cold posteriors), Sun 2019 (fBNN), Immer 2021 (Laplace marglik), Lakshminarayanan 2017 (deep ensembles), Arjovsky 2017 / Gulrajani 2017 (WGAN, gradient penalty).

%% refs:start %%
**Cites in this wiki**: [[Cyclical SG-MCMC (Zhang 2020)]], [[GAN paper (Goodfellow 2014)]]
**Cited by in this wiki**: [[Learning functional priors and posteriors (Meng 2022)]], [[Priors in Bayesian deep learning (Fortuin 2022)]]
**Software cited**: [[software#PyTorch|PyTorch]]
%% refs:end %%

**Sources**: `papers/Bayesian/Tran et al - All You Need is a Good Functional Prior for Bayesian Deep Learning.pdf`.
**Last updated**: 2026-11-30

---

## Related pages
- [[Bayesian neural networks]]
- [[Priors in Bayesian deep learning (Fortuin 2022)]]
- [[Gaussian process]]
- [[Wasserstein distance]]
- [[SGHMC]]
- [[Learning functional priors and posteriors (Meng 2022)]]
