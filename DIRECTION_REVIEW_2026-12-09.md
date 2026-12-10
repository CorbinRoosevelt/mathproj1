> **HISTORICAL STRATEGY MEMO — PRIORITY SUPERSEDED.** Its original recommendation for the E_N^3 compatibility surface was later superseded, and the subsequent product-only priority has now been integrated with the master-tuple E1 target. Use [research/STATUS.md](research/STATUS.md) for the current arbitration.

# Literature audit and strategic review — 2026-12-09

> **Priority supersession (2026-12-09):** The strategic recommendation in this literature review to prioritize the global \(E_N^3\) compatibility surface is retained as a useful parallel line, but it is superseded as the project's primary priority by RESEARCH_PROTOCOL.md v1.1. The primary line is the product-only three-parameter normal form and its valuation/support analysis. The congruent-number rank-two/Kummer work is supporting research and must not displace that primary target.

This review expands the earlier literature audit and makes an explicit recommendation about research direction. It is based on primary arXiv text and the accepted journal manuscript where available. It does not claim that any cited work solves the perfect-cuboid problem.

## 1. Major new result: fixed-invariant finiteness and weighted zero density

Valery Asiryan, *Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids*, arXiv:2609.38650 (submitted 2026-09-29).

Primary source: https://arxiv.org/abs/2609.38650

For a rational perfect cuboid with ordered edges and space diagonal, define the squarefree similarity invariant

    N = sf(abcg/2)

and let E_N: y^2 = x^3 - N^2 x, with rank r_N. The paper proves:

1. For every positive squarefree N, the number M(N) of ordered rational perfect-cuboid similarity classes with invariant N is finite, with
       M(N) <= C_0^(1+r_N)
   for an absolute, explicit but astronomically large constant C_0.
2. For every fixed q>0,
       (1/X) sum_{N<=X, N squarefree} M(N)^q -> 0.
   In particular, the set of squarefree N admitting any cuboid has relative density zero.

The geometric mechanism is especially important. The cuboid configurations map injectively into a positive locus S_N^+(Q) on E_N^3. In positive coordinates x_i>N, y_i>0, the compatibility surface is defined by

    x_1*x_2*x_3 - N*(x_1*x_2+x_1*x_3+x_2*x_3) = 0.

The paper proves that no positive-dimensional real abelian coset contained in S_N can pass through the positive region. Quantitative Mordell–Lang then covers S_N(Q) intersected with E_N(Q)^3 by finitely many cosets, and each coset contributes at most one positive rational point.

Important scope:
- The fixed-N finiteness theorem does not use the rank-at-least-two obstruction; see the paper's proof around equations (26)-(27).
- The weighted density theorem does use the rank obstruction and quadratic-twist rank statistics.
- Density zero is not emptiness. A sparse exceptional set of N could still contain a perfect cuboid.
- The explicit bound is not remotely practical for enumerating all points at a given N.

This is now the strongest global theorem directly relevant to the problem that I found in this search.

## 2. The rank-at-least-two theorem is now repaired

Valery Asiryan, *On the Rank Condition for Perfect Cuboids*, arXiv:2610.10643 (submitted 2026-10-07).

Primary source: https://arxiv.org/abs/2610.10643

This paper identifies a gap in Paulsen–West (2022): translating a generator by a 2-torsion point interchanges the relevant abscissa sequences only at odd indices, not at even indices. It supplies the missing argument using division polynomials, Ingram's primitive-divisor theorem, and a positivity lemma.

The precise conclusion is stronger than merely an ambient rank bound: the three points associated with a positive cuboid configuration generate a subgroup of rank at least two on E_N.

This is a necessary condition, not a contradiction. In particular, it leaves rank-two configurations open.

The September 2026 finiteness paper predates this repair by about a week. Its fixed-N finiteness proof is independent of the rank obstruction, while its density theorem should be read together with the October repair.

## 3. New peer-reviewed global geometry of the cuboid surface

Michael Stoll and Damiano Testa, *Curves on the surface of cuboids*, Mathematics of Computation, DOI 10.1090/mcom/4238 (2026; accepted manuscript available from Warwick).

Primary accepted manuscript:
https://wrap.warwick.ac.uk/id/eprint/48790/2/WRAP-Curves-surface-cuboids-26.pdf

The authors study the projective surface in P^6 cut out by the three face-Pythagoras equations and the space-diagonal equation. A nondegenerate rational point on this surface is exactly a rational cuboid up to scaling.

Main results include:
- The surface has 48 A1 singularities; its minimal desingularization has geometric Picard rank 64, and the authors determine the full geometric Picard group and Galois action.
- They determine the automorphism group (order 1536).
- They classify all integral curves of degree at most 6 on the surface.
- They identify a genus-5 modular curve X(8) in a product-quotient description and derive constraints on low-genus curves.
- The algebraic part of the Brauer group is constant, so there is no algebraic Brauer-Manin obstruction to weak approximation.
- They explicitly leave open whether all curves of geometric genus at most one lie in their known collection. They explain that Bombieri-Lang, together with a positive answer to that curve-classification question, would imply only finitely many rational cuboids—not nonexistence.

This is an important geometric foundation, but not a direct proof strategy by itself. In particular, the absence of an algebraic Brauer-Manin obstruction means that a simple algebraic Brauer obstruction is not available.

## 4. The January elementary-descent paper is not a global proof

Stéphane Yelle, *An Elementary Obstruction to the Existence of a Perfect Cuboid*, arXiv:2602.00239v2.

Primary source: https://arxiv.org/html/2602.00239v2

The revised abstract and introduction explicitly say the work is exploratory and does not claim a definitive impossibility result. The later discussion says the gluing strategies studied fail, not that every possible cuboid is excluded. Do not treat it as a claimed global theorem.

## 5. Reassessment of the current fixed-(m,n) 2-Selmer line

Our fixed-fiber elliptic curve and quartic calculations remain mathematically relevant, but they have three limitations as a main global strategy:

1. They address one master-hit fiber at a time. No uniform theorem has been found that excludes every admissible (m,n).
2. The local 2-Selmer bases and sample rank-zero candidates in our code are still awaiting independent Magma/Sage verification.
3. Even a complete proof that every fiber in a finite or infinite master-hit subfamily has no admissible points would require a proved exhaustive reduction from every possible cuboid to that subfamily, with all exceptional cases handled.

The fiber work should therefore be retained as a supporting computational branch, not the main line of attack.

## 6. Strategic decision: change the main line to the global congruent-number compatibility surface

The primary object should now be Asiryan's surface S_N inside E_N^3, together with the positive locus S_N^+(Q), and the invariant N=sf(abcg/2).

The strongest known statements leave a very specific gap:
- Any hypothetical cuboid gives three points generating rank at least two.
- For each N, there are only finitely many such positive triples.
- The N admitting any such triple have density zero.
- None of these results proves that the finite set is empty for every N.

The next research program should focus on the remaining isolated rational points, especially configurations whose three points generate rank exactly two. This is a proposed research direction, not an assertion that the rank-two case is the only possible case: Asiryan's theorem gives a lower bound, not an upper bound.

Concrete tasks:
1. Re-derive the cuboid-to-E_N^3 map and inverse exactly, keeping signs, ordering, squarefree normalization, and degeneracies explicit.
2. Audit the rank-two theorem and determine whether its proof contains stronger restrictions on the subgroup generated by the three points (relations, parity, heights, or primitive divisors) that can be combined with the compatibility surface.
3. Study S_N intersected with products of finitely generated subgroups of E_N(Q), seeking an effective or uniform refinement of Mordell-Lang in this specific positive locus.
4. Investigate whether the genus-5 X(8) product-quotient geometry and Stoll–Testa's Picard/curve classification can give an unconditional obstruction to isolated positive rational points. Do not invoke Bombieri-Lang as a theorem.
5. Use the weighted zero-density result to prioritize, not discard, exceptional N. Density zero cannot prove no exceptional N exist.
6. Keep the fixed-(m,n) 2-Selmer code as a secondary tool for concrete test cases and cross-checks; do not promote its outputs to a global theorem.

## 7. Bottom line

I recommend a strategic pivot. The global congruent-number surface now has a stronger theorem base and a precise residual problem (isolated positive rational points) than our current fiber-by-fiber descent. Continue the fiber descent only where it can test or support the global program. No complete proof has been obtained.
