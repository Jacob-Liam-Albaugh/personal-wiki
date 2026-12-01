---
type: paper
area: physics-informed
areas: [physics-informed, pde, operators]
wikis: [ml]
source-ref: "Georgiou, Shukla, Fokas, Karniadakis 2026, arXiv:2611.33549v2, eqs. 1-101, Prop. 2.2, 3.2, 4.1, Thms 4.3-4.4, Tables 1-5"
tags: [physics-informed, operators, pde]
authors: ["[[Kyriakos C. Georgiou]]", "[[Khemraj Shukla]]", "[[Athanassios S. Fokas]]", "[[George Em Karniadakis]]"]
year: 2026
venue: "arXiv:2611.33549v2 [math.NA] (2026)"
file: "[[papers/Physics Informed Architectures/Georgiou et al - FokasNets.pdf]]"
---

# FokasNets (Georgiou 2026)

**Summary**: PINNs and physics-informed operators with mixed boundary conditions. On the Neumann part of the boundary the value trace is unknown, so it cannot be built into a hard-constraint lift.

FokasNets compute that missing trace from the **Global Relation** (GR) of the Fokas method: an integral identity, from Green's second identity with harmonic (or exponential) test functions, that links all boundary traces to the source.

At every loss evaluation:
1. a finite GR is solved for the unknown trace coefficients z, given the known data and the current network;
2. a lift then matches every value trace exactly;
3. the loss keeps only the PDE and Neumann residuals.

The unknown trace is computed, not trained. Gradients go through the solve by the implicit function theorem.

Two versions: **Fokas-PINN** (single problem) and **FONet** (DeepONet-based operator). Errors fall by 1-5 orders of magnitude against PINN and lifted-PINN baselines, and most for operators.

**Authors**: Kyriakos C. Georgiou, Khemraj Shukla, Athanassios S. Fokas, George Em Karniadakis (Brown Applied Math; Cambridge DAMTP; Academy of Athens) · **Year**: 2026 (v2, 28 Nov 2026) · **File**: [[papers/Physics Informed Architectures/Georgiou et al - FokasNets.pdf]]

Printed pages match PDF pages (58 pp.: main text pp. 1-38, appendices A-E after). No code link found in the PDF.

---

## Problem

- Soft boundary penalties in PINN and PINO losses leave large errors on the boundary and in the interior (§1 pp. 1-3).
- Hard constraints (lift + distance function, TFC) mostly handle Dirichlet data only. With mixed data the value trace on Γ_N is unknown.
- The classical Fokas method has a closed GR only for linear or integrable PDEs. For a general nonlinear PDE the source moment depends on the interior u, so the GR can't be solved once in advance (pp. 2-3).

## Method

- **Problems** (§2 pp. 4-6):
  - Semilinear elliptic, eq. 1 p. 4:

```
−Δu + R(u; λ) = F  in Ω
u = g_D      on Γ_D
∂_n u = w_N  on Γ_N
```

  - Evolution, eq. 4: ∂_t u + L_x u + N[u; λ] = F.
  - Trace collection γu (eq. 3); prescribed vs unknown traces (Remark 2.1).
  - Baseline losses: PINN eq. 8 p. 5; PINO/DeepONet eq. 10 p. 6.
- **Global Relation** (Prop. 2.2, eqs. 14-15, pp. 6-7). For harmonic test φ:

```
∫_∂Ω (φ ∂_n u − u ∂_n φ) ds
  = ∫_Ω φ q dx
q = F − R(u)
```

  - Evolution adds initial and terminal moments. Tests are e^{−ikx−ω(k)t} or harmonic polynomials.
  - Eq. 16 (Remark 2.3): split into unknown traces, prescribed traces and the source.
- **Lift and gate** (Def. 1 p. 8, eq. 19):

```
u_θ = L(ζ; d) + β v_θ
```

  - L matches the value traces: harmonic extension, Coons transfinite or Hermite interpolation. β vanishes on the boundary.
- **Completion** (Defs. 2-4, eqs. 20-27, pp. 9-10):
  - The unknown traces are computed from the GR, not learned.
  - Fokas-PINN eq. 25; FONet eq. 27.
- **Finite GR** (§3.2 pp. 10-12):
  - Trace bases, eq. 29. Linear system B z + B′ z′ + m = f (eq. 37).
  - An annihilator T removes z′ (eq. 38). Reduced system (eq. 40):

```
K z + M(z; θ, d) = b
```

  - M is the nonlinear source moment, which depends on the network.
  - Remark 3.1: a 1D worked example.
- **Completion rules** (eq. 42 p. 13):
  - (R) square system;
  - (LS) Gauss-Newton least squares;
  - (P) a fixed compression Π.
- **Gradient through the solve** (Prop. 3.2 p. 14, eqs. 47-49):
  - implicit-function-theorem sensitivity of z*, with one adjoint solve per evaluation;
  - stop-gradient Newton output (eq. 50):

```
z_out = z̄ − J̄_C⁻¹ C
```

  - Algorithm 1 p. 15; architecture Fig. 1 p. 13.
- **Theory** (§4 pp. 16-20):
  - Prop. 4.1: the completion is stable, ‖z* − z†‖ ≤ C_S χ (δ + C_M e) (eq. 57), with an error bound (eq. 58). Assumes strong monotonicity (Brouwer) or a contraction (Banach).
  - Lemma 4.2: gated approximation (eq. 62).
  - Thm 4.3: universal approximation for the Fokas-PINN (eq. 64).
  - Thm 4.4: universal approximation for the FONet, under an encoder condition (eqs. 66-67).
  - Cor. 4.5: PDE residual convergence in C² or C^{1,r} (eqs. 69-70).
- **Constructions** (§5; App. B-C):
  - Elliptic: nodal lift (eq. 71); reduced system K z + Q q = b (eq. 74); loss eq. 78 has only PDE and Neumann terms.
  - Evolution, space-time GR: eqs. 80-87, with (P), Π = K⋆⁺ and a Newton step (eq. 89).
  - Evolution, time stepping: backward-Euler stages, each an elliptic GR (eq. 90).
  - KdV uses a Hermite lift (App. C.2.2).
  - Domains: disk (B.1), square (B.2), parallelogram (B.3), 3D ball (B.4).
- **Training** (App. A):
  - Adam (lr 10⁻³), then SSBroyden with a strong-Wolfe line search, in double precision;
  - checkpoint chosen by validation loss;
  - DeepONet branch input: PCA of the datum, at most 16 components per block.

## Results

All tables report medians over 5 seeds (§6.1 p. 28).

- **Baselines** (§6.1 p. 27): standard PINN, and a lifted PINN that trains z jointly with θ. For operators: PI-DeepONet and lifted PI-DeepONet (eqs. 93-95).
- **Boundary setups** (eq. 96): M_D (Dirichlet on the upper half of the disk), M_□, N_D (pure Neumann), A_α (Dirichlet arc of angle α), M_KdV.
- **Elliptic** (Table 1 p. 29; Fig. 2 p. 30):
  - The Fokas-PINN is best in all six 2D problems, by up to 2-5 orders of magnitude.
  - Poisson on the disk with u_osc: the PINN fails (E_test 0.96). The Fokas-PINN reaches 3.0e-11, with completed-trace error 5.1e-15.
  - Literature benchmarks: nonlinear Poisson, Liouville.
  - 3D ball: E_test 3.7× and 2.2× lower than the lifted PINN; completed trace 240× and 4× lower (Neumann and mixed).
- **Shrinking the Dirichlet arc** (Table 2 p. 29): as α → 0 the Fokas-PINN keeps E_test ≈ 2e-10, about 10× better than both baselines.
- **Evolution** (Table 3 p. 31; Fig. 4):
  - Time stepping: total error 1-2 orders of magnitude lower. Forced KdV reaches 3.3e-12.
  - Space-time GR: smaller gains. Ties the lifted PINN on the heat equation on the disk.
- **Operators** (Table 4 p. 32; Fig. 5):
  - The FONet is best in every case: E_test 10-40× lower on manufactured families, 3-17× on benchmarks, 9× space-time.
  - Pure-Neumann cubic N_D: 2.7e-6 against 2.6e-2 for the lifted PI-DeepONet. The paper puts this down to the ill-conditioning of pure-Neumann problems for residual methods.
- **Cost** (§6.5 p. 31; Figs. 6-7; Tables 8-9):
  - Single problems: one evaluation costs 1.3-2.0× the lifted PINN's (4.3-5.3× for the 3D ball). Better final accuracy, but generally no faster to a target.
  - Operators: 0.7-0.9× the cost when the completion is linear, 1.3-1.7× nonlinear, 2.8× for N_D. Reaches the target 1.7-3.3× sooner (54× for N_D).
- **Gauss-Newton with the implicit Jacobian** (§6.6, eqs. 99-101; Table 5 p. 38; Fig. 8):
  - J = ∂_θ r + ∂_z r D_θ z*. The completion term has rank ≤ m (the trace size), so its cost scales with m, not with collocation points or parameters.
  - From random init: 2.5e-10 in 44 s on CPU, a level the first-order runs reach in 240 s on GPU.
  - With a random-feature (ELM-style) start and 296 hidden units: 3.2e-11 before training, 7.4e-12 after 19 s.
  - The PINN needs 600 hidden units (twice the parameters) to match. The paper credits the speed-up to the start, not the completion.
  - One seed per case.

## Limitations

- Each loss evaluation solves a (non)linear GR system. For single problems this costs more and doesn't reach a target faster (§6.5).
- The constructions assume simple geometries: disk, square, parallelogram, ball. General geometries are future work (§7 p. 37).
- Harmonic or exponential tests need the principal part to be Laplacian-like or constant-coefficient. Variable-coefficient operators are not covered **[unverified]**.
- Prop. 4.1 needs monotonicity or a contraction of the reduced map. This is not checked for the KdV or Liouville runs **[unverified]**.
- Errors are near 1e-8-1e-12 for all methods on the manufactured problems, so many gaps are between already-small numbers.
- The Gauss-Newton study uses one problem and one seed.

## Connections

- Builds on [[PINN]] and [[PINNs (Raissi 2019)]]: same residual loss, with the boundary terms replaced by lift plus completion.
- Operator version over [[DeepONet]] and [[DeepONet (Lu 2021)]]; compare [[Neural operator]] and [[Parametric PINN]].
- Soft-penalty failure modes: [[When and why PINNs fail (Wang 2022)]], [[Expert's guide to PINNs (Wang 2023)]].
- Overview: [[Physics-informed ML review (Karniadakis 2021)]].
- Not in wiki:
  - Fokas 1997 (unified transform) and Fokas & Spence (refs. 32-36);
  - Mortari, Leake (TFC, refs. 20-23);
  - Sukumar & Srivastava (distance-function hard BCs, ref. 24);
  - Wang, Wang & Perdikaris 2021 (PI-DeepONet, ref. 11);
  - Urbán, Stefanou & Pons 2025 (SSBroyden for PINNs, ref. 78);
  - Huang 2006 (extreme learning machines, ref. 82).

%% refs:start %%
**Cites in this wiki**: [[Cardiac activation PINN (Sahli Costabal 2020)]], [[Cardiovascular flow PINNs (Kissas 2020)]], [[DeepONet (Lu 2021)]], [[FNO (Li 2021)]], [[Hidden fluid mechanics (Raissi 2020)]], [[Neural ODEs (Chen 2018)]], [[PINNs (Raissi 2019)]], [[Physics-informed ML review (Karniadakis 2021)]]
%% refs:end %%

**Sources**: `papers/Physics Informed Architectures/Georgiou et al - FokasNets.pdf`.
**Last updated**: 2026-12-01

---

## Related pages
- [[PINN]]
- [[DeepONet]]
- [[Neural operator]]
- [[PINNs (Raissi 2019)]]
- [[DeepONet (Lu 2021)]]
- [[Physics-informed ML review (Karniadakis 2021)]]
