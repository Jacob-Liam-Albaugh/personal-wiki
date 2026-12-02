---
type: paper
area: bayesian
areas: [bayesian, inverse-problems]
wikis: [ml, lab]
source-ref: "Manikkan, Karava, Bilionis 2026, Int. J. Therm. Sci. 230, 111148, eqs. 1-24, Tables 1-5, Figs. 1-18"
tags: [bayesian, inverse-problems, uq, mcmc]
authors: ["[[Sreehari Manikkan]]", "[[Panagiota Karava]]", "[[Ilias Bilionis]]"]
year: 2026
venue: "International Journal of Thermal Sciences 230 (2026) 111148, doi:10.1016/j.ijthermalsci.2026.111148"
file: "[[papers/Bayesian/Manikkan, Karava, Bilionis - Entropy switch for Bayesian thermal network discovery.pdf]]"
---

# Entropy switch for Bayesian thermal network discovery (Manikkan 2026)

**Summary**: Bayesian discovery of the structure of a thermal RC network, not just its R and C values.

Start from one over-parameterised RC network. Pass every dimensionless parameter through a ReLU, $S(\theta)=\max(0,\theta)$. A negative sample switches that resistor, capacitor or heat source OFF.

The prior is allowed to put mass on negative values. The posterior mass above zero is then the **inclusion probability** of that component.

So one NUTS run infers parameters and network structure together. There is no separate calibration of each candidate model.

Tested on:
- a synthetic 4R3C network;
- four real offices (1 day of training, 9 days of forecast);
- two real homes (36 h of good forecast).

**Authors**: Sreehari Manikkan, Panagiota Karava, Ilias Bilionis (Purdue ME; Purdue Civil Eng. and Herrick Labs) · **Year**: 2026 (online 26 Jul 2026) · **File**: [[papers/Bayesian/Manikkan, Karava, Bilionis - Entropy switch for Bayesian thermal network discovery.pdf]]

Printed page numbers match PDF pages (19 pp.). Main text pp. 1-16, references after.

Appendices A-D (Proposition 1, dataset details, trace plots, $\hat R$ and ESS) are in a separate Supplementary Material that is **not** in this PDF.

Code: github.com/PredictiveScienceLab/entropy_switch_thermal_rc_paper. Special issue "Physics-Informed Machine Learning in Thermal Sciences".

---

## Problem

- RC models are used for buildings, batteries, motors and electronics (§1 p. 1).
- Choosing the network structure today means calibrating many candidate models one at a time. They are then compared by RMSE, likelihood ratio, AIC or BIC (§1 p. 2).
- Most of that work gives point estimates with no UQ. Table 1 (p. 3) sorts prior studies by model selection, parameter identification and UQ.
- With many candidate structures this is too slow. It also gives no uncertainty over which structure is right.
- Stated motivation: digital twins of systems where an expert can't step in, such as deep-space habitats (p. 2).

## Method

- **Switch idea** (§2.1.1, Fig. 1 p. 3):
  - Each heat flow, capacitance and source gets a switch, ON (1) or OFF (0).
  - OFF removes the parameter from the model, so the output no longer depends on it. This is Proposition 1, in the supplement.
- **Nodes** (§2.1.2 p. 3):
  - One **primary** node (always present) sets the scales for the dimensionless equations.
  - **Secondary** nodes may or may not be present.
- **Primary node** (eqs. 1-2, p. 3). Dimensionless form:

$$\frac{d\hat T}{d\hat t}=\alpha_j(\hat T_j-\hat T)+\beta\hat Q$$

  - Here $\alpha_j = t_s/(R_jC)$ and $\beta = Q_s t_s/(C\bar T)$.
- **Why "entropy"** (eqs. 3-6, p. 4):
  - Two nodes in isolation have entropy generation $\alpha_j(\hat T_j-\hat T)^2/(\hat T_j\hat T)$.
  - The second law asks for this to be non-negative, which forces $\alpha_j \ge 0$.
  - The switch is the indicator $\alpha_j\ge 0$. Switch times parameter is $\max(0,\alpha_j)$, the ReLU.
  - So the switch needs no extra parameter.
- **Full state equations** (eq. 7 primary, eq. 10 secondary, p. 4):

$$\frac{d\hat T}{d\hat t}=S(\alpha_j)(\hat T_j-\hat T)+S(\beta)\hat Q$$

  - Secondary: the same with $S(\gamma_j)$ (capacitance), $S(\eta_{j,k})$ (node coupling) and $S(\beta_{j,l})$ (source share).
- **Probabilistic model** (§2.2.1, eqs. 11-14, pp. 4-5):
  - Deterministic ODE $\dot x = f(x,t;S(\theta),u)$.
  - Observations $y = Hx + \epsilon$ with Gaussian noise of unknown variance.
  - Unknowns: $\theta$, the initial state $x_0$ and the noise $\sigma$. No process noise, on purpose (p. 4).
  - Solver: Tsitouras 5/4 in diffrax (JAX), differentiable.
  - Priors: $x_0 \sim \mathcal{N}(0.5,\,0.25)$ per state and $\sigma\sim\mathrm{Exp}(1)$.
- **Mixture prior** (§2.2.2, eqs. 15-17, p. 5):

$$p(\theta_i)=s_{p_i}\,p_{\mathrm{ON}}(\theta_i)+(1-s_{p_i})\,p_{\mathrm{OFF}}(\theta_i)$$

  - $s_{p_i}$ is the prior inclusion probability.
  - $p_{\mathrm{OFF}}$ lives on the negative axis. Its exact form is arbitrary, but density and slope must match at $\theta_i = 0$ (eqs. 16-17).
  - In practice one truncated normal $\mathrm{TN}(0,\sigma_\theta,-\infty,h_\theta)$ covers both halves (§3 p. 6).
  - For $\gamma$ and $\eta$: $\sigma_\theta=h_\theta=10$, so $s_{p_i}=0.41$. For $\beta_{j,l}$: $\sigma_\theta=2$, $h_\theta=1$, so $s_{p_i}=0.28$.
- **Posterior inclusion probability** (p. 5): $s_i = P(\theta_i \ge 0 \mid y)$.
- **Model selection** (§2.2.3, eqs. 18-19, p. 5):
  - Each posterior sample gives a switch configuration, one of up to $2^n$ subnetworks.
  - $S_\pi$ is the most frequent configuration among the samples.
  - The paper warns that $S_\pi$ may be a local mode, not the true structure (p. 6).
- **Identifiability score** (eq. 20, p. 6):
  - The KL divergence from the prior to the posterior Bernoulli on $S_i$.
  - Zero when $s_i = s_{p_i}$, which means the data say nothing about that component.
  - The paper advises against setting $s_{p_i}=0.5$.
- **Inference**: NUTS in NumPyro, 1500 warm-up and 2000 kept samples per chain, on an M1 Pro laptop (p. 6).
- **Predictions** (p. 6):
  - $S_{\mathrm{full}}$ uses all posterior samples.
  - $S_\pi$ uses the selected structure, with excluded parameters fixed to −1.
  - $S_\pi$ (2nd) recalibrates the selected structure with $s_{p_i}=1$.
  - 95% band: $\pm 2\sqrt{\sigma^2_{\mathrm{pred}} + \sigma^2_{\mathrm{median}}}$.
- **Back to physical R and C** (§3.3, eq. 24, pp. 9-10): $\beta$, $C_j$ and $R_{j,k}$ are recovered from the dimensionless posteriors and the scale factors.
- **Metrics** (§3.1, eqs. 21-23, p. 6): RMSE of the predictive median, degree of sparsity (% of parameters removed), and KL between the $S_\pi$ (2nd) and $S_\pi$ posteriors (by KDE).

## Results

- **Synthetic 4R3C** (§3.2, Figs. 4-8, Tables 2-4, pp. 7-10):
  - Three states $T_1,T_2,T_4$, a boundary node $T_3$ and two sources.
  - Scenarios: observe $T_1$ only; $T_1,T_2$; all three.
  - Noise of 0.33% or 3.33% of $\bar T$. Train on the first 20%, test on the rest.
  - Four chains get stuck in different modes. Split-$\hat R$ is well above 1 and ESS stays small (p. 7).
  - So **all numbers come from chain 1 alone**: mode-conditional, not a full posterior (p. 7).
  - With all states observed, the true structure is in the top ten configurations (Fig. 5 p. 8).
  - $\gamma_j$ of observed states have $s_i \approx 1$ (Fig. 6).
  - $s_i$ of $\beta_{j,l}$ reads as the sensitivity $\partial T_j/\partial Q_l$. The dominant source is found correctly (p. 7).
  - Sparsity 21-57%. It falls as more states are observed (Table 2 p. 8).
  - Test RMSE below 0.5 °C, close to $S_{\mathrm{full}}$ (Table 3 p. 9).
  - Exception: scenario 1 at high noise has test RMSE 1.31 vs 0.41. That $S_\pi$ has near-zero posterior probability.
  - KL near zero at low noise, so recalibration isn't needed (Fig. 7).
  - $T_4$ acts as an isothermal latent node because $\gamma_4$ is switched off (Fig. 8 p. 10).
  - R and C (Table 4 p. 10): only $C_2$ and $R_{1,3}=\infty$ fall inside their 95% intervals. The rest have the right order of magnitude, with the truth near the interval edge.
- **Four offices, West Lafayette** (§3.4, Figs. 9-14, Table 5, pp. 10-13):
  - Zones $T_1$ to $T_4$, outdoor $T_7$, two shared hidden nodes $T_5,T_6$. Sources: solar and HVAC per zone. Offices unoccupied.
  - Hidden-node capacitances $\gamma_5,\gamma_6$ get $s_i = 0$, so those nodes are isothermal.
  - $\eta_{2,3}$ is not identifiable ($s_i = s_{p_i}$).
  - HVAC terms have $s_i = 1$. Solar is negligible.
  - The top configuration has probability ≈ 0.12. $S_\pi$ removes 36% of the parameters.
  - Test RMSE 0.82-1.04, the same as $S_{\mathrm{full}}$ (Table 5 p. 13).
  - **One day of training gives a 9-day forecast** with UQ (Fig. 14). About 2 h of compute.
- **Two homes, Indianapolis** (§3.5, Figs. 15-18, pp. 13-15):
  - Ecobee thermostats, heat pump plus auxiliary heater, from a cohort of 37 identical houses.
  - One indoor temperature, six hidden nodes, seven sources (solar is synthetic irradiance).
  - Units 1 and 2 discover different hidden-node structures from the same prior.
  - Heat pump, oven and dryer matter. Solar doesn't. The washer is weakly informed.
  - Sparsity 55% and 60%. Top configuration probability 0.08 and 0.05.
  - 75 h of training. Good for **36 h** ahead: RMSE 0.55 and 0.73 °C. After that the forecast drifts down, put down to a decaying hidden node and unmodelled disturbances.
  - About 6 h of compute per unit.

## Limitations

Stated by the authors (§3.6 pp. 15-16):
- The prior network is still chosen by hand. Trying several priors is manual.
- Strongly multimodal posterior. Results are conditional on one chain, and there is no averaging over modes.
- NUTS is slow: 2-6 h per case.
- i.i.d. Gaussian noise and no process noise. Both are a poor fit for buildings with correlated noise.
- The solver step must match the input sampling. The authors point to IFT as a way to avoid time discretisation.
- Hidden nodes help prediction but may have no physical meaning.
- R and C are strongly correlated and their posteriors are skewed.

Own notes:
- The fixed −1 for excluded parameters is arbitrary but harmless, since $S(-1)=0$.
- No comparison against BIC or separate-calibration baselines on the same data **[unverified]**.

## Connections

- Same lab, same aim (joint state and parameter estimation without time steps): [[IFT state and parameter estimation (Hao 2024)]], [[Neural information field filter (Hao 2025)]]. Both are refs. 71-72 and are named as future work.
- Sampler: [[NUTS]], [[Hamiltonian Monte Carlo]].
- Inclusion probability as a data-informativeness check: [[Identifiability]].
- Model-form uncertainty from switching terms off, against an embedded bias term: [[Model-form error detection]], [[Embedded model bias with noise (Andres Arcones 2025)]].
- Sparse structure discovery for ODEs, by regression instead of Bayes: [[SINDy]].
- Averaging over modes (not done here): [[Bayesian model averaging]].
- Habitat FDD that uses RC networks with Bayesian inference: [[Communication delays in habitats (Mirfarah 2026)]].
- Planned examples on similar data: [[RC thermal network (ecobee homes)]], [[RC thermal network (Twin Houses)]].
- Not in wiki:
  - spike-and-slab priors (the ReLU switch is a continuous cousin) **[unverified]**;
  - Hou et al. review of building-model calibration (ref. 58);
  - Liu, Lee, Bilionis, Karava et al. (office testbed, ref. 95);
  - Jaynes 1957 (ref. 85).

%% refs:start %%
**Cites in this wiki**: [[IFT state and parameter estimation (Hao 2024)]], [[Neural information field filter (Hao 2025)]]
**Software cited**: [[software#JAX|JAX]], [[software#NumPyro|NumPyro]]
%% refs:end %%

**Sources**: `papers/Bayesian/Manikkan, Karava, Bilionis - Entropy switch for Bayesian thermal network discovery.pdf`.
**Last updated**: 2026-12-01

---

## Related pages
- [[NUTS]]
- [[Identifiability]]
- [[Model-form error detection]]
- [[IFT state and parameter estimation (Hao 2024)]]
- [[Neural information field filter (Hao 2025)]]
- [[SINDy]]
- [[Bayesian model averaging]]
