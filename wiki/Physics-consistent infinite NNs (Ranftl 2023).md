---
type: paper
area: gp
areas: [gp, bayesian, physics-informed]
wikis: [ml]
source-ref: "Ranftl, Guan 2023, Phys. Sci. Forum 9, 15 (MaxEnt 2023), eqs. 1-11, Figs. 1-5"
tags: [gp, bayesian, physics-informed, ml]
authors: ["[[Sascha Ranftl]]", "[[Shaoheng Guan]]"]
year: 2023
venue: "Physical Sciences Forum 9 (2023) 15, doi:10.3390/psf2023009015; MaxEnt 2023, Garching"
file: "[[papers/Guassian Processes/Ranftl, Guan - Physics-Consistency Condition for Infinite Neural Networks.pdf]]"
---

# Physics-consistency condition for infinite neural networks (Ranftl 2023)

**Summary**: Follow-up to [[Physical activations from the NN-GP limit (Ranftl 2022)]]. It does two things.

- **Theory:** writes the physics-consistency condition for the network itself (eq. 8). The activation and the weight prior must be chosen together, not separately.
- **Experiments:** tests generalisation outside the training range (Fig. 2) and how fast a finite network becomes Gaussian (Figs. 3-5). About 100 neurons already look Gaussian.

**Authors**: Sascha Ranftl, Shaoheng Guan (TU Graz) · **Year**: 2023 · **File**: [[papers/Guassian Processes/Ranftl, Guan - Physics-Consistency Condition for Infinite Neural Networks.pdf]]

MDPI proceedings, 11 pp. Printed "N of 11" matches PDF pages. Code: github.com/guanshaoheng/gaussian_nn_tugraz.

---

## Problem

- Surrogates for costly forward models must learn from small data and still give physical predictions (§1 p. 1).
- The 2022 paper showed the idea on one example. Open questions: does it generalise outside the data, and how wide must the network be for the GP limit to hold (§1 p. 2)?

## Method

- **Physics-consistent GP** (§3.1, eqs. 1-5, pp. 3-4):
  - A linear operator maps a GP to a GP with kernel $\hat O_x \hat O^\dagger_{x'} k$ (eq. 3).
  - Condition on the kernel, eq. 4, as in the 2022 paper. Mercer form eq. 5.
  - Notes an extension to non-linear PDEs in the literature (ref. 25).
- **NN-GP equivalence** (§3.2, eqs. 6-7, Fig. 1, pp. 4-5):
  - One hidden layer, i.i.d. weights and biases, bounded activations (eq. 6).
  - The network covariance is an integral over the weight prior $p(\theta)$ (eq. 7). It can be solved numerically, sometimes analytically.
- **Physics-consistency condition for the NN** (§3.3, eq. 8, p. 5):
  - Put eq. 7 into eq. 4 and swap limit, expectation and derivative (needs uniform convergence).
  - The result is a condition on the pair (activation, prior):

$$\lim_{N\to\infty}\int \sum_{k,k'} v_k v_{k'}\,[\hat O h_k]\,[\hat O h_{k'}]\,p(\theta)\,d\theta = 0$$

  - So "the choice of activation and prior cannot be simply treated separately" (p. 5).
  - With diagonal Mercer weights and the input-weight variance going to zero, the activations become the Green's functions.
- **Training** (§3.4, eq. 9): data loss plus $\lambda$ times the residual. For the physics-consistent net the residual term is not needed.

## Results

- **Generalisation, 1D Helmholtz** (§4.1, eq. 10, Fig. 2, pp. 6-7):
  - Wavenumber constant $c$ of 6, data from $A\sin(\omega x+\phi)$ with $\mathcal{N}(0, 0.04^2)$ noise.
  - Three nets with 100 neurons: vanilla ReLU, ReLU PINN, and the $\sin$ net.
  - Test points lie outside the training range; early stopping on validation.
  - Fig. 2: the $\sin$ net has the smallest train-test gap. It trains as easily as the vanilla net, with no higher-order derivatives in the loss.
- **Convergence to Gaussian** (§4.2, Figs. 3-5, pp. 7-9):
  - Priors i.i.d. normal with standard deviations 5 ($\sigma_w$), 5 ($\sigma_b$), 1 ($\sigma_v$) and 0.1 ($\sigma_a$).
  - Fig. 3: scatter of outputs at inputs −0.2 and 0.4 for widths 1, 3, 10, with $\tanh$ and $\sin$.
  - Fig. 4: Monte Carlo kernel estimates (5000 samples) for ReLU, $\tanh$ and $\sin$, against the analytic ReLU kernel.
  - Fig. 5: KL divergence from the finite net to its Gaussian limit (eq. 11), for one to three layers. **Gaussian already at about 100 neurons.**
- Conclusion (§5 p. 9): faster convergence and better generalisation than data-only nets and PINNs on this example.

## Limitations

- Still one 1D linear ODE with a known sine solution.
- Fig. 2 and Fig. 5 are plots only; no numbers are given in the text.
- KL in eq. 11 is a histogram estimate on fixed inputs, so it checks marginals, not the full process **[unverified]**.
- Deep and non-linear cases are mentioned but not solved.

## Connections

- Parent paper: [[Physical activations from the NN-GP limit (Ranftl 2022)]].
- Infinite-width background: [[Neural network Gaussian process]], [[Wide networks as GPs (Matthews 2018)]], [[NTK (Jacot 2018)]].
- Weak-constraint baseline: [[PINN]].
- Same width question, other side: [[Mercer priors for BNNs (Alberts 2026)]] varies width and Mercer truncation and checks the result against Brownian motion.
- Not in wiki:
  - Ranftl 2023, "Physics-consistency of infinite neural networks", NeurIPS 2023 workshop (cited by Alberts & Bilionis as ref. 44);
  - Neal 1996 (ref. 9);
  - Rahimi & Recht, random Fourier features (ref. 41).

%% refs:start %%
**Cites in this wiki**: [[Duvenaud thesis (Duvenaud 2014)]], [[NTK (Jacot 2018)]], [[PINNs (Raissi 2019)]], [[Physical activations from the NN-GP limit (Ranftl 2022)]], [[Physics-informed ML review (Karniadakis 2021)]], [[When and why PINNs fail (Wang 2022)]]
**Cited by in this wiki**: [[IFT for engineering inverse problems (Alberts 2024)]], [[Mercer priors for BNNs (Alberts 2026)]]
%% refs:end %%

**Sources**: `papers/Guassian Processes/Ranftl, Guan - Physics-Consistency Condition for Infinite Neural Networks.pdf`.
**Last updated**: 2026-12-11

---

## Related pages
- [[Physical activations from the NN-GP limit (Ranftl 2022)]]
- [[Neural network Gaussian process]]
- [[PINN]]
- [[Mercer priors for BNNs (Alberts 2026)]]
