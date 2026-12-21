---
type: definition
area: dsl
wikis: [ml]
source-ref: "Pierce 1991, Defs. 1.10.1-1.10.2; §3.1"
tags: [category-theory]
---

# Cartesian closed category

**Summary**: A category with a terminal object, binary products and exponentials $B^A$, so that maps $C \times A \to B$ correspond one to one with maps $C \to B^A$ (currying). Typed lambda calculi are its internal language.

---

> [!definition] Exponential object (Pierce Def. 1.10.1, p. 34)
> In a category with binary products, $B^A$ is an exponential if there is an arrow $\mathrm{eval} : B^A \times A \to B$ such that every $g : C \times A \to B$ factors through a unique $\mathrm{curry}(g) : C \to B^A$:
> $$\mathrm{eval} \circ (\mathrm{curry}(g) \times \mathrm{id}_A) = g.$$

> [!definition] Cartesian closed category (Pierce Def. 1.10.2, p. 34)
> A category with a terminal object, binary products and an exponential for every pair of objects.

## Intuition

The exponential is a [[Universal property]]. Read as an [[Adjunction]], $- \times A$ is left adjoint to $(-)^A$ (Pierce Ex. 2.4.8, pp. 50-51):
$$\mathcal{C}(C \times A, B) \cong \mathcal{C}(C, B^A).$$

## Examples

- **Set**, with $B^A$ the set of functions (Ex. 1.10.3).
- **CPO**, complete partial orders with continuous maps, where $B^A$ is the CPO of continuous functions (Ex. 1.10.4). This is the setting for denotational semantics.
- **Poly** is cartesian closed (Niu-Spivak Thm 5.31): see [[Poly product]].
- **Mon** has no exponentials (Pierce, p. 33).

## Typed lambda calculus

The simply typed lambda calculus has the following pieces (Pierce §3.1, pp. 53-56):

| Calculus | Category |
|---|---|
| types | objects |
| unit type | terminal object |
| product type | product |
| function type | exponential |
| terms in a context | arrows |

The beta and eta rules are the two equations of the exponential. Every CCC models such a calculus, and every such theory gives a CCC.

## Where it appears

- The exponential is the categorical form of currying, used in [[Functor]]s of several variables.
- In Poly, the parallel product also has an internal hom. That closure is monoidal, not cartesian: see [[Poly parallel product]].

**Covered in**: Pierce, Basic Category Theory for Computer Scientists §1.10 (pp. 33-35), §2.4 (pp. 50-51), §3.1 (pp. 53-56)
**Sources**: `text_books/Mathmatics/Category Theory/Pierce - Basic Category Theory for Computer Scientists.pdf`.
**Last updated**: 2026-12-21

---

## Related pages
- [[Universal property]]
- [[Adjunction]]
- [[Category]]
- [[Poly product]]
- [[F-algebra]]
