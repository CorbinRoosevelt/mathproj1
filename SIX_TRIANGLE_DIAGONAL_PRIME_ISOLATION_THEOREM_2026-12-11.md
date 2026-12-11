# Six-triangle diagonal-prime isolation theorem

**Date:** 2026-12-11  
**Claim:** M-119  
**Status:** exact prime-incidence theorem for every hypothetical primitive perfect cuboid with integral body diagonal. It synthesizes M-116, M-117, and the M-83 valuation-star result. It is not a nonexistence theorem. The novelty claim is provisional and concerns the combined six-triangle incidence statement, not its component lemmas.

## 1. Notation

Let (A,B,C) be the primitive edges, (E,F,G) the face diagonals, and (D) the integral body diagonal. Let
[
q_A=gcd(A,G),quad q_B=gcd(B,F),quad q_C=gcd(C,E),
quad Q=q_Aq_Bq_C.
]
The three primitive matching-derived hypotenuses are
[
h_A=rac{EF}{uvq_Bq_C},quad
h_B=rac{EG}{veq_Aq_C},quad
h_C=rac{FG}{ueq_Aq_B},
]
where (u=gcd(A,C),v=gcd(A,B),e=gcd(B,C)). The three primitive body-triangle hypotenuses are
[
H_A=D/q_A,quad H_B=D/q_B,quad H_C=D/q_C.
]
Set
[
Z=rac{EFG}{uveQ},qquad T=gcd(H_A,H_B,H_C)=D/Q.
]
M-116 proves (h_Ah_Bh_C=Z^2) and (gcd(Z,D)=1). M-117 proves the body-hypotenuse gcd lattice and its complete prime activation dictionary.

## 2. Theorem (M-119): diagonal-prime isolation and 2-or-3 occupancy

For every odd prime (pmid D), the following hold.

1. **Matching-network exclusion:**
   [
   p
mid h_Ah_Bh_C.
   ]
   Thus a prime of the body diagonal occurs in none of the three primitive matching-derived hypotenuses.

2. **Body-network occupancy:** (p) divides at least two of (H_A,H_B,H_C). It divides all three if and only if (pmid T). Equivalently,
   [
   #{Xin{A,B,C}:pmid H_X}
   =
   egin{cases}
   2,&p
mid T,\
   3,&pmid T.
   end{cases}
   ]

3. **Exact exponent:** writing (d=v_p(D)) and (q_X=v_p(q_X)),
   [
   v_p(T)=min_X v_p(H_X)
   =d-v_p(Q).
   ]
   This is the common exponent in the three body hypotenuses; it is positive exactly in the three-occupancy case.

4. **Physical support refinement:** the two-occupancy case occurs exactly on a diagonal atom (XD) for which (v_p(X)>v_p(D)); the missing body hypotenuse is (H_X). The three-occupancy case occurs for singleton-(D) support or diagonal support (XD) with (v_p(D)>v_p(X)).

Consequently, among the six primitive hypotenuses
[
h_A,h_B,h_C,H_A,H_B,H_C,
]
every prime dividing (D) has occupancy exactly two or three, all within the body-derived block; none can occur in the matching-derived block. The primes with occupancy three are exactly the prime divisors of the common body content (T).

## 3. Proof

Since (D) is odd, every odd prime (pmid D) divides
(N=operatorname{sf}(ABCD/2)). M-116, using M-83, proves
[
gcd(N,Z)=1.
]
As (h_Ah_Bh_C=Z^2), each (h_X) divides (Z^2). Hence (p
mid h_Ah_Bh_C), proving (1).

For (2) and (4), apply the M-117 activation dictionary. Its active body Gaussian coordinates are exactly those (H_X) divisible by (p). For every (pmid D), at least two are active. On diagonal support (XD), the two coordinates other than (X) are always active; (H_X) is active precisely when (D) is the valuation-leading endpoint. On singleton-(D) support all three are active. The triple gcd is (T), so (pmid T) exactly when all three (H_X) are divisible by (p). Finally,
[
v_p(T)=v_p(gcd(H_A,H_B,H_C))
=min_X(d-v_p(q_X))=d-v_p(Q),
]
because the (q)-atoms are pairwise coprime. This proves (2)–(4). (square)

## 4. E1 interpretation

The six-triangle prime allocation now has three distinct layers:

- (q_Bq_C) is the E1 common-content channel (\gcd(S,abmn)) from the parameter-product gcd theorem.
- (q_A) is the E1-exclusive signed channel, appearing in (\gcd(S,U_1U_2)=gq_A).
- (T=D/(q_Aq_Bq_C)) is the residual body content. Its primes are exactly those body-diagonal primes that survive in all three primitive body hypotenuses.

M-119 identifies the geometric meaning of the residual layer: it is the triple-overlap of the three body Gaussian representations, while every diagonal prime is absent from the matching-hypotenuse network. This is a compatibility dictionary, not a proof that (T) is square, not a proof of E1, and not a contradiction.

## 5. Prior-art boundary

Targeted searches were made for the exact two-versus-three occupancy statement, the isolation of body-diagonal primes from all three primitive matching hypotenuses, and the identification of the three-way body-hypotenuse overlap with (T). The inspected literature includes Korec's body-diagonal restrictions, the 2026 AMRAL common-hypotenuse and Gaussian search programme, Peschmann's master-tuple/E1 work, and the Gaussian Pythagorean-triple group literature of Wongpradit–Sangwisut. These sources establish important component frameworks and restrictions, but the exact six-primitive-hypotenuse incidence theorem above was not located in the targeted search. This is a provisional synthesis-level novelty assessment, not a claim of absolute priority. The theorem is a strict corollary of the repository's M-116/M-117/M-83 results; its contribution is to state their combined prime occupancy and E1-layer interpretation in one exact theorem.

Relevant sources:
- Korec (1992), *Lower bounds for perfect rational cuboids*: https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- AMRAL (2026), common-hypotenuse/body-diagonal programme: https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/
- Peschmann (2026), *Exponent-one blockers and a Mordell-Weil construction of Euler bricks*: https://arxiv.org/abs/2605.00573
- Wongpradit–Sangwisut (2023), *The group of primitive Pythagorean triples over Gaussian integers*: https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/

## 6. Dependencies and limitations

- M-83: weighted valuation-star theorem and (gcd(N,Z)=1).
- M-116: matching-hypotenuse square product and matching/body coprimality.
- M-117: body Gaussian activation dictionary and gcd lattice.
- M-118: six-hypotenuse squareclass identity.
- E1 parameter-product gcd theorem: common (q_Bq_C) and exclusive (q_A) channels.

No claim is made that (T) is a square or nonsquare. No perfect-cuboid nonexistence result follows.
