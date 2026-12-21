---
type: paper
area: stochastic
areas: [stochastic, bayesian, ml]
wikis: [ml]
source-ref: "Hänseroth, Wahlström, Schön, Seel, Ewering 2026, Conditional Diffusion Models for Amortized Bayesian System Identification, arXiv:2611.20666v1"
tags: [diffusion, bayesian, inverse-problems, sampling]
authors: ["[[Mike Hänseroth]]", "[[Niklas Wahlström]]", "[[Thomas B. Schön]]", "[[Thomas Seel]]", "[[Jan-Hendrik Ewering]]"]
year: 2026
venue: "arXiv:2611.20666 (submitted to IFAC)"
file: "[[papers/Diffusion/Hanseroth, Wahlstrom, Schon, Seel, Ewering - Conditional Diffusion Models for Amortized Bayesian System Identification.pdf]]"
---

# Conditional diffusion models for amortized Bayesian system identification (Hänseroth 2026)

**Summary**: Trains one conditional [[Diffusion models|diffusion model]] on simulated records of a known [[Stochastic state-space model]]. It then samples parameters, hidden states or missing measurements for a new record without rerunning [[Particle MCMC]]. An attention mask that follows the Markov structure lets a network trained on short windows run on longer records. State posteriors stay accurate there; parameter posteriors stay too wide.

**Authors**: Mike Hänseroth, Niklas Wahlström, Thomas B. Schön, Thomas Seel, Jan-Hendrik Ewering · **Year**: 2026 · **File**: [[papers/Diffusion/Hanseroth, Wahlstrom, Schon, Seel, Ewering - Conditional Diffusion Models for Amortized Bayesian System Identification.pdf]]

Preprint, version 1 (16 Nov 2026), not yet peer reviewed.

---

## Problem
The model is a hidden Markov model with known simulator and prior $p(\theta)$ (§2):

$$x^t\sim p(x^t\mid x^{t-1},\theta),\qquad y^t\sim p(y^t\mid x^t,\theta).$$

Collect everything in $v=(\theta,x^{0:T},y^{0:T})$. Each task is a conditional $p(v_u\mid v_o)$ of the same joint, with unknown part $v_u$ and observed part $v_o$ (eq. 3):

- joint inference of parameters and states
- state smoothing
- parameter inference
- reconstruction of missing measurements

PMMH ([[Particle MCMC (Andrieu 2010)]]) is asymptotically exact but must be rerun for every record, task and missing-data pattern. The paper wants three things at once (§1): fast amortized inference, a free choice of task, and any record length.

## Method
**Diffusion background (§3).** Noise is added only to the unknowns, with the variance-exploding kernel (eq. 4)

$$z_a=z_0+\sigma(a)\,\epsilon,\qquad \epsilon\sim\mathcal N(0,I).$$

The conditioning $c$ stays clean. The network is trained by denoising [[Score matching]] (eq. 6):

$$\mathbb E\big[\lambda(a)\,\lVert s_\psi(z_a,c,a)+\epsilon/\sigma(a)\rVert^2\big].$$

Samples come from the reverse SDE (eq. 5). The starting point is Simformer (Glöckler et al. 2024): each variable is a token, and a random conditioning mask during training gives all conditionals from one network.

**Three changes (§4).**
1. **Markov attention mask.** Parameters, states, measurements and inputs get separate token types. A state attends only to its neighbouring states, its own measurement and input, and $\theta$; the parameter tokens attend to everything. With $L$ layers, a state sees $L$ steps each way directly, and information can still travel through the parameter tokens. Cost is linear in $T$, against quadratic for dense attention.
2. **Rotary position encoding.** Time enters as relative distance, not absolute time. Parameter tokens carry no time.
3. **Windowed training.** Train on short windows of fixed or random width, then deploy on the full record.

**Hypotheses.** H1: short windows are enough for states, while parameters gain from wider ones. H2: state accuracy carries over to longer records, but the parameter posterior does not contract.

## Results
Four benchmarks: linear random walk, double well, controlled linear-Gaussian system and Lotka–Volterra. References are exact, grid-based or long PMMH chains. Error is the sliced Wasserstein distance over ten test records (§5.1). Training length is 50 steps with a budget of $10^5$ simulated steps.

- **One model, several tasks (§5.2, Fig. 4).** On Lotka–Volterra the same network does joint inference and fills in 15 consecutive removed measurements. The state posterior agrees with PMMH; the parameter posterior is in the right place but wider.
- **Accuracy (§5.3, Fig. 5A).** Eight times more training data lowers the error by 16–55%. The parameter error is still about two to five times that of PMMH.
- **Longer records (§5.3, Fig. 5B).** State accuracy holds from 50 to 250 steps, whereas the dense Simformer baseline's state error grows more than tenfold on the random walk. The parameter error roughly doubles on the random walk and the double well.
- **What carries it (Fig. 6).** The Markov mask, not the time encoding: with the mask, even no time encoding works.
- **Window width (§5.4, Fig. 7).** State error is flat from width 9. Parameters gain up to about 17–21 (double well, linear-Gaussian) or 41 (random walk). Random widths do about as well as the best fixed one.

Sampling time per 1000 effective samples on the random walk (§5.3, Fig. 5C):

| Record length | This model | PMMH |
|---|---|---|
| 50 | 7 s | 94 s |
| 250 | 43 s | 760 s |

## Limitations
- The result is approximate, and parameter uncertainty is overstated on records longer than the training windows (§5.3). Combining evidence across windows is left as future work (§7).
- It needs a known simulator and prior. Changing either means retraining.
- **Wiki note**: the timing table counts sampling only. The offline training cost has to be spread over many records before the method pays off.
- Benchmarks are low-dimensional, with at most two states, all measured with Gaussian noise. High-dimensional systems are future work (§7).
- State smoothing alone and parameter inference alone are named as tasks, but the experiments show only joint inference and reconstruction.

## Connections
- [[Particle MCMC (Andrieu 2010)]]: the exact method used as reference. Use it when the parameter posterior matters for one record; use this when many short records share one model.
- [[Amortized VI]] and [[Amortized VI for inverse problems (Karumuri 2024)]]: the same pay-once idea with a variational guide in place of a diffusion model.
- [[Diffusion posterior sampling]]: trains an unconditional prior and adds the likelihood when sampling. Here the conditioning is learned in training.
- [[Score SDE (Song 2021)]]: source of the variance-exploding SDE and its reversal.
- [[Attention is all you need (Vaswani 2017)]]: the transformer behind the score network.
- [[Kalman filter]] and [[Particle filter]]: classical state inference with parameters fixed.
- Not in wiki: Simformer (Glöckler et al. 2024), compositional simulation-based inference for time series (Glöckler et al. 2025), score-based data assimilation (Rozet & Louppe 2023), simulation-based inference review (Cranmer et al. 2020), RoFormer (Su et al. 2024).

%% refs:start %%
**Cites in this wiki**: [[Adam paper (Kingma 2015)]], [[DDPM (Ho 2020)]], [[Particle MCMC (Andrieu 2010)]], [[Score SDE (Song 2021)]]
%% refs:end %%

**Sources**: `papers/Diffusion/Hanseroth, Wahlstrom, Schon, Seel, Ewering - Conditional Diffusion Models for Amortized Bayesian System Identification.pdf`.
**Last updated**: 2026-12-21

---

## Related pages
- [[Diffusion models]] · [[Score matching]] · [[Diffusion posterior sampling]]
- [[Stochastic state-space model]] · [[Particle MCMC]] · [[Particle MCMC (Andrieu 2010)]]
- [[Amortized VI]] · [[Bayesian inverse problems]]
