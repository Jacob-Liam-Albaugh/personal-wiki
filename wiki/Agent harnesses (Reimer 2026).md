---
type: paper
area: dsl
areas: [dsl, llms]
wikis: [ml, lab]
source-ref: "Reimer, Bilionis 2026, A Compositional Theory of Agent Harnesses"
tags: [category-theory, agents, llm]
authors: ["[[Maurice Reimer]]", "[[Ilias Bilionis]]"]
year: 2026
venue: "preprint (2026)"
file: "[[papers/DSL/Reimer, Bilionis - A Compositional Theory of Agent Harnesses.pdf]]"
---

# A compositional theory of agent harnesses (Reimer 2026)

**Summary**: The harness is the code around an LLM that stores history, picks prompts, calls tools and decides when to call the model again. This paper makes it a morphism in a new category Harn. Objects are [[Polynomial functor]]s (interfaces). A harness is a [[Dependent lens]] from a socket plus its own coordination state to an external interface. Harnesses compose in sequence, in parallel and hierarchically. The paper builds a chatbot, tool use, Bash, skills and a strict-improvement autoresearch loop. For the last it proves that the best score never regresses, whatever the model does.

**Authors**: Maurice Reimer, Ilias Bilionis · **Year**: 2026 · **File**: [[papers/DSL/Reimer, Bilionis - A Compositional Theory of Agent Harnesses.pdf]]

Page numbers below are PDF pages (58 pages; the body ends at p. 44, appendices A-D follow).

---

## Problem

Much of what makes a coding agent work is the software around the model, not the model (p. 1). Examples cited: SWE-agent beats a plain shell on SWE-bench Lite, and Terminal-Bench scores move with the harness (p. 1).

Existing formal accounts cover beliefs, decisions and uncertainty (BDI, MDPs, Dec-POMDPs). Others prove one guarantee for one harness, or compare whole agent designs as objects (p. 2).

The paper wants harnesses themselves to compose. Plugging harnesses together sequentially, side by side or nested should give a new harness (p. 2).

## Method

### Interfaces, lenses and systems (§2, pp. 3-18)

This section is background, following Niu and Spivak ([[Polynomial functor]]).

- A dependent interface is a set of outputs $O$ and, per output, a set of accepted inputs (Def. 2.1, p. 5). Its polynomial form is a sum of representables (Def. 2.4, p. 7).
- A lens has a forward map on positions and backward maps on directions (Def. 2.5, p. 10). See [[Dependent lens]].
- A deterministic dynamical system is a lens out of a state monomial $S y^S$ (Def. 2.7, p. 13). See [[Dynamical system as lens]] and [[Moore machine]].
- The running example is a chatbot and a human taking turns. A turn controller $\kappa$ and a routing section $\sigma$ do the coordination (§2.8).

### Harnesses and the category Harn (§3, pp. 19-26)

> [!definition] Harness (Def. 3.1, p. 19)
> Let $p, q$ be polynomials and $K$ a set. A harness with socket $p$, coordination-state set $K$ and external interface $q$ is a lens
> $$\chi : p \otimes (K y^K) \to q.$$
> It is closed when $q = y$.

- **Socket filling** (Def. 3.2, p. 20): plug a $p$-system $\varphi : S y^S \to p$ into the socket to get the assembled system
  $$(\varphi \otimes \mathrm{id}_{K y^K}) \mathbin{;} \chi : SK y^{SK} \to q.$$
- **State isomorphism** (Def. 3.3, p. 21): harnesses that differ only by relabelling $K$ are identified. An equivalence class is a harness class, written with a wavy arrow $\chi : p \rightsquigarrow q$.
- **Sequential composition** (Def. 3.4, p. 22): the composite of $\chi$ and $\psi$ has coordination state $KL$,
  $$[\chi] \rhd [\psi] := [(\chi \otimes \mathrm{id}_{L y^L}) \mathbin{;} \psi].$$
- **Harn** (Def. 3.5, p. 22): objects are polynomials; morphisms are harness classes; identities have a single state. Prop. B.3 (p. 48) proves it is a [[Category]].
- Socket filling is composition with a system viewed as a morphism $y \rightsquigarrow p$ (p. 24).

The paper relates Harn to two known constructions (p. 24):
- St. Clere Smithe's Hier: Harn specialises it to these lenses and quotients by relabelling.
- Para with parameters restricted to state systems $K y^K$: this gives the same composition formula.

### Operations (§3.6, pp. 24-26)

- **Parallel product** $\chi \boxtimes \psi$ (Def. 3.6). It is symmetric [[Monoidal category|monoidal]] with $\otimes$ on objects (Prop. B.4).
- **State-holding product** $\chi \times_h \psi$ (Def. 3.7). The direction tag picks which harness acts; the other one keeps its state. It is also symmetric monoidal (Prop. B.5).
- **State-holding pairing** (Def. 3.8): the diagonal followed by $\times_h$, for two harnesses on one socket.
- **No products or coproducts** (Thm. B.7, p. 50). Harn has no categorical product or coproduct. The reason is that a projection would have to throw away the retained state, and no choice of object fixes this. See [[Universal property]].

### Reusable constructions (§4, pp. 26-29)

- **Hold extension** (Def. 4.1): pair a system with the identity on $y$, so the component can idle ("hold") or take a direction ("deliver").
- **Hierarchical insertion** (Def. 4.2): put a harness into one component socket of another and leave the other sockets open. Sequential composition is the special case where the other socket is $y$. Filling and insertion commute (Prop. C.1).
- **Controller-routing harness** (Def. 4.3): split a harness into a controller system $\kappa : K y^K \to c$ and a stateless wiring lens $w : p \otimes c \to q$. The chat harness is this construction with $\kappa$ = turn controller and $w = \sigma$.

### Agent harnesses built in the calculus (§5-7, pp. 29-43)

- **Capabilities** (§5): add a call/result pair to the agent interface, an executor interface, and a controller and wiring. The universal harness constructor does this for one capability and then for any finite family (§5.3).
- **Stateful executor** (§5.5): an execution function $F_k : W_k U_k \to W_k V_k$ acts on a world state. Bash is the case where the world is the computer state.
- **Compilation** (§5.7): a translation lens turns a structured capability into Bash commands. It is inserted hierarchically, so the agent sees typed calls.
- **Skills** (§6): Markdown instructions are files in the computer state that the agent reads with Bash. Scripts are capabilities compiled to Bash.
- **Autoresearch** (§7): the protocol system is inserted into the agent socket of the Bash harness, so the harness enforces the loop and the agent's instructions do not need to. The running example is a Karpathy-style loop on `train.py` with metric val_bpb. Edits are kept or reverted and logged in `results.tsv`.

## Results

> [!theorem] Monotone current-best score (Prop. 7.1, p. 43)
> Under the strict-improvement selection rule, the score of the current best (lower is better) never increases after a successful resolution. It strictly decreases when a candidate is kept. It is unchanged after an edit failure, a failed evaluation or a non-improving report.

The guarantee holds for every next-action function of the model, because the harness's update rule, not the model, decides what is kept (p. 43). Appendix D adds a "resolution contract": under it, `train.py` holds the current best's program after each resolution (pp. 55-57).

The other results are structural:
- Harn is a category (Prop. B.3).
- The two products are symmetric monoidal (Props. B.4, B.5).
- Products and coproducts do not exist (Thm. B.7).
- Hierarchical assembly flattens (Props. C.1-C.3).
- The Bash harness runs each command once and returns before the next (Lemma D.1).

## Limitations

- The paper states these as assumptions, not consequences of the construction (pp. 38, 40):
  - reports come from actually running the program;
  - `program.md` and `prepare.py` stay unchanged;
  - commands keep the files well-formed.
- Systems are deterministic and discrete-time. The paper points to Hier for stochastic updates (p. 24).
- No implementation or experiments. Deriving code from Harn descriptions and multi-agent harnesses are named as future work (pp. 43-44).
- The work is funded by Eli Lilly through LPII, and Bilionis holds Lilly stock. This is declared on p. 44.

## Connections

- Same Poly machinery as [[Polynomial equipment interfaces (Bilionis 2026)]], which applies it to lab equipment and protocols; here the "equipment" is the model, the human and the computer.
- The monotone-best result is a harness-level version of the keep/revert ratchet in autoresearch loops.
- [[Poly (Spivak 2020)]] gives the dynamical-systems-as-lenses view the paper builds on.
- Not in wiki: Niu and Spivak's Polynomial Functors book as a paper page (it is in `text_books/`), St. Clere Smithe on Hier, Para (Capucci et al.), ReAct, SWE-agent, Terminal-Bench, Karpathy's autoresearch.

**Sources**: `papers/DSL/Reimer, Bilionis - A Compositional Theory of Agent Harnesses.pdf`.
**Last updated**: 2026-12-21

---

## Related pages
- [[Polynomial functor]]
- [[Dependent lens]]
- [[Dynamical system as lens]]
- [[Moore machine]]
- [[Category]]
- [[Monoidal category]]
- [[Poly parallel product]]
- [[Poly product]]
- [[Polynomial equipment interfaces (Bilionis 2026)]]
- [[Sequential protocol composition]]
