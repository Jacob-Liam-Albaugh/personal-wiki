---
type: method
area: stochastic
areas: [stochastic, bayesian, me697]
wikis: [classes, ml, lab]
source-ref: "Not in the ME 697 book; background page for sinverse/fs (the book's filter is the particle filter)"
tags: [inverse-problems, bayesian, signals]
---

# Kalman filter

**Wiki note**: the ME 697 book never states the Kalman filter; its filtering chapter (`sinverse/fs`) uses the [[Particle filter]]. This page records the linear-Gaussian case as the exact reference that particle methods approximate. Equations below are the standard ones and are **[unverified]** against any source in the wiki.

> [!definition] Linear-Gaussian [[Stochastic state-space model]]

$$
x_t = F x_{t-1} + q_t,\qquad q_t\sim N(0,Q),
$$

$$
y_t = H x_t + r_t,\qquad r_t\sim N(0,R).
$$

The filtering law $p(x_t\mid y_{1:t})$ is Gaussian, $N(m_t,P_t)$, and is propagated in closed form.

> [!algorithm] Predict and update
> Predict:

$$
m^- = F m_{t-1},
\qquad
P^- = F P_{t-1}F^T + Q.
$$

> Update with gain $K$:

$$
K = P^- H^T\,(H P^- H^T + R)^{-1},
$$

$$
m_t = m^- + K\,(y_t - H m^-),
\qquad
P_t = (I-KH)\,P^-.
$$

## Where it appears

- [[EKF leak severity (Mirfarah 2025)]]: EKF on the augmented state (cabin pressure, leak area), EM and VB noise tuning, time-to-critical by Monte Carlo first passage.
- [[UKF identification of a nonlinear energy sink (Lund 2020)]]: joint unscented KF (UKF) over state and parameters of a Duffing-type energy sink; sigma points replace linearisation; 5000 prior trials show strong prior dependence.
- [[Sobol sensitivity for identification experiments (Lund 2019)]]: same UKF, with the variance ratio shown to mislead about identifiability.

## Relation to the book
- Exact for linear drift with additive Gaussian noise, such as an [[Ornstein-Uhlenbeck process]] observed with Gaussian noise.
- The stochastic Duffing oscillator of [[Particle filter]] has the cubic term $\beta x^3$, so the state law is non-Gaussian and the book uses a bootstrap [[Particle filter]]. The extended Kalman filter always approximates the posterior as Gaussian, so it does poorly when the true one is bimodal or heavily skewed ([[Particle filter tutorial (Arulampalam 2002)]] §IV-A, p. 177). On that paper's bimodal benchmark its RMSE is 23.19, against 5.54 for a 50-particle SIR filter (Table I).
- The Gaussian marginal likelihood from the filter's innovations makes [[Expectation-maximization]] and likelihood calibration exact in the linear case.
- Rao-Blackwellised particle filters run one Kalman filter per particle for the linear Gaussian part of a model ([[Particle filtering and smoothing tutorial (Doucet 2008)]] §4.6).
- The smoothing analogue is the Rauch-Tung-Striebel smoother **[unverified]**.

**Examples**: [[Forced damped oscillator (Kalman)]] · [[Object tracking point mass]] (see [[Examples catalogue]])
## Relation to the Wiener filter (Enßlin)
The Wiener filter is the Gaussian posterior mean for a linear measurement; the Markov property of ch. 10 (the present isolates the future from the past) is what lets a time-sequential filter such as the Kalman filter reproduce it recursively (source: Ensslin - Information Theory & Information Field Theory.pdf, §5.1, p. 81 and §10.1.1, p. 115; PDF pages). The book does not derive the Kalman filter in these chapters. See [[Wiener filter]].

**Covered in**: ASML book sinverse/fs (ME 697 6.2); Enßlin IT & IFT chs. 5, 10.1 (pp. 79-82, 115)
**Sources**: none in `text_books/Machine Learning & Statistics/advanced-scientific-machine-learning/book/`; context from `sinverse/fs/intro.md`, `text_books/Machine Learning & Statistics/Ensslin - Information Theory & Information Field Theory.pdf`.
**Further reading**: Särkkä 2013 ch. 4 (KF), ch. 5 (EKF, UKF), ch. 6 (Gaussian filters), ch. 8 (RTS smoother), `text_books/Machine Learning & Statistics/Sarkka - Bayseian Filtering and Smoothing.pdf`; Murphy PML2 ch. 8, `text_books/Machine Learning & Statistics/Murphy - Probabilistic Machine Learning Advanced Topics.pdf`; ME 539 book ch. 20, `text_books/Machine Learning & Statistics/intro-to-scientific-machine-learning/intro-to-scientific-machine-learning.pdf`.
**Last updated**: 2026-12-21

---

## Related pages
- [[Particle filter]] · [[Stochastic state-space model]] · [[Ornstein-Uhlenbeck process]] · [[Gaussian process]]
- [[IFT state and parameter estimation (Hao 2024)]]
- [[Wiener filter]] · [[Wiener process]]
- [[Particle filter tutorial (Dhayalkar 2025)]] · [[Particle filter tutorial (Arulampalam 2002)]] · [[Particle filtering and smoothing tutorial (Doucet 2008)]]
