---
type: paper
area: gp
areas: [gp, bayesian, physics-informed]
wikis: [ml]
source-ref: "Ranftl 2022, Phys. Sci. Forum 5, 11 (MaxEnt 2022), eqs. 1-15, Fig. 1"
tags: [gp, bayesian, physics-informed, ml]
authors: ["[[Sascha Ranftl]]"]
year: 2022
venue: "Physical Sciences Forum 5 (2022) 11, doi:10.3390/psf2022005011; MaxEnt 2022, Paris; arXiv:2209.12737"
file: "[[papers/Guassian Processes/Ranftl - A Connection between Probability, Physics and Neural Networks.pdf]]"
---

# A connection between probability, physics and neural networks (Ranftl 2022)

**Summary**: Builds a neural network that obeys a linear physical law before training. The constraint comes from the choice of activation function, not from a loss term.

The argument chains two known facts:
1. A one-hidden-layer Bayesian NN becomes a GP as its width goes to infinity (Neal). The GP kernel is fixed by the activation.
2. A GP obeys a linear differential equation exactly when its kernel satisfies a matching condition (van den Boogaart; Albert).

So pick the activation whose infinite-width kernel is a physics-consistent kernel. For the 1D Helmholtz equation the kernel is a cosine and the activation comes out as $\sin$.

This is the "Sascha's paper" that [[Mercer priors for BNNs (Alberts 2026)]] grew out of. Alberts and Bilionis thank Ranftl for the conversation that led to it.

**Authors**: Sascha Ranftl (TU Graz, Inst. of Theoretical Physics-Computational Physics; now Purdue ME) · **Year**: 2022 · **File**: [[papers/Guassian Processes/Ranftl - A Connection between Probability, Physics and Neural Networks.pdf]]

The PDF is the MDPI proceedings version, 10 pp. Printed "N of 10" matches PDF pages. References pp. 8-10.

---

## Problem

- PINNs only penalise the PDE residual in the loss (§2.2 p. 2). The trained network can still break the physics, and the weight $\lambda$ needs tuning.
- For GPs there is a "physical GP" route: build the kernel so every sample obeys the law (§2.1 p. 2). This is a hard constraint, not a weak one.
- Activations are usually chosen by trial and error. The paper asks for a principled way to choose them from the physics (§2.2).

## Method

- **Physical kernel** (§3.1, eqs. 1-4, pp. 3-4):
  - Zero-mean GP $g \sim \mathrm{GP}(0,k)$ and a linear operator $\hat O_x$ that annihilates it:

$$\hat O_x\, g(x) = 0$$

  - Example: Helmholtz, $\nabla^2 + \nu^2$ (eq. 3).
  - Van den Boogaart's condition (eq. 4): the GP obeys the law if and only if

$$\hat O_x \hat O_{x'}\, k(x,x')\big|_{x=x'} = 0$$

- **Mercer route** (eqs. 5-6, p. 4):
  - Write $k$ as a sum of basis functions $\varphi_i(x)\,M_{ij}\,\varphi_j(x')$.
  - Applying the operator to each basis function gives new functions $\psi_i$ (eq. 6).
  - Albert's idea: use fundamental solutions of the PDE as the basis.
- **NN-GP limit** (§3.2, eqs. 7-8, pp. 4-5):
  - One hidden layer, $N$ neurons, bounded activations $h_k$ (eq. 7).
  - Gaussian priors on output weights with variance $A^2/N$, identical neurons.
  - Then, as $N\to\infty$ (eq. 8):

$$k(x,x') = \sigma_b^2 + A^2\,\mathbb{E}_w\big[h(x;w)\,h(x';w)\big]$$

- **Physical activations** (§3.3, eqs. 9-11, p. 5):
  - Set the Mercer form equal to the NN covariance (eq. 9).
  - One solution (eq. 10): biases fixed, $M$ diagonal, a delta prior on the input weights, and each activation equal to a basis function $\varphi_m$. **The activations are the Mercer basis functions.**
  - Eq. 11 is the same statement with the operator applied to both sides. The author calls this an "inverse kernel trick".
- **Training** (§3.4, eq. 12, p. 6): data loss plus $\lambda$ times the physics residual. For the physics-constrained net the residual is zero by construction, so $\lambda$ drops out.

## Results

- **1D homogeneous Helmholtz** (§4, eqs. 13-15, Fig. 1, pp. 6-7):
  - Physical kernel (eq. 14), which splits into products of sines with a phase shift:

$$k(x,x') = \cos\alpha(x-x')$$

  - So the "Helmholtz activation" is $\sin$ (eq. 15). Frequency and phase are learned as weights and biases.
  - Data: 11 noisy points, 20% noise. Adam, learning rate 0.02. PINN weight $\lambda$ of 0.1.
  - Compared with a vanilla ReLU net and a ReLU PINN. The physics-constrained net "vastly outperforms" both (Fig. 1 p. 7).
  - With SGD the ReLU nets often did not converge within a few thousand steps; the sine net did, though more slowly (p. 6).
- **Observation** (§5 p. 7): the activation is the fundamental solution of the ODE, and the network is a Fourier series. The author notes the route is circular but consistent.

## Limitations

Stated (§5 pp. 7-8):
- Linear operators only. Non-linear operators on a GP don't give a GP. Linearisation is a possible fix.
- Real networks have finite width. How wide is wide enough is left open (answered in part by [[Physics-consistent infinite NNs (Ranftl 2023)]]).
- No tuning of architecture or hyperparameters. A well-tuned PINN might do as well. The paper does not claim the method beats PINNs in general.
- Open questions: deep nets, LSTMs, transformers; whether the limit holds during training; boundary conditions and symmetries.

Own notes:
- One toy problem with a known closed form; no error numbers in the text, only Fig. 1.
- The delta prior on input weights in eq. 10 means the hidden layer is not random in the usual sense, so the CLT step is used loosely **[unverified]**.

## Connections

- The infinite-width limit it relies on: [[Neural network Gaussian process]], [[Wide networks as GPs (Matthews 2018)]].
- Mercer expansion as the bridge: [[Mercer's theorem]], [[Karhunen-Loève expansion]].
- The weak-constraint alternative it argues against: [[PINN]], [[PINNs (Raissi 2019)]].
- Sine activations from a different motive: [[SIREN paper (Sitzmann 2020)]], [[Fourier features (Tancik 2020)]].
- Follow-up with width and generalisation tests: [[Physics-consistent infinite NNs (Ranftl 2023)]].
- The Purdue follow-on that moves the GP into the weight prior instead of the activation: [[Mercer priors for BNNs (Alberts 2026)]].
- Not in wiki:
  - Neal 1996 thesis, ch. 2 (ref. 4);
  - Williams 1996, Computing with infinite networks (ref. 25);
  - van den Boogaart 2001 (ref. 12);
  - Albert 2019, GPs for data fulfilling linear ODEs (ref. 3);
  - Jidling et al. 2017, linearly constrained GPs (ref. 13);
  - Pearce et al. 2019, expressive BNN priors (ref. 26).

%% refs:start %%
**Cites in this wiki**: [[Adam paper (Kingma 2015)]], [[Duvenaud thesis (Duvenaud 2014)]], [[NTK (Jacot 2018)]], [[PINNs (Raissi 2019)]], [[Physics-informed ML review (Karniadakis 2021)]]
**Cited by in this wiki**: [[IFT for engineering inverse problems (Alberts 2024)]], [[MAP uniqueness in IFT (Alberts 2025)]], [[Physics-consistent infinite NNs (Ranftl 2023)]]
%% refs:end %%

**Sources**: `papers/Guassian Processes/Ranftl - A Connection between Probability, Physics and Neural Networks.pdf`.
**Last updated**: 2026-12-11

---

## Related pages
- [[Neural network Gaussian process]]
- [[Mercer's theorem]]
- [[PINN]]
- [[Physics-consistent infinite NNs (Ranftl 2023)]]
- [[Mercer priors for BNNs (Alberts 2026)]]
