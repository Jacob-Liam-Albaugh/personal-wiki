---
type: paper
area: bayesian
areas: [bayesian, gp, inverse-problems]
wikis: [ml, lab]
source-ref: "Alberts, Bilionis 2026, arXiv:2510.23745v2, eqs. 2.1-5.2, Prop. 3.1, Alg. 1, Tables 1, Figs. 1-15"
tags: [bayesian, gp, mcmc, inverse-problems, uq]
authors: ["[[Alexander Alberts]]", "[[Ilias Bilionis]]"]
year: 2026
venue: "arXiv:2510.23745v2 [stat.ML] (6 Mar 2026); arXiv page lists CMAME, doi:10.1016/j.cma.2026.118896"
file: "[[papers/Guassian Processes/Alberts, Bilionis - Bayesian neural networks with interpretable priors from Mercer kernels.pdf]]"
---

# Bayesian neural networks with interpretable priors from Mercer kernels (Alberts 2026)

**Summary**: A prior on the **weights** of a BNN so that its samples look like draws from a chosen GP. The activation function is left alone.

The usual i.i.d. Gaussian weight prior gives a GP only at infinite width, with a kernel fixed by the activation. Matching a given GP that way needs a custom activation, as in [[Physical activations from the NN-GP limit (Ranftl 2022)]].

Instead, write the GP's Gaussian measure as a formal density and plug in the network:

$$p(\theta) \propto \exp\!\big(-\tfrac12\langle u_\theta,\ S^{-1}u_\theta\rangle\big)$$

$S^{-1}$ is expanded with Mercer's theorem. The double integral is estimated by Monte Carlo over domain points and random eigen-indices. SGLD samples it.

The authors thank Sascha Ranftl for the conversation that led to the idea (p. 30).

**Authors**: Alex Alberts, Ilias Bilionis (Purdue ME) · **Year**: 2026 (v1 Oct 2025; v2 6 Mar 2026) · **File**: [[papers/Guassian Processes/Alberts, Bilionis - Bayesian neural networks with interpretable priors from Mercer kernels.pdf]]

Printed page numbers match PDF pages (35 pp.: main text pp. 1-30, references pp. 31-35). The journal version (CMAME, per the arXiv page) was not checked **[unverified]**.

---

## Problem

- BNN priors are rarely meaningful: an i.i.d. Gaussian on weights says little about the output function (§1 p. 1, §2.1 p. 3).
- GPs are interpretable but scale cubically. Sparse GPs, KISS-GP and separable kernels need structure or grids. The KL expansion needs many terms in high dimensions (§2.1 p. 4).
- Prior work (§2.2 pp. 4-5):
  - fit the prior to a GP by an objective, which ties you to one inference method;
  - change the architecture, case by case;
  - the ridgelet prior (Matsubara et al.), which matches the GP but costs cubic in layer width and suffers in high input dimension.

## Method

- **BNN** (eq. 2.1 p. 3): $L$ layers, fixed activation $h$. Data are a forward map $R(u)$ plus Gaussian noise $\gamma$.
- **Target** (Thm 3.1 p. 5): a GP with $\int k(t,t)\,dt < \infty$ induces a Gaussian measure on $L^2(\Omega)$ with covariance operator $S$.
- **Formal density** (eqs. 3.1-3.2, pp. 5-6):
  - Path-integral form of the measure, borrowed from [[Information field theory]].
  - Replace $u$ by $u_\theta$; on finite $\theta$ this is a proper density (eq. 3.2).
- **Mercer expansion of the precision** (Thm 3.2, eq. 3.3, p. 7):

$$k^{-1}(s,t) = \sum_n \lambda_n^{-1}\,\varphi_n(s)\,\varphi_n(t)$$

- **Unbiased estimator** (Prop. 3.1, eq. 3.5, p. 8):
  - Each inner product $\langle u_\theta, \varphi_n\rangle$ is a uniform Monte Carlo average over the domain.
  - The sum over $n$ is importance-sampled from any mass function $p(n)$.
  - The two inner products **must use separate minibatches**, or the estimate is biased (Remark 3.2 p. 9).
- **Sampler**: Algorithm 1 (p. 10), SGLD with this estimate.
- **Practical version** (§3.1, eq. 3.7, pp. 10-11): truncate at $K$ eigenpairs and draw $n$ uniformly. The authors call uniform a poor but workable choice.
- **Designing kernels** (§3.2, pp. 11-13):
  - Any orthonormal set and summable positive eigenvalues define a kernel (eq. 3.8). So you can specify the GP by its spectrum alone.
  - Squared-exponential eigenfunctions became unstable after about 100 terms (p. 11).
  - Laplacian-type priors $\mathcal{N}(0, \Delta^{-\alpha})$ have sine eigenfunctions. Lemmas 3.1-3.2 give the smoothness for $\alpha > d/2$.
- **Cost** (§3.3, Fig. 1, Table 1, pp. 13-15):
  - One estimate costs $O(NMD)$: eigen-indices × domain points × parameters.
  - Compared with a naive GP and KISS-GP for posterior-predictive sampling. The Mercer prior wins past about 100 test points (low-cost case) and handles beyond a billion test points on one H100 (high-cost case). This is a FLOP estimate, not a timing.
- **Hyperparameters** (§3.4, eq. 3.9, pp. 15-16): kernel hyperparameters are held fixed in all examples. An empirical-Bayes gradient (posterior minus prior expected energy gradient) is proposed, as in [[PIFT (Alberts 2023)]].
- **Implementation**: Equinox and JAX; BlackJAX SGLD (p. 17).

## Results

- **Brownian motion** (§4, Figs. 2-10, pp. 16-23):
  - Network is $t\,f(t;\theta)$ so it starts at zero; one sigmoid layer plus Fourier features.
  - 1000 eigenpairs ($K$), 100 subsampled per step, 10,000 domain points.
  - Covariance error at most about 0.04 against $\min(s,t)$ (Fig. 4a); the text says "≈ 0.43" but calls it under 5% **[unverified]**.
  - Time-slice marginals match the normal (Fig. 4b).
  - Twenty eigenpairs (99% of variance) captures the trend but misses fine features (Fig. 5).
  - Two-sample KS test passes at about 1000 eigenpairs (Fig. 7). It fails near the start of the interval, put down to the $t\,f$ parameterisation.
  - Width: better up to 1000 neurons, then flat (Figs. 8-10). Extra layers made it worse (p. 22).
  - Samples stay smooth: the prior needs $u_\theta$ differentiable, i.e. in the RKHS, which the GP itself almost never visits (p. 19).
- **Brownian bridge** (§4.3, Figs. 11-12): max covariance error 0.024.
- **Heteroscedastic GP regression, motorcycle data** (§5.1, Fig. 13, pp. 25-26):
  - Mean and noise standard deviation are both BNNs with $\Delta^{-2}$ Mercer priors (1500 neurons, 32 Fourier features).
  - Data minibatched with SGLD; posterior evaluated on a million points.
- **Periodic BNN, Mauna Loa CO2** (§5.2, Fig. 14, pp. 26-28):
  - Hand-built kernel: 11 periodic Fourier functions with rapidly decaying eigenvalues.
  - Extrapolates 2 years ahead with the periodic trend and growing uncertainty. An i.i.d.-prior deep BNN does not keep the period.
- **Nonlinear inverse problem, OFI thermal conductivity** (§5.3, eq. 5.2, Fig. 15, pp. 28-30):
  - Steady 1D heat equation, 51 measurements, noise 2.5 K.
  - Prior on softplus of $\kappa(T)$ is $\mathcal{N}(0,\Delta^{-2})$, as a 32-neuron BNN with 100 eigenpairs.
  - A million SGLD steps from the MAP. Matches the published values, with some gap at high temperature.
  - Same dataset as [[IFT thermal conductivity (Alberts 2026)]].

## Limitations

Stated:
- No proof that the BNN converges to the GP as width and $K$ grow; only numerical evidence (§6 p. 30).
- Needs the eigenpairs analytically, or via Nyström (p. 13).
- SGLD mixes slowly; cost $O(TNMD)$ per independent sample (p. 14).
- Hyperparameters are fixed; learning them jointly biases the result unless $Z(\lambda)$ is handled (§3.4).
- Wide shallow networks work best; depth hurt.

Own notes:
- Applications compare mainly by eye (Figs. 13-15). There's no RMSE or coverage table against a GP baseline **[unverified]**.
- Fig. 4a's colour bar and the text's 0.43 disagree; see Results.

## Connections

- The activation-function route it replaces: [[Physical activations from the NN-GP limit (Ranftl 2022)]], [[Physics-consistent infinite NNs (Ranftl 2023)]] (Ranftl's NeurIPS 2023 workshop paper is ref. 44).
- Infinite-width background: [[Neural network Gaussian process]], [[Wide networks as GPs (Matthews 2018)]], [[Bayesian neural networks]].
- Spectral tools: [[Mercer's theorem]], [[Karhunen-Loève expansion]], [[RKHS]], [[Kernel integral operator]], [[Gaussian processes and kernel methods (Kanagawa 2018)]].
- Same lab, same field-theory density and SGLD: [[PIFT (Alberts 2023)]], [[Information field theory]], [[IFT thermal conductivity (Alberts 2026)]].
- Sampler: [[SGLD]], [[SGLD (Welling 2011)]], [[Cyclical SG-MCMC]].
- Spectral-bias fix used in every net: [[Fourier features (Tancik 2020)]].
- Other function-space BNN priors: [[Priors in Bayesian deep learning (Fortuin 2022)]], [[Good functional prior for BDL (Tran 2022)]].
- Target processes: [[Brownian motion]], [[Wiener process]].
- Not in wiki:
  - Matsubara et al., ridgelet prior (ref. 33);
  - Neal 1996 (ref. 36); Williams 1996 (ref. 59);
  - Stuart 2010, Bayesian inverse problems (ref. 51);
  - Wilson & Nickisch, KISS-GP (ref. 63);
  - Sun et al., functional variational BNNs (ref. 52).

%% refs:start %%
**Cites in this wiki**: [[Adam paper (Kingma 2015)]], [[Cyclical SG-MCMC (Zhang 2020)]], [[Fourier features (Tancik 2020)]], [[Learning functional priors and posteriors (Meng 2022)]], [[PIFT (Alberts 2023)]], [[Physics-consistent infinite NNs (Ranftl 2023)]], [[SGLD (Welling 2011)]], [[Wide networks as GPs (Matthews 2018)]]
**Software cited**: [[software#JAX|JAX]]
%% refs:end %%

**Sources**: `papers/Guassian Processes/Alberts, Bilionis - Bayesian neural networks with interpretable priors from Mercer kernels.pdf`.
**Last updated**: 2026-12-11

---

## Related pages
- [[Bayesian neural networks]]
- [[Neural network Gaussian process]]
- [[Mercer's theorem]]
- [[PIFT (Alberts 2023)]]
- [[Physical activations from the NN-GP limit (Ranftl 2022)]]
- [[SGLD]]
