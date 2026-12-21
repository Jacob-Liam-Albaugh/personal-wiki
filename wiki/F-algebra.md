---
type: definition
area: dsl
wikis: [ml]
source-ref: "Pierce 1991, Def. 2.2.2; §3.4"
tags: [category-theory]
---

# F-algebra

**Summary**: For an endofunctor $F$, an object $A$ with a map $a : F(A) \to A$. Homomorphisms are maps that commute with the structure. An initial $F$-algebra is a fixed point of $F$, which is how recursive data types and recursive domain equations are solved.

---

> [!definition] F-algebra (Pierce Def. 2.2.2, p. 41)
> Let $F : \mathcal{K} \to \mathcal{K}$ be a [[Functor]]. An $F$-algebra is a pair $(A, a)$ with $a : F(A) \to A$. An $F$-homomorphism $h : (A, a) \to (B, b)$ is an arrow $h : A \to B$ with
> $$h \circ a = b \circ F(h).$$

## Intuition

A signature of operations with arities is one functor (Pierce pp. 39-40):
$$F(S) = \sum_{\omega \in \Omega} S^{\mathrm{ar}(\omega)}.$$

An algebra for that signature is the same thing as one map $a : F(A) \to A$. The functor carries all the information about the operations. The construction covers algebras without equations only (Remark 2.2.3).

F-algebras and their homomorphisms form a [[Category]], F-Alg. If an algebra with structure map $a$ is initial in F-Alg, then $a$ is an isomorphism (Lambek's lemma; Pierce Ex. 2.2.4). Its carrier is then a fixed point of $F$:
$$F(A) \cong A.$$

## Examples

- Lists over $X$ are the initial algebra of the functor below. The unique map out of it is a fold.
  $$F(S) = 1 + X \times S$$
- Recursive domain equations: Pierce §3.4 (pp. 61-72) works the Smyth-Plotkin solution of equations like the one below. Their solutions are fixed points of functors on categories of domains (CPOs with embeddings). See [[Cartesian closed category]] for CPO.
  $$D \cong A + [D \to D]$$

## Where it appears

- The dual notion is an F-coalgebra, a map $A \to F(A)$, and it describes a state machine. A [[Moore machine]] or a [[Dynamical system as lens]] is a coalgebra in this sense **[unverified]**: neither Pierce nor the Poly pages state that link.

**Covered in**: Pierce, Basic Category Theory for Computer Scientists §2.2 (pp. 39-41), §3.4 (pp. 61-72)
**Sources**: `text_books/Mathmatics/Category Theory/Pierce - Basic Category Theory for Computer Scientists.pdf`.
**Last updated**: 2026-12-21

---

## Related pages
- [[Functor]]
- [[Category]]
- [[Cartesian closed category]]
- [[Universal property]]
