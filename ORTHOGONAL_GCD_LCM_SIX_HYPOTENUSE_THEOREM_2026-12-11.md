# Orthogonal gcd–lcm decomposition of the six primitive hypotenuses

**Date:** 2026-12-11  
**Claim:** M-119  
**Status:** exact theorem for every hypothetical primitive perfect cuboid. It is a cross-network synthesis of the matching-hypotenuse square-product theorem (M-116) and the body-hypotenuse gcd lattice (M-117). It is not a nonexistence theorem.

## 1. Setup

Let (A,B,C) be the edges, (D) the integral body diagonal, and (E,F,G) the face diagonals of a hypothetical primitive perfect cuboid, with
[
E^2=A^2+B^2,quad F^2=A^2+C^2,quad G^2=B^2+C^2,quad
D^2=A^2+B^2+C^2.
]
Let
[
u=gcd(A,C),quad v=gcd(A,B),quad e=gcd(B,C),
]
[
q_A=gcd(A,G),quad q_B=gcd(B,F),quad q_C=gcd(C,E).
]
The matching-derived primitive hypotenuses are
[
h_A=rac{EF}{uvq_Bq_C},quad
h_B=rac{EG}{veq_Aq_C},quad
h_C=rac{FG}{ueq_Aq_B}.
]
The body-derived primitive hypotenuses are
[
H_A=rac D{q_A},qquad H_B=rac D{q_B},qquad H_C=rac D{q_C}.
]
Put (Q=q_Aq_Bq_C) and (T=D/Q).

M-116 gives
[
h_Ah_Bh_C=Z^2,qquad
Z=rac{EFG}{uveq_Aq_Bq_C}inmathbb Z,
qquad gcd(Z,D)=1.
]
M-117 gives that (q_A,q_B,q_C) are pairwise coprime divisors of (D), and
[
gcd(H_A,H_B)=rac D{q_Aq_B},quad
gcd(H_A,H_C)=rac D{q_Aq_C},quad
gcd(H_B,H_C)=rac D{q_Bq_C},quad
gcd(H_A,H_B,H_C)=T.
]

## 2. Theorem (M-119): orthogonal gcd–lcm decomposition

For every hypothetical primitive perfect cuboid as above, the two triples of primitive hypotenuses satisfy all of the following.

**(a) Complete cross-network coprimality.**
[
oxed{gcd(h_i,H_j)=1quad
(iin{A,B,C}, jin{A,B,C}).}
]
Equivalently,
[
oxed{gcd(h_Ah_Bh_C, H_AH_BH_C)=1.}
]

**(b) Exact body-network gcd–lcm endpoints.**
[
oxed{operatorname{lcm}(H_A,H_B,H_C)=D,qquad
gcd(H_A,H_B,H_C)=T.}
]
The pairwise intersections are exactly
[
oxed{
gcd(H_A,H_B)=D/(q_Aq_B),quad
gcd(H_A,H_C)=D/(q_Aq_C),quad
gcd(H_B,H_C)=D/(q_Bq_C).
}
]

**(c) Product and squareclass decomposition.**
[
oxed{
(h_Ah_Bh_C)(H_AH_BH_C)=Z^2D^2T,
qquad gcd(Z,D)=1.
}
]
In particular,
[
oxed{operatorname{sf}(h_Ah_Bh_CH_AH_BH_C)=operatorname{sf}(T).}
]

Thus the matching network is a square-product block whose every vertex is coprime to every vertex of the body network; the body network has lcm (D), triple gcd (T), and the displayed pairwise gcds. The only squareclass left in the product of all six primitive hypotenuses is the common content of the body network.

## 3. Proof

Since (h_Ah_Bh_C=Z^2), each (h_i) divides (Z^2). Hence every prime dividing any (h_i) divides (Z). M-116 gives (gcd(Z,D)=1), while each (H_j=D/q_j) divides (D). Therefore (gcd(h_i,H_j)=1) for every pair (i,j). This proves (a).

For (b), M-117 gives pairwise coprimality of (q_A,q_B,q_C), and each is a divisor of (D). For divisors (r_1,r_2,r_3) of (D),
[
operatorname{lcm}(D/r_1,D/r_2,D/r_3)
=D/gcd(r_1,r_2,r_3).
]
Taking (r_1=q_A,r_2=q_B,r_3=q_C), their pairwise coprimality gives (gcd(q_A,q_B,q_C)=1), so the lcm is (D). The triple gcd and pairwise gcd formulas are the M-117 gcd-lattice identities.

Finally, M-116 gives (h_Ah_Bh_C=Z^2), and M-117 gives
[
H_AH_BH_C=D^3/(q_Aq_Bq_C)=D^2T.
]
Multiplication proves (c). Since (gcd(Z,D)=1), the squarefree kernel of (Z^2D^2T) is (operatorname{sf}(T)). (square)

## 4. Why the cross-network statement is the point

M-116 alone supplies a square product for the matching-derived triple and a coprimality statement between (Z) and the original edge/body-diagonal support. M-117 alone supplies the exact gcd lattice for the body-derived triple. M-119 identifies the stronger incidence-level consequence: **all nine cross-pairs of primitive hypotenuses are coprime**, while the body triple spans all of (D) by its lcm. This gives a clean arithmetic separation of the two three-triangle networks, not merely a squareclass formula for their combined product.

The theorem is useful as a support-transfer rule: any prime found in a matching-derived primitive hypotenuse is excluded from every body-derived primitive hypotenuse; conversely, every prime dividing (D) occurs in at least one body-derived hypotenuse because their lcm is (D). The primes of (D) therefore live entirely in the body network, with overlap prescribed exactly by the three q-atoms.

## 5. Prior-art boundary

A targeted search of the perfect-cuboid literature located:
- the Gaussian-integer study of primitive Pythagorean triples and enumeration of triples with a fixed hypotenuse (Wongpradit–Sangwisut, 2023);
- classical restrictions on prime factors of a perfect-cuboid body diagonal (Roberts, 2010);
- the common-hypotenuse/body-diagonal factorization programme (AMRAL, 2026);
- Peschmann's Master-Hit, Gaussian and E1 framework (arXiv:2605.00573, 2026).

These sources discuss relevant component structures, but the targeted searches did not locate the exact nine cross-pair coprimality statement together with the body-triple lcm/gcd lattice and matching square-product block. This is a **candidate novelty claim relative to the inspected literature**, not an absolute priority certification. The proof itself is a short composition of M-116 and M-117; the contribution is the explicit cross-network gcd–lcm formulation and its support-transfer interpretation. The theorem does not prove that a perfect cuboid exists or does not exist.

## 6. Dependencies

- M-116: `THREE_MATCHING_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-10.md`.
- M-117: `FOUR_STAR_GAUSSIAN_ACTIVATION_THEOREM_2026-12-10.md`.
- M-118: `SIX_HYPOTENUSE_CROSS_NETWORK_SQUARECLASS_THEOREM_2026-12-11.md`.
