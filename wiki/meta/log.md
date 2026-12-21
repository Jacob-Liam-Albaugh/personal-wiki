# Log

## 2026-11-06 — setup and first ingest
- Adapted the course-vault CLAUDE.md to the whole Papers library. The topic folders are left as they are and act as the raw layer; there is no `raw/` folder. Added area slugs and paper and lecture templates.
- Set up `wiki/`, `wiki/meta/` and `notes/`, and a local git repo that tracks only the wiki, the notes and CLAUDE.md.
- Built [[sources]] from a scan of 243 files: 13 ingested, 187 queued, 35 reference, 8 Finder aliases. Two scanned PDFs have no text layer: the BJS Linear Optimization book and MIT ch. 1-5.
- Ingested 10 papers:
  - the Poly DSL paper;
  - the two reading-group papers;
  - the two lab IFT papers;
  - Wang 2026;
  - Welling-Teh SGLD;
  - three Ruqi Zhang SG-MCMC papers.
- Wrote 48 pages in total, papers plus concept pages.
- Duplicates found:
  - SGLD exists in both Bayesian/ and IFT/.
  - The PIFT arXiv preprint is in Bayesian/.
  - The DeepONet arXiv preprint is in Operators/.
- Open flags, marked **[unverified]** on the pages:
  - the SGLD noise convention in Alberts & Bilionis eq. 22;
  - the exponents of the Cyclical SG-MCMC Thm 2;
  - one term in the Low-precision SGLD Thm 3;
  - noise values in the PIFT examples.
- Plan: [notes/001](../../notes/001-library-wiki-setup-and-ingest-plan.md).

## 2026-11-06 — Bayesian batch
- Ingested 9 papers from Bayesian/:
  - lab VI: [[Variational inverse problems (Tsilifis 2014)]], [[Amortized VI for inverse problems (Karumuri 2024)]];
  - [[Amortized VI when and why (Margossian 2024)]];
  - Kingma: [[VAE paper (Kingma 2014)]], [[Variational dropout (Kingma 2015)]], [[Intro to VAEs (Kingma 2019)]];
  - [[SDE-BNN (Xu 2022)]], [[Priors in Bayesian deep learning (Fortuin 2022)]], [[Bayesian DenseED surrogate (Zhu 2018)]].
- Wrote 13 concept pages: [[Variational inference]], [[ELBO]], [[KL divergence]], [[Reparameterization trick]], [[Amortized VI]], [[Normalizing flows]], [[Bayesian inverse problems]], [[VAE]], [[Local reparameterization trick]], [[Variational dropout]], [[Bayesian neural networks]], [[SVGD]], [[Gaussian process]]. The wiki now has 70 pages; [[sources]] shows 22 ingested and 178 queued.
- Incomplete PDFs:
  - Intro to VAEs has only ch. 1 and the appendix.
  - Variational Dropout has no appendices.
- Correction: the BJS and MIT ch. 1-5 books do have a text layer (748/764 and 587/605 pages). The first scan sampled only the cover. That old OCR garbles the math, so equations should be read from page images. A fresh PdfCraft OCR would not fix this, because its engine reads Latin text only.
- Open flags:
  - The Zhu & Zabaras equations were garbled in extraction. The SVGD form is standard and marked **[unverified]**.
  - The Fortuin NTK recursion is marked **[unverified]**.
  - Tsilifis Alg. 1 prints $w_i=1/N$ where $1/L$ is meant.

## 2026-11-06 — Operators and generative batch
- Ingested 4 papers from Operators/: [[Neural operator (Kovachki 2022)]], [[FNO (Li 2021)]], [[LNO (Cao 2023)]], [[Operator learning review (Kovachki 2024)]].
- Ingested 2 generative papers: [[Score SDE (Song 2021)]] (papers/Stochastic Methods/; the Generative ML/ entry is an alias) and [[Group equivariant GANs (Dey 2021)]] (papers/Symmetries/).
- New concept pages:
  - operators: [[Neural operator]], [[Kernel integral operator]], [[FNO]], [[LNO]], [[Laplace transform]], [[Discretization invariance]], [[Encoder-decoder operators]], [[PCA-Net]], [[Random features model]], [[Curse of parametric complexity]];
  - benchmarks: [[Darcy flow]], [[Burgers equation]], [[Navier-Stokes equations]];
  - generative: [[Score matching]], [[Fokker-Planck equation]], [[GAN]], [[Equivariance]].
- Rewrote [[Diffusion models]] as a hub. Small sub-topics are sections on hub pages, not separate pages (e.g. graph and low-rank NO on [[Neural operator]], VE/VP SDEs on [[Diffusion models]]).
- Updated [[Operator learning]], [[DeepONet]], [[Universal approximation for operators]], [[Flow matching]], [[Diffusion posterior sampling]], [[Langevin dynamics]], [[Normalizing flows]], [[Karhunen-Loève expansion]], [[Gaussian process]].
- Checked against page images: Score-SDE Table 1; LNO eq. 3 really omits the factor $s$ (noted on [[Laplace transform]]).
- Open flags:
  - LNO Fig. 3 values were read by eye (±0.02, **[unverified]**). By those readings the GRU beats LNO in 3 cases.
  - LNO's "exponential convergence" claim is never analysed in the paper.
  - Review eq. 5.12 exponent (p. 27) is unverified.
  - Review Thm 4.1 prints the composition in the wrong order.
  - Burgers FNO error is about 8× lower in the JMLR paper than in ICLR (0.0018 vs 0.0139-0.0160); the text does not say why.
  - Kovachki JMLR table page cites are approximate.

## 2026-11-06 — Diffusion batch, renames, topic tags
- Ingested 5 papers from Diffusion/: [[DDPM (Ho 2020)]], [[DDIM (Song 2021)]], [[Classifier-free guidance (Ho 2022)]], [[CLIP (Radford 2021)]] (main text and supplement), and [[Step-by-step diffusion (Nakkiran 2025)]]. The Diffusion/ copies of Song 2021 and Wang 2026 are duplicates.
- New concept pages: [[DDPM]], [[DDIM]], [[Noise prediction]], [[Noise schedule]], [[Classifier guidance]], [[Classifier-free guidance]], [[Contrastive learning]], [[Zero-shot transfer]].
- Updated:
  - [[Diffusion models]]: discrete-time links, a Guidance section, DDIM Prop. 1;
  - [[Flow matching]]: linear flows, DDIM as a flow;
  - [[Score matching]]: a Tweedie's formula section;
  - [[ELBO]]: the diffusion bound.
- Renamed all pages to short readable titles, rewrote every link, and added topic tags. Graph view colours nodes by tag, and meta/ is excluded from it.
- Open flag: the DDIM γ-independence claim depends on there being no parameter sharing across $t$ (p. 4).

## [2026-11-06] tags | topic tags only
- Removed the `paper`, `lab`, `reading-group` and `meta` tags. Tags are now topics only; stubs use `status: lead` frontmatter.
- Checked links across the rename: all 734 earlier page-to-page links survive, and there are 868 now. Restored graph.json, which Obsidian had overwritten (tag nodes on, colour groups gone).

## [2026-11-06] ingest | ME 697 book part 1 (ml-software)
- Sources: `text_books/Machine Learning & Statistics/advanced-scientific-machine-learning/book/ml-software/` (functional_programming, types_and_models, differentiation, optimization).
- Lecture pages: [[JIT compilation]], [[Pytree]], [[Automatic differentiation]], [[Gradient descent]].
- Concept pages: [[JIT compilation]], [[vmap]], [[JAX random keys]], [[Pytree]], [[Automatic differentiation]], [[Gradient descent]], [[Momentum]], [[SGD]], [[Adam]], [[Newton's method]], [[Weight initialization]].
- New topic tags: `optimization`, `software` (CLAUDE.md, graph colours).
- Flags on the source: the jvp signature (returns a pair), where ε sits in Adam, and the book's "He" bound, which is LeCun-uniform.

## [2026-11-06] ingest | everything else, authors, references
- Ingested the rest of the library:
  - Papers from Bayesian/, papers/Physics Informed Architectures/, papers/Stochastic Methods/, papers/ML/, papers/Guassian Processes/, papers/Symmetries/, papers/LLMs/, papers/Math/, papers/Transforms/.
  - ME 697 book parts 2-6 (31 lecture pages in all).
  - Course notes: ECE 438 (50 pages), ECE 311 (41), ECE 270 (20).
  - Books by chapter: *Poly* ch1-9, *Seven Sketches* ch1-7, Bertsimas-Tsitsiklis ch1-12, Bazaraa-Jarvis-Sherali ch1-12.
- The wiki now has 121 paper pages, 142 lecture pages, and 240 concept, method, definition and theorem pages. [[sources]] lists 208 ingested, 35 reference, 8 alias and 0 queued.
- `text_books/` reference items are not ingested.
- Authors: `tools/authors.py` builds `authors/` (205 author pages) from each page's **Authors** line and links them from `authors:` frontmatter. In graph view, hide them with `-path:authors`.
- References: `tools/refs.py --n 2` writes **Cites / Cited by in this wiki** blocks (128 links) and [[wanted-papers]], which lists 176 outside works cited by 2 or more sources. Rerun both tools after every ingest.
- Open flags:
  - [unverified] items in the BT/BJS chapters. Printed page = pdf page − 16.
  - Polynomial Functors ch9: `Mod` and the general form of Yoneda.
  - IFT.1-3 and 5.3 are stubs.
  - Slide errors are noted on the topic pages (Image compression, Fourier transform, DFT, FFT, Z-transform).

## [2026-11-06] restructure | Course notes folded into topic pages
- All 142 lecture pages (ME 697 31, ECE 438 50, ECE 311 41, ECE 270 20) were merged into topic pages and removed. Links were rewritten to the topic that now holds the content.
- New topic pages: [[Digital image]], [[Image interpolation]], [[Image transforms]]. Topic pages carry a plain-text **Covered in** line naming the class material.
- ME 697 homework sits on the topic it exercises as `[!example]` callouts, citing the ASML book section.
- Course logistics (exam dates, quizzes, rooms, grading) dropped. [[index]] sections are named by topic, not course.


## [2026-11-06] reorg | Sources split into papers/, courses/, text_books/
- Root folder renamed `Papers` → `personal-wiki`. Topic folders moved under `papers/`; ECE 270/311/438 and ME 697 (with the `advanced-scientific-machine-learning` repo) under `courses/`; `_text books` → `text_books/`, joined by Linear Optimization, the three Spivak books and Basu.
- Every source path in pages, [[sources]] and tools rewritten; all `file:` paths resolve.
- The `advanced-scientific-machine-learning` repo moved from `courses/ME 697/` to `text_books/`.

## [2026-11-06] restructure | Textbook chapter pages folded into topic pages
- Removed all 43 per-chapter book pages (Bertsimas-Tsitsiklis ch1-12, Bazaraa-Jarvis-Sherali ch1-12, Basu ch2-4, Polynomial Functors ch1-9, Seven Sketches ch1-7). Their content now lives on topic pages, each with a `**Covered in**` line naming the book and chapter.
- Where two books cover a topic (simplex method, LP duality, polyhedra, network flows), they are merged on one page.
- New topic pages: LP modelling, Simplex initialization and anticycling, Revised simplex method, LP sensitivity analysis, Complexity of linear programming, LP in practice, Affine scaling method, Path-following interior point methods, Network simplex method, Transportation problem, Assignment problem, Maximum flow problem, Shortest path problem, Out-of-kilter algorithm, Multicommodity flow, Column generation, Benders decomposition, Branch and bound, Lagrangian relaxation, Lagrangian duality, Subgradient method, Cutting-plane methods, Vertical and cartesian lens, Retrofunctor, Cofree comonoid on a polynomial, Topos, Signal flow graph, Hypergraph category.
- Links to chapter pages were retargeted to the topic page holding that chapter's main content. [[sources]] and [[index]] were regenerated, and CLAUDE.md now says books fold into topics like course notes.

## [2026-11-07] ingest | Twelve inbox papers on network theory, CNNs and physics-informed learning
- Sorted by `make sort` into papers/ (four refiled by hand: Hornik, NTK → ML; GAN → Generative ML; Matthews → Guassian Processes). Batch ingest, no discussion step.
- Papers: [[Universal approximation (Hornik 1989)]], [[NTK (Jacot 2018)]], [[Wide networks as GPs (Matthews 2018)]], [[AlexNet (Krizhevsky 2012)]], [[U-Net paper (Ronneberger 2015)]], [[GAN paper (Goodfellow 2014)]], [[SINDy (Brunton 2016)]], [[Eureqa (Schmidt 2009)]], [[Deep Koopman (Lusch 2018)]], [[Hidden fluid mechanics (Raissi 2020)]], [[Cardiovascular flow PINNs (Kissas 2020)]], [[Cardiac activation PINN (Sahli Costabal 2020)]].
- New pages: [[Universal approximation theorem]], [[Neural network Gaussian process]], [[Convolutional neural network]], [[U-Net]], [[ReLU]], [[Koopman operator]], [[Eikonal equation]], [[Randomized prior functions]], [[Windkessel model]].
- Updated: Neural tangent kernel, Gaussian process, Bayesian neural networks, Spectral bias, Weight initialization, Universal approximation for operators, GAN, Dropout, Convolution, Group equivariant CNN, ResNet, VAE, KL divergence, SINDy, Symbolic regression, Dynamic mode decomposition, LASSO, PINN, Non-dimensionalization, Active learning, Latin hypercube sampling, Navier-Stokes equations, and 14 paper pages that cite the new ones.
- All 12 left [[wanted-papers]]; it now lists 183 (new entries cited by the new pages, e.g. LeCun 1998, Lee 2018 NNGP, ImageNet 2009).
- Gaps: NTK PDF lacks its appendix; SINDy PDF has no SI; Matthews appendices skimmed; Kissas Windkessel table numbers lost in extraction. Koopman eq. 4 and AlexNet LRN/momentum checked against page images.
- `inbox/20.3.pdf` left in the inbox: a 2019 copy of the TTUR paper (Heusel et al. 2017) published under another author's name, not the original.
- `tools/inbox.py`: dehyphenates references, rejects junk/PII metadata titles, prefers the longer author list, substring surname match for OCR text, ignores PSL Reading Group for topic votes. CLAUDE.md ingest step 8 now checks that ingested papers leave the wanted list.

## [2026-11-07] tooling | Software citations split from wanted papers
- `tools/refs.py` recognises 36 packages (JAX, TensorFlow, PyTorch, NumPy, Matplotlib, scikit-learn, DeepXDE, ...) from a curated `SOFTWARE` pattern list.
- Each paper's refs block gains a **Software cited** line linking into [[software]], which lists every package with the pages that cite it and one reference with a link.
- Software no longer reaches [[wanted-papers]]; with the threshold at 4 it lists 2 papers (Krizhevsky 2009 tiny images, Heusel 2017 TTUR).

## [2026-11-07] ingest | PISD (Gallon 2026)
- Paper: [[PISD (Gallon 2026)]] (ICML 2026): diffusion on data-scaled spectral coefficients with PDE and observation guidance applied through frequency-aware Adam.
- New page: [[Spectral diffusion]] (scaled encoding, Lemma 3.2 with proof).
- Updated: Diffusion models, Diffusion posterior sampling, Adam, PINN, Navier-Stokes equations, Poisson and Laplace equations, Fourier transform, FNO, Generative priors for turbulence (Wang 2026).
- Discussion step skipped at the user's request ("continue").

## [2026-11-07] ingest | Alberts MAP uniqueness (2025) and dissertation (2024)
- Papers: [[MAP uniqueness in IFT (Alberts 2025)]] (arXiv 2401.14224v3): weakly well-posed IFT inverse problems, gradient/Hessian of the parameter posterior as field expectations, unique MAP for potentials linear in the parameters, Poisson model-trust example. [[IFT for engineering inverse problems (Alberts 2024)]] (Purdue PhD dissertation): chapter map onto existing IFT pages plus the PINN/B-PINN correspondence.
- New pages: [[Generalized random fields]], [[Operator calculus for free theory]], [[Model-form error detection]].
- Updated: Information field theory, Physics-informed prior, PIFT (Alberts 2023), Nested SGLD, PINN, Identifiability, Bayesian inverse problems, IFT thermal conductivity (Alberts 2026).
- Batch of two: discussion step skipped.

## [2026-11-07] ingest | Diesel PM as OU process (Bolt 2026)
- Paper: [[Diesel PM as OU process (Bolt 2026)]] (arXiv 2603.12356v1): OU SDE with engine-signal-driven mean and softplus volatility, MLE on the exact Gaussian transition, PIT/KS calibration on six Cummins cycles; 35 parameters beat GP, NN, LSTM, NARX and boosting baselines.
- Updated: Ornstein-Uhlenbeck process, Stochastic differential equation, Fokker-Planck equation, Euler-Maruyama method, Gaussian process.
- No new concept pages; PIT/KS calibration kept on the paper page.

## [2026-11-11] ingest | Inflationary flows (de Albuquerque 2024) and Flow matching tutorial (Chen 2024)
- Paper: [[Inflationary flows (de Albuquerque 2024)]] (NeurIPS 2024): a diffusion pfODE with full-covariance Gaussian noise $C(t)$ and rescaling $A(t)$ (eq. 6) as an invertible data-to-latent map. Noise proportional to each principal direction's variance (eq. 9) preserves the participation ratio; unequal rates (eq. 10) compress. CIFAR-10/AFHQv2 FID 12-28 down to one kept dimension; HMC in the latent space works but costs about 40 minutes per sample. Equivalent to full-covariance Gaussian-path flow matching (App. A.5). The 7-slide deck is recorded as a companion of the same page.
- Slides: [[Flow matching tutorial (Chen 2024)]] (NeurIPS 2024 tutorial, 175 slides): conditional path/velocity, marginalization trick, CFM loss with Bregman divergences, affine and Gaussian paths, guidance, couplings, equivariant and Riemannian FM, shortcut models and bespoke solvers, training-free inverse problems and D-Flow, reward fine-tuning, Generator Matching and discrete FM.
- New page: [[Participation ratio]].
- Updated: Flow matching, Diffusion models, Normalizing flows, Diffusion posterior sampling, Classifier-free guidance, Equivariance, Hamiltonian Monte Carlo, Principal component analysis, Fokker-Planck equation.
- Wiki note recorded on the paper page: eq. 9 is isotropic noise on PCA-whitened data; the paper itself never says "whiten".
- Gaps: both sources read from extracted text (no page rendering available), so figures and image-set equations were not seen. Inflationary Flows references, hyperparameter tables (pp. 26-29) and checklist (pp. 39-45) not read. Works cited on the slides were not read. The tutorial's written companion ("Flow Matching Guide and Code", Lipman et al. 2024) is not in the folder.
- Batch ingest from another session: discussion step skipped. PDFs copied from Downloads into `papers/Diffusion/`.

## [2026-11-15] ingest | Hao & Bilionis IFT for dynamical systems (4 sources)
- Papers: [[IFT state and parameter estimation (Hao 2024)]] (JCP 2024): PIFT for ODE initial-value problems with nested stochastic VI; B-PINN = IFT without $Z_\beta$; matches NUTS and SMC² on Lotka–Volterra, learned $\beta$ detects model-form error. [[Neural information field filter (Hao 2025)]] (MSSP 2025): kernel-relaxed prior for neural paths, NSVI and RMSprop-preconditioned nested SGLD, up to 16k unknowns. [[Path-space PIFT estimation (Hao 2025)]] (IMAC chapter): SGLD vs SVI on Duffing. [[IFT for UQ of differential equations (Hao 2024)]] (Purdue dissertation): adds noisy-input IFT with a thermal RC twin, 1D BVPs and an analytic GP prior.
- PDFs renamed from Downloads into `papers/IFT/`.
- Updated: Physics-informed prior, Nested SGLD, Model-form error detection, Information field theory, PIFT (Alberts 2023), Duffing oscillator, Kalman filter, Particle filter, Stochastic state-space model, Variational inference, PINN, Euler-Maruyama method, NUTS, Fourier features, Spectral bias, SGLD, Identifiability, Gaussian process.
- No new concept pages (no pages for Bouc–Wen, SMC², Lotka–Volterra, pSGLD).
- Gaps: dissertation read via a subagent summary from extracted text; the chapter-to-paper mapping is inferred. Figures not seen.

## [2026-11-17] ingest | NCSNv2 (Song 2020)
- Paper: [[NCSNv2 (Song 2020)]] (NeurIPS 2020): five rules for score networks: $\sigma_1$ near the max pairwise data distance (Prop. 1), geometric scales with 3-sigma shell overlap (Prop. 2), $s_\theta(x)/\sigma$ conditioning, $T$ and $\epsilon$ from a closed-form variance ratio (Prop. 3), weight EMA 0.999. CIFAR-10 FID 10.87 with the denoising step; samples up to 256 px.
- PDF renamed from Downloads into `papers/Diffusion/`. The second Downloads file (`2011.13456v2.pdf`) is byte-identical to the Score SDE PDF already filed, so it was skipped.
- Updated: Score matching, Langevin dynamics, Diffusion models, Score SDE (Song 2021), DDPM (Ho 2020).
- No new concept pages (NCSN 2019 and Tweedie's formula stay inside existing pages).
- Gaps: read from extracted text; figures and the appendix (proofs, hyperparameters) not checked.

## [2026-11-17] ingest | Path Integral Sampler (Zhang 2022), iDEM (Akhound-Sadegh 2024)
- Papers: [[Path Integral Sampler (Zhang 2022)]] (ICLR 2022): sampling as stochastic control; the optimal drift gives the Schrödinger bridge from a point to $\mu$ (Thm. 1); trained on a Girsanov path-space KL; importance weights give unbiased $Z$ (eq. 19). [[iDEM (Akhound-Sadegh 2024)]] (ICML 2024): diffusion sampler for Boltzmann densities trained on a Monte Carlo estimate of the noised score from the energy, with a replay buffer; off-policy and simulation-free in the loss; beats FAB, PIS and DDS on LJ-55.
- PDFs renamed from the USB drive into `papers/Stochastic Methods/` (PIS) and `papers/Diffusion/` (iDEM).
- Updated: Diffusion models, Score matching, Langevin dynamics, Equivariance, Normalizing flows, KL divergence, Hamiltonian Monte Carlo, NUTS.
- No new concept pages (none for Schrödinger bridge, Feynman-Kac, Girsanov, importance sampling, FAB, DDS or EGNN).
- Gaps: read from extracted text; figures not seen; PIS appendix read only for App. G; iDEM appendix (pp. 10-27) not read.

## [2026-11-18] index | Examples catalogue
- Indexed `wiki/examples/` (62 pages and `examples.csv`): [[Examples catalogue]] plus one page per worked example or dataset from the ME 697 and ME 539 books (136 notebook uses grouped into 60 examples).
- Added an Examples section to the index, and an `**Examples**:` back-link line on the 60 method and concept pages the examples link to.
- CLAUDE.md: documented `wiki/examples/`, page type `example`, and area `me539`.
- No new sources (the books were already listed); no source pages written.

## [2026-11-19] maintenance | Textbook moves, new reference books
- The user reorganised `text_books/`: both Bilionis course books, plus the four statistics books formerly under `Mathmatics/`, now sit in `text_books/Machine Learning & Statistics/`; `Category Theory/` now sits under `Mathmatics/`. Rewrote the source paths in 149 files (all pages, `examples.csv`, CLAUDE.md, sources.md) to match.
- Indexed new reference PDFs in [[sources]]: Särkkä, *Bayesian Filtering and Smoothing* (1st ed., 252 pp.), Murphy, *Probabilistic Machine Learning: Advanced Topics* (1370 pp.), and the ME 539 book PDF (914 pp., with a per-chapter split in `chapters/`). Status reference; not ingested.
- Added **Further reading** chapter pointers to [[Kalman filter]], [[Particle filter]], [[Variational inference]] and [[Stochastic state-space model]].
- Restored 25 textbook PDFs that were Git LFS pointer stubs (from the local LFS cache, no download).

## [2026-11-19] ingest | Space-habitat papers, SMURF, Mak 1999, Ganguly 2023
- New folder `papers/Space Habitats/` with new area slug `habitats` (recorded in CLAUDE.md, new index section).
- [[EKF leak severity (Mirfarah 2025)]]: EKF on (cabin pressure, leak area) with EM or VB noise tuning; EKF+EM gives 10.05% experimental leak-area NRMSE against 27.07% for the plain EKF, but its 95% intervals under-cover (PICP 36.59-53.66%). VB does not beat the EKF.
- [[EWARS leak estimation (Rautela 2023)]]: adaptive refined search with an exponentially weighted objective; 300 instead of 10,000 evaluations, under 1% error, no UQ.
- [[Communication delays in habitats (Mirfarah 2026)]]: experiments on a habitat testbed; delay lowers every resilience metric (HRM, DMN, ABM), non-linearly under compound faults. Bayesian NIG contrasts.
- [[Thermomechanical CPT for lunar habitats (Montoya 2025)]]: 3D thermomechanical cyber-physical testing; control errors J1-J4 under 5%, PM1-PM3 above 90%, a ~10 K residual at the regolith-structure interface.
- [[SMURF (Hans 2026)]]: label-free per-patient implicit geometry and velocity fields for 4D flow MRI, segmentation and velocity in one likelihood; Dice ~75% vs ~50% for zero-shot MedSAM2, divergence and momentum residuals 70-80% below the clinical pipeline.
- [[Monte Carlo bounding for stochastic programs (Mak 1999)]] and new method page [[Sample average approximation]]: statistical optimality-gap bounds with common random numbers.
- [[Amortized VI systematic review (Ganguly 2023)]]: survey; inference gap = approximation + amortization gap.
- Back-links added on 16 concept and paper pages. The Neural information field filter PDF given was the accepted manuscript of the paper already ingested ([[Neural information field filter (Hao 2025)]]); not added.

## [2026-11-19] examples | Lab-paper examples, dynamical systems table, planned examples
- [[Examples catalogue]]: added 47 examples from lab papers (source and data links) and a Planned examples section; `examples.csv` gained 47 `paper` rows and 51 `planned` rows.
- New overview [[Dynamical systems table]]: system types by axis, equation class and property, with the catalogue examples placed on it and the gaps listed.
- 51 new `example` pages with `status: lead` for planned examples that fill those gaps (jump processes, cellular automata, hybrid and non-smooth, SPDEs, quantum, interacting particles, conservative, Markov chains, point processes, delay, differential-algebraic, quasi-periodic, multiscale, and ten canonical systems). Written from web search, not from ingested sources.
- Link check: 62 data links opened by script; 55 resolved, 7 flagged on their pages (FRED times out for scripts, IBM double pendulum download looks dead, one OSF copy may be private, Kaggle needs a login, two bot walls).
- Index: added the 51 pages and the table page to the Examples section. No sources added.

## [2026-11-21] ingest | Lund NES papers, SMC², Gorbach 2017
- [[UKF identification of a nonlinear energy sink (Lund 2020)]]: joint UKF on a lab Duffing-type energy sink; 5000 prior trials; training on the less sensitive signal and selecting on the more sensitive one (Sobol order) is most robust. The "Lund" values quoted by [[Neural information field filter (Hao 2025)]] are this paper's sub-modal model, not its min-MSE model; noted on both pages.
- [[Sobol sensitivity for identification experiments (Lund 2019)]]: time-varying Sobol indices pick excitation signals; tight estimates need strong and long sensitivity; the UKF variance ratio wrongly flags $c_f$ as unidentifiable.
- [[SMC² (Chopin 2013)]]: SMC over parameters with a particle filter per particle and PMMH moves; exact for any $N_x$, evidence for free, cost grows with $t$. Now linked as the baseline in [[IFT state and parameter estimation (Hao 2024)]].
- [[Scalable VI for dynamical systems (Gorbach 2017)]]: GP gradient matching with closed-form mean-field updates for mass-action ODEs; about 10x faster than splines on Lotka-Volterra, 1000-state Lorenz-96 in under 400 s.
- Back-links on [[Kalman filter]] (UKF), [[Sobol indices]], [[Sensitivity analysis]], [[Identifiability]], [[Particle filter]], [[Particle MCMC]], [[Variational inference]].
- Skipped as already ingested (same files): Rautela EWARS, Mirfarah communication delays, Mirfarah EKF, Mak 1999, Ganguly 2023, SMURF, Montoya CPT. The Neural information field filter manuscript is again the accepted copy of the ingested paper; not added.

## [2026-11-21] ingest | Eastman statistical mechanics book
- Source: Peter Eastman, *Introduction to Statistical Mechanics* (github.com/peastman/statmech @cdf566e, CC BY-ND 4.0), 8 chapters. Cited externally: `text_books/` is read only. Folded into topic pages, no book page.
- New pages: [[Boltzmann distribution]], [[Partition function]], [[Statistical entropy]], [[Free energy]], [[Ising model]], [[Mean-field theory]], [[Phase transition]], [[Equipartition theorem]], [[Fluctuation-dissipation theorem]], [[Liouville's theorem]], [[Ergodicity]], [[Central limit theorem]].
- [[Information field theory]]: new stat-mech dictionary section (energy ↔ information Hamiltonian, Z ↔ evidence, free energy ↔ −ELBO, mean field, tempering, metastability ↔ mixing). Inference links are marked **[unverified]**: the book is pure physics.
- Back-links and Covered-in lines on [[Langevin dynamics]], [[Brownian motion]], [[Ornstein-Uhlenbeck process]], [[Hamiltonian Monte Carlo]], [[Variational inference]], [[Laplace approximation]], [[Markov chain Monte Carlo]], [[ELBO]], [[KL divergence]], [[Energy functional]], [[Ising model (retina spikes)]], [[Generalised Langevin equation]].

## [2026-11-21] ingest | Embedded model bias quantification with measurement noise (Andrés Arcones 2025)
- Source: arXiv:2410.12037v2, filed as `papers/Bayesian/Andres Arcones, Weiser, Koutsourelakis, Unger - Embedded Model Bias Quantification with Measurement Noise for Bayesian Model Calibration.pdf`.
- New pages: [[Embedded model bias with noise (Andres Arcones 2025)]], [[Embedded model inadequacy]].
- Takeaways: additive Gaussian embedding θ̃ = θ_m + δ with PCE moments; noise-aware ABC (γ = √(π/2)) and IN likelihoods plus new GMM/RGMM; ABC is near-exact and the most sensitive to σ_N and outliers, IN the most robust; pushing the full posterior gives honest spread on an unobserved heat QoI. Wiki note flags a sample-variance typo in eqs. 36 and 47.
- Back-links on [[Model-form error detection]], [[Hierarchical Bayesian model]], [[Polynomial chaos]], [[Bayesian inverse problems]], [[Multi-fidelity modeling]].

## [2026-11-21] ingest | Enßlin, Information Theory & Information Field Theory
- Source: Torsten Enßlin, lecture notes (LMU / MPA, PDF dated July 2026, 186 pages, 17 chapters), added at the user's request as `text_books/Machine Learning & Statistics/Ensslin - Information Theory & Information Field Theory.pdf` (untracked in the `text_books` repo). Folded into topic pages, no book page. Page cites are PDF pages (printed = PDF − 6).
- New pages, Part I: [[Cox's theorem]], [[Bayesian inference]], [[Bayesian decision theory]], [[Achieved information gain]], [[Fisher information]], [[Maximum entropy principle]], [[Multivariate Gaussian]].
- New pages, Part II-III: [[Information Hamiltonian]], [[Wiener filter]], [[Signal response]], [[Wiener-Khinchin theorem]], [[Lognormal Poisson model]], [[Free theory (IFT)]], [[Interacting information field theory]], [[Gibbs free energy]], [[Critical filter]], [[Information field dynamics]], [[Conjugate gradient]], [[Power spectrum estimation]], [[Correlated field model]], [[Metric Gaussian variational inference]], [[Geometric variational inference]].
- Updated with Covered-in lines and sections: [[Information field theory]] (hub section and notation note), [[Operator calculus for free theory]], [[Gaussian process]], [[Wiener process]], [[Ornstein-Uhlenbeck process]], [[Stochastic differential equation]], [[Geometric Brownian motion]], [[Kalman filter]], [[Convolution]], [[Fourier transform]], [[Energy functional]], [[Partition function]], [[Free energy]], [[KL divergence]], [[Statistical entropy]], [[Variational inference]], [[Laplace approximation]], [[Boltzmann distribution]], [[Central limit theorem]], [[Active learning]], [[Riemannian manifold HMC]], [[Bayesian inverse problems]], [[MAP uniqueness in IFT (Alberts 2025)]].
- Takeaways: the Wiener filter m = Dj is Bayes for the linear Gaussian model and the best linear estimator for any model with the same second moments; for homogeneous statistics it is diagonal in Fourier space and P_m + P_D = P_s; the free theory of IFT is the Wiener filter; MAP is the tree level of the diagram expansion and loops correct it; the Gibbs free energy at T = 1 is the KL up to −ln P(d), which ties thermodynamical inference to MGVI and geoVI; KL is derived as the ideal achieved information gain and the Fisher metric as its local expansion; MaxEnt with known mean and covariance gives the Gaussian.
- Notation: Enßlin's S, N, D are covariances (the hub page uses S as precision); his β tempers the whole Hamiltonian, unlike the trust β on the physics energy. Both noted on the pages.
- Wiki notes flag book typos: Wick theorem index (p. 96), x = ½√λ should be 2√λ (p. 183, checked against the page), n(n−1)/2 covariance parameters (p. 177), CG bound without the factor 4 and square (p. 171), a garbled log-determinant line in ch. 16 (result reconstructed, marked **[unverified]**).
- Equations were checked against page images on about 20 pages; the rest were transcribed from extracted text.
- Follow-up: added [[Jeffreys prior]] (scale case from §13.3; general form is a Wiki note, **[unverified]**) and the ch. 7 field-calculus rules on [[Gaussian process]].

## [2026-11-22] examples | How each example is judged
- [[Examples catalogue]]: added a judging column to the All examples, lab papers and Planned examples tables. `examples.csv` gained `metric`, `compared_against` and `judging_basis`.
- Lab-paper rows use the metrics and baselines on [[Lab evaluation metrics]]; papers not on that page are marked "not surveyed". Book and planned rows carry a suggested metric by task, not one read from the notebooks.
- Surveyed the nine remaining sources (eight papers and one repository) and filled their rows; added them to [[Lab evaluation metrics]] under "Further papers behind catalogue examples". Oxidation mass uptake is abstract only; two papers were partly read.
- Read the results sections of the six papers that were abstract-only, partly read or thinly read and firmed up their rows in [[Examples catalogue]], `examples.csv` and [[Lab evaluation metrics]]. No "partly read" or unverified labels remain on these rows. Dropped ESS from the free-energy entry (not reported as a result).
- Read the results and uncertainty appendix of the 3D particle reconstruction paper (Hans 2024, MST) and firmed up its rows; the last unverified judging label is gone. Its data repository is named in the paper but is not public.

## [2026-11-23] update | Andrés Arcones et al., journal version
- Source: the Data-Centric Engineering version (2026, 7:e7, doi:10.1017/dce.2025.10035, 45 pp.), added as `papers/Bayesian/Andres Arcones, Weiser, Koutsourelakis, Unger - Embedded Model Form Uncertainty Quantification with Measurement Noise for Bayesian Model Calibration.pdf`. Retitled from "model bias" to "model form uncertainty". The arXiv v2 file stays as the preprint.
- Updated [[Embedded model bias with noise (Andres Arcones 2025)]] in place (page name kept for links): venue, year, file, data DOI, version note, journal equation numbers (ABC noise eq. 24, IN eq. 26, GMM eqs. 27-40, RGMM eqs. 41-49), the new App. B gradient and Hessian analysis of the noisy ABC likelihood (Table B1), the homoscedastic-noise assumption, and the ε = 1e-6 statement.
- The sample-variance typo flagged on 2026-11-21 is fixed in the journal version. A new Wiki note records that eq. 35 divides by n-1 and eq. 46 by n (checked against the page image).
- Table 2, Table 5, ESS 837, the z-values and the true heat 91 338 J were checked against the journal text and are unchanged.
- [[MAP uniqueness in IFT (Alberts 2025)]]: the downloaded copy is byte-identical to the ingested `papers/IFT/` PDF; nothing added.
- `tools/refs.py`: the reference section now stops at an "A. <heading>" appendix line, and author-year entries with bare initials ("Xiu D and Karniadakis GE (2002)") now split. This restores the [[Wiener-Askey chaos (Xiu 2002)]] citation from the journal PDF. Cached parses of other PDFs were not redone.

## [2026-11-24] tooling | Papers converted to US Letter
- New `tools/letter.py`: each non-Letter page is embedded as a vector Form XObject, scaled to fit and centred on 612x792. Fonts, figures and image streams are copied byte for byte. Links and bookmarks are kept; named links become direct page jumps.
- Converted all 43 non-Letter PDFs in `papers/` in place. The originals are in `../personal-wiki-backups/pre-letter/`. Each conversion was checked for equal page count, visible text, link targets, image hashes and bookmarks before replacing the file.
- Left as is: Flow Matching Tutorial and Inflationary Flows slides (landscape), and the Einstein Brownian movement scan (rotated book spread).
- `make sort` now converts each PDF after moving it, and `make` runs `make letter` first. `make test` covers an A4 round trip.

## [2026-11-29] tooling | Overlapping sub-wikis: classes, ML, lab

- New `tools/wikis.py`, run by `make wikis` and `make`, writes a `wikis` list into each page's frontmatter. 525 pages tagged: classes 219, ml 480, lab 178; 27 pages (linear-optimisation math) are personal-only.
- Lab rule: papers by Bilionis, Mirfarah, Alberts, Lund, Bolt, Dey (Anubhav), Singh or Hans (19 papers), the examples, and ME 697 / ME 539 pages.
- Bases views in `meta/`: Classes wiki, ML wiki, Lab wiki, linked from [[index]]. No pages moved. Design: notes/003.

## [2026-11-30] ingest | Four papers: Fourier diffusion, functional priors, MGVI
- [[Fourier space diffusion (Falck 2025)]]: DDPM's white noise kills high frequencies first and makes their reverse step non-Gaussian; EqualSNR noise ($\Sigma_{ii}=cC_i$) gives on-par FID and near-chance high-frequency detection (Tables 1-2, p. 7).
- [[Learning functional priors and posteriors (Meng 2022)]]: PI-GAN prior (PINN or DeepONet), then NUTS on the GAN latent. Fractional $\alpha$ 1.5187 ± 0.1333 vs 1.4523 (p. 13).
- [[Good functional prior for BDL (Tran 2022)]]: BNN weight priors fitted to a hierarchical GP by Wasserstein distance; GPi-H tops CIFAR10 for all three nets (Table 2, p. 24).
- [[MGVI (Knollmüller 2019)]]: paper page beside the existing method page [[Metric Gaussian variational inference]]; Tables 1-2 (pp. 28, 46) vs HMC, ADVI, Laplace.
- Back-links added on 16 concept pages. Tran and Meng are cross-linked: the same Wasserstein-critic functional prior, in weight space and in GAN latent space.

## [2026-11-30] ingest | Improved DDPM (Nichol 2021)
- [[Improved DDPM (Nichol 2021)]]: learned variances (eq. 14), hybrid loss with λ = 0.001 (eq. 15), cosine schedule (eq. 16), importance-sampled $L_{vlb}$ (eq. 17). ImageNet 64² NLL 3.53 against DDPM's 3.77 (Table 3 p. 6).
- Fast sampling: near-optimal FID at 100 of 4000 steps; DDIM wins below 50 steps (Fig. 8 p. 6).
- Against BigGAN-deep: FID 2.92 vs 4.06, recall 0.71 vs 0.59 (Table 4 p. 7).
- The supplement is a separate PDF with tables and figures numbered from 1, cited as "Supp."
- Back-links on Noise schedule, DDPM, DDIM, Diffusion models, DDPM (Ho 2020) and Fourier space diffusion (Falck 2025).

## [2026-11-30] ingest | EDM (Karras 2022), EDM2 (Karras 2024), Min-SNR weighting (Hang 2023)
- [[EDM (Karras 2022)]]: VP, VE and DDIM as one σ-ODE (Table 1 p. 3). Heun sampler with ρ = 7 steps (Alg. 1, eq. 5 p. 5); preconditioning and log-normal σ training (eqs. 7-8). CIFAR-10 FID 1.79 at 35 NFE (Table 2 p. 9); ImageNet-64 1.36.
- [[EDM2 (Karras 2024)]]: magnitude-preserving U-Net takes ImageNet-512 FID from 8.00 to 2.56 (Table 1 p. 2). Post-hoc EMA picks the EMA length after training (§3). XXL: 1.81 with CFG (Table 2 p. 7).
- [[Min-SNR weighting (Hang 2023)]]: timesteps as conflicting tasks; w_t = min{SNR(t), 5}; 3.4× faster convergence; ImageNet-256 FID 2.06 (Table 5 p. 8).
- The appendices for EDM and EDM2 and the Min-SNR supplement are not in the PDFs; the pages mark what relies on them.
- Back-links on Noise schedule, Diffusion models, DDPM, DDIM, Score matching, Score SDE (Song 2021), DDIM (Song 2021), Improved DDPM (Nichol 2021) and Classifier-free guidance (Ho 2022).

## [2026-11-30] ingest | FunDiff (Wang 2026)
- [[FunDiff (Wang 2026)]]: function autoencoder (ViT + Perceiver encoder, query-anywhere decoder) plus a rectified-flow DiT in the latent space (Fig. 1 p. 5, eq. 9 p. 13).
- Theory: W1 ≤ autoencoder error + Lip(D) · latent W1 (eq. 1 p. 3). RKHS and Barron rates; minimax lower bound matching up to poly(log log n) (Theorems 1-3).
- Physics enters only through the decoder: periodic embedding, stream function, symmetrised decoder, or PDE-residual loss.
- Kolmogorov, Burgers, linear elasticity and RANS mass transfer; beats FNO, CViT, DPS and DiffusionPDE on noisy, low-resolution reconstruction (Figs. 3-6).
- Published Nat. Commun. 17:5749 (2026). The Supplementary (proofs, baselines) is not in the PDF.
- Back-links on Diffusion models, Flow matching, Neural operator, Burgers equation, Diffusion posterior sampling, PISD (Gallon 2026), Generative priors for turbulence (Wang 2026) and Flow matching tutorial (Chen 2024). PISD's plain-text "FunDiff (Wang 2025)" is now a link.


## [2026-12-01] ingest | FokasNets (Georgiou 2026)
- [[FokasNets (Georgiou 2026)]]: PINNs and DeepONets for mixed boundary data. The missing value trace on the Neumann boundary is solved from a finite Fokas Global Relation at every loss evaluation, then imposed exactly by a lift (eqs. 19, 37-42).
- Gradient through the completion by the implicit function theorem (Prop. 3.2 p. 14); stability and universal approximation in §4.
- Fokas-PINN best on all elliptic and evolution tests; FONet beats (lifted) PI-DeepONet by 3-40x, about 10^4x for pure-Neumann data (Tables 1-4).
- Per-evaluation cost 1.3-2x for single problems; Gauss-Newton with the implicit Jacobian adds cost set by the trace size only (§6.6).
- arXiv v2, 28 Nov 2026; PDF copied from the FokasNets Test project.
- Back-links on PINN, DeepONet, Neural operator, PINNs (Raissi 2019), DeepONet (Lu 2021), Physics-informed ML review (Karniadakis 2021) and Parametric PINN.

## [2026-12-01] ingest | Entropy switch (Manikkan 2026)
- [[Entropy switch (Manikkan 2026)]]: Bayesian discovery of RC thermal network structure. Every dimensionless parameter passes through a ReLU, so a negative sample switches that R, C or heat source off (eqs. 5-10).
- The second law motivates the switch: entropy generation forces each conductance to be non-negative (eqs. 3-4).
- Mixture prior with mass below zero; posterior mass above zero is the inclusion probability. One NUTS run selects structure and parameters (eqs. 15-20).
- Synthetic 4R3C, four offices (1 day training, 9-day forecast) and two ecobee homes (36 h forecast); 36-60% of parameters removed.
- Posterior strongly multimodal; results conditional on one chain. Appendices A-D are in a separate supplement, not in the PDF.
- Int. J. Therm. Sci. 230 (2026) 111148. Downloads file renamed in place.
- Back-links on NUTS, Model-form error detection, Bayesian model averaging, Identifiability, IFT state and parameter estimation (Hao 2024), Neural information field filter (Hao 2025), Communication delays in habitats (Mirfarah 2026) and the ecobee and Twin Houses RC examples.

## [2026-12-11] ingest | Ranftl 2022, Ranftl 2023, Alberts 2026 (BNN priors from GP kernels)
- [[Physical activations from the NN-GP limit (Ranftl 2022)]]: choose the activation so the infinite-width NNGP kernel obeys a linear PDE; 1D Helmholtz gives a sine activation and a hard physics constraint (eqs. 8-15).
- [[Physics-consistent infinite NNs (Ranftl 2023)]]: physics-consistency condition for the network itself, which couples activation and weight prior (eq. 8); finite nets look Gaussian by about 100 neurons (Fig. 5).
- [[Mercer priors for BNNs (Alberts 2026)]]: Mercer prior, a weight prior from the GP precision operator's eigenpairs, sampled with SGLD; matches Brownian motion at about 1000 eigenpairs and 1000 neurons; motorcycle, Mauna Loa CO2 and OFI conductivity examples.
- Alberts and Bilionis thank Sascha Ranftl (now Purdue ME) for the conversation behind the idea and cite his NeurIPS 2023 workshop paper.
- Back-links on Neural network Gaussian process, Gaussian process, Karhunen-Loève expansion, SGLD, Information field theory, PINN, Kernel integral operator, Bayesian neural networks, Mercer's theorem, RKHS, PIFT (Alberts 2023), IFT thermal conductivity (Alberts 2026), Wide networks as GPs (Matthews 2018), SIREN, Fourier features, Brownian motion and Priors in BDL (Fortuin 2022).

## [2026-12-21] ingest | Reimer 2026 (agent harnesses), Pierce 1991 (category theory book)
- [[Agent harnesses (Reimer 2026)]]: a harness is a lens from a socket and its own coordination state to an external interface; it lives in the category Harn, with sequential, parallel, state-holding and hierarchical composition. Harn has no products or coproducts (Thm. B.7). Chat, tools, Bash, skills and an autoresearch harness whose best score never regresses for any model (Prop. 7.1).
- Pierce, Basic Category Theory for Computer Scientists, added to text_books/Mathmatics/Category Theory; folded into [[Category]], [[Functor]], [[Natural transformation]], [[Adjunction]] and [[Universal property]], with new pages [[Cartesian closed category]] and [[F-algebra]]. Book page = PDF page minus 12.
- Back-links on Polynomial equipment interfaces (Bilionis 2026), Dependent lens, Dynamical system as lens, Polynomial functor, Moore machine and Poly product.

## [2026-12-21] ingest | Dhayalkar 2025 (particle filter tutorial)
- [[Particle filter tutorial (Dhayalkar 2025)]]: beginner mini-book on the bootstrap (SIR) particle filter; importance-sampling derivation, ESS with resampling below N/2, hand-worked 5-particle 1D example and Python for 2D constant-velocity tracking. arXiv:2511.01281.
- Back-links on Particle filter, Kalman filter, Stochastic state-space model and SMC² (Chopin 2013).

## [2026-12-21] wanted | Andrieu 2010 (particle MCMC)
- Added to [[wanted-papers]] under "Added by hand": the one particle filter paper named in ME 697 Module 7 (lecture 7.3.4). `make refs` now keeps that section.

## [2026-12-21] ingest | Andrieu 2010 (particle MCMC)
- [[Particle MCMC (Andrieu 2010)]]: PIMH, PMMH and particle Gibbs; exact for any number of particles; nonlinear state-space and stochastic volatility examples. Printed discussion not read.
- Replaced the unverified unbiased-likelihood claims on Particle MCMC and Particle filter with page citations.
- Back-links on SMC² (Chopin 2013), Particle filter tutorial (Dhayalkar 2025), Stochastic state-space model, Markov chain Monte Carlo and Metropolis-Hastings correction. Removed from [[wanted-papers]].

## [2026-12-21] ingest | Hänseroth 2026 (diffusion system identification)
- [[Diffusion system identification (Hänseroth 2026)]]: one conditional diffusion model for joint inference and reconstruction in state-space models; Markov attention mask; state posteriors hold on longer records, parameter posteriors stay too wide.
- Back-links on Particle MCMC, Particle MCMC (Andrieu 2010), Stochastic state-space model, Diffusion models, Amortized VI, Bayesian inverse problems, Diffusion posterior sampling and Score matching.

## [2026-12-21] ingest | Doucet & Johansen 2008 (particle filtering and smoothing tutorial)
- [[Particle filtering and smoothing tutorial (Doucet 2008)]]: particle filters as one generic SMC algorithm; proposals, auxiliary filter, resample-move, block sampling, Rao-Blackwellisation, smoothing. Known parameters only.
- Replaced the unverified limits on Particle filter with page citations.
- Back-links on Particle filter, Stochastic state-space model, Particle MCMC (Andrieu 2010), Particle filter tutorial (Dhayalkar 2025) and Kalman filter.

## [2026-12-21] ingest | Arulampalam et al. 2002 (particle filter tutorial)
- [[Particle filter tutorial (Arulampalam 2002)]]: SIS, SIR, auxiliary and regularised filters with pseudo-code; RMSE comparison with the extended Kalman filter. Known parameters only.
- Replaced the unverified extended Kalman claim on Kalman filter with a page citation.
- Back-links on Particle filter, Kalman filter, Stochastic state-space model, Particle filter tutorial (Dhayalkar 2025) and Particle filtering and smoothing tutorial (Doucet 2008).
