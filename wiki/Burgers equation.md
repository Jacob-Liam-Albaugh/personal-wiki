---
type: concept
area: operators
areas: [operators, physics-informed]
wikis: [ml]
source-ref: "Li et al. 2021, eq. 6, p. 6"
tags: [pde, operators]
---

# Burgers' equation (benchmark)

**Summary**: 1-D viscous Burgers, the simplest nonlinear advection-diffusion PDE. In operator learning the benchmark map is $u_0\mapsto u(\cdot,1)$.

**Examples**: [[Burgers 1D operator benchmark]] (see [[Examples catalogue]])
**Sources**: `papers/Operators/Li, Kovachki, Stuart, Anandkumar - FNO - Fourier Neural Operators.pdf`, `papers/Operators/Li, Kovachki, Stuart, Anandkumar - Neural Operators.pdf`.
**Last updated**: 2026-11-06

---

> [!definition] Benchmark setup (Li et al. 2021, eq. 6, p. 6)
> $$\partial_tu+\partial_x(u^2/2)=\nu\,\partial_{xx}u,\quad x\in(0,1),\ t\in(0,1]$$
> Periodic boundary, $\nu=0.1$.
> $$u_0\sim\mathcal N\big(0,625(-\Delta+25I)^{-2}\big)$$
> The data come from a solve on an 8192-point grid. Kovachki et al. use the domain $(0,2\pi)$.

## Results (relative $L^2$, $s=256$ to $8192$)
| Model | Error | Source |
|---|---|---|
| [[FNO]] | 0.0139-0.0160 | Li et al. 2021, Table 3, p. 15 |
| low-rank NO | 0.0189-0.0221 | same |
| PCANN ([[PCA-Net]]) | 0.0383-0.0398 | same |
| FNO, JMLR retune | 0.0018-0.0020 | Kovachki et al. 2022 |
| [[DeepONet]] | 0.0569-0.0857 | Kovachki et al. 2022 |

The FNO error is flat in $s$, which is evidence of [[Discretization invariance]].

## Where it appears
- [[FNO (Li 2021)]], [[Neural operator (Kovachki 2022)]].
- Benchmark in [[PINNs (Raissi 2019)]] and the worked example in Box 3 of [[Physics-informed ML review (Karniadakis 2021)]].
- [[FunDiff (Wang 2026)]]: generative reconstruction with a PDE-residual loss, ν = 0.001 (Fig. 4 p. 9).

## Related pages
- [[Darcy flow]] · [[Navier-Stokes equations]] · [[Operator learning]]
