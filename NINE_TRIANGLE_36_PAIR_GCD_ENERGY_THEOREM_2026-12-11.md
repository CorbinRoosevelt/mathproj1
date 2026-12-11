# Nine-triangle 36-pair gcd-energy theorem

**Date:** 2026-12-11  
**Claim:** M-125  
**Status:** exact hand-proved aggregate identity for every hypothetical primitive perfect cuboid with integral body diagonal. This is a cross-network synthesis theorem, not a nonexistence result.

## 1. The nine primitive hypotenuses

Let (A,B,C) be the primitive edges, (E,F,G) the face diagonals, and (D) the integral body diagonal:
[
E^2=A^2+B^2,quad F^2=A^2+C^2,quad G^2=B^2+C^2,quad
D^2=A^2+B^2+C^2.
]
Use the six pairwise-coprime physical atoms
[
u=gcd(A,C),quad v=gcd(A,B),quad e=gcd(B,C),
]
[
q_A=gcd(A,G),quad q_B=gcd(B,F),quad q_C=gcd(C,E),
qquad Q=q_Aq_Bq_C.
]
Put
[
x_E=rac{E}{vq_C},qquad x_F=rac{F}{uq_B},qquad
x_G=rac{G}{eq_A},qquad Z=x_Ex_Fx_G,qquad T=rac DQ.
]
The nine primitive Pythagorean hypotenuses are
[
F_A=q_Ax_G,quad F_B=q_Bx_F,quad F_C=q_Cx_E,
]
[
H_A=rac D{q_A},quad H_B=rac D{q_B},quad H_C=rac D{q_C},
]
[
h_A=x_Ex_F,quad h_B=x_Ex_G,quad h_C=x_Fx_G.
]
Here (F_X) are the face-triangle hypotenuses, (H_X) the body-triangle hypotenuses, and (h_X) the matching-derived hypotenuses. The established M-116–M-124 identities give
[
Qmid D,quad gcd(D,Z)=1,quad gcd(x_E,x_F,x_G)=1.
]
Define
[
r_{EF}=gcd(x_E,x_F),quad r_{EG}=gcd(x_E,x_G),quad
r_{FG}=gcd(x_F,x_G),quad
R=r_{EF}r_{EG}r_{FG},
]
and
[
Delta=gcd(Q,T).
]
M-124 gives (R=gcd(h_A,h_B,h_C)), with the three (r)-factors pairwise coprime. In particular (Rmid Z), so
[
gcd(R,Delta)=1.
]

## 2. Theorem (M-125): product of all 36 pairwise gcds

Let (mathcal H_9) be the above nine-element multiset, and define its pairwise gcd energy by
[
mathfrak G_9=prod_{{X,Y}subsetmathcal H_9, X
e Y}gcd(X,Y),
]
where the product is over all 36 unordered pairs of distinct positions in the nine-element list. Then
[
oxed{mathfrak G_9=(DZ)^3R^4Delta
=(DZ)^3gcd(h_A,h_B,h_C)^4gcd(Q,T).}
	ag{1}
]
Equivalently, since M-121 gives (prod_{Xinmathcal H_9}X=(DZ)^3),
[
oxed{
rac{displaystyleprod_{{X,Y}subsetmathcal H_9, X
e Y}gcd(X,Y)}
{displaystyleprod_{Xinmathcal H_9}X}
=R^4Delta,
qquad gcd(R,Delta)=1.
}
	ag{2}
]
Thus the normalized product of all pairwise overlaps splits into two arithmetically disjoint components:
- a fourth power (R^4), recording the common content of the three matching-derived hypotenuses;
- the residual face/body diagonal overlap (Delta=gcd(Q,T)), recording the diagonal entries of the M-123 face/body gcd matrix.

In particular,
[
oxed{
operatorname{sf}!left(rac{mathfrak G_9}{(DZ)^3}ight)
=operatorname{sf}(gcd(Q,T)).
}
	ag{3}
]
The squarefree part of the normalized 36-pair gcd energy is therefore exactly the squarefree part of the overlap between the diagonal-atom product and the residual common body-hypotenuse content.

## 3. Proof

Partition the 36 unordered pairs into the three within-network blocks and the three cross-network blocks.

### 3.1 Within the face block

Because the (q)-atoms are pairwise coprime and each is coprime to (Z),
[
gcd(F_A,F_B)=r_{FG},quad
gcd(F_A,F_C)=r_{EG},quad
gcd(F_B,F_C)=r_{EF}.
]
Hence
[
prod_{X<Y}gcd(F_X,F_Y)=R.
	ag{4}
]

### 3.2 Within the matching block

Using (h_A=x_Ex_F), (h_B=x_Ex_G), (h_C=x_Fx_G),
[
gcd(h_A,h_B)=x_Er_{FG},quad
gcd(h_A,h_C)=x_Fr_{EG},quad
gcd(h_B,h_C)=x_Gr_{EF}.
]
Multiplying gives
[
prod_{X<Y}gcd(h_X,h_Y)=ZR.
	ag{5}
]

### 3.3 Within the body block

Since (q_A,q_B,q_C) are pairwise coprime divisors of (D),
[
gcd(H_A,H_B)=rac D{q_Aq_B},quad
gcd(H_A,H_C)=rac D{q_Aq_C},quad
gcd(H_B,H_C)=rac D{q_Bq_C}.
]
Therefore
[
prod_{X<Y}gcd(H_X,H_Y)=rac{D^3}{Q^2}.
	ag{6}
]

### 3.4 Across the three networks

The M-123 face/body matrix has product of all nine entries
[
prod_{X,Y}gcd(F_X,H_Y)=Q^2gcd(Q,T)=Q^2Delta.
	ag{7}
]
The M-124 matching/face matrix has product of all nine entries
[
prod_{X,Y}gcd(h_X,F_Y)=(ZR)^2.
	ag{8}
]
Finally, every matching hypotenuse divides (Z), every body hypotenuse divides (D), and (gcd(D,Z)=1). Thus
[
gcd(h_X,H_Y)=1quad	ext{for all }X,Y,
]
so the matching/body cross-block contributes 1.

The six blocks in (4)–(8), together with the unit matching/body block, account for all
[
3+3+3+9+9+9=36
]
unordered pairs. Multiplying their contributions yields
[
egin{aligned}
mathfrak G_9
&=Rcdot(ZR)cdotrac{D^3}{Q^2}
  cdot(Q^2Delta)cdot(ZR)^2cdot1\
&=D^3Z^3R^4Delta\
&=(DZ)^3R^4Delta.
end{aligned}
]
This proves (1). Dividing by M-121's nine-hypotenuse product ((DZ)^3) gives (2). Since (R^4) is a square, taking squarefree kernels gives (3). Finally, (Rmid Z), (Deltamid D), and (gcd(D,Z)=1), so (gcd(R,Delta)=1). (square)

## 4. Primewise form

The identity gives a compact local description of the pairwise gcd energy.

- If (pmid Z), put (z=v_p(Z)) and (r=v_p(R)). Then
  [
  v_p(mathfrak G_9)=3z+4r.
  ]
  Since (gcd(x_E,x_F,x_G)=1), at most two of the three (x)-coordinates are divisible by (p). If it divides exactly two, (r) is the minimum of their two valuations; if it divides only one, (r=0).
- If (pmid D), put (d=v_p(D)). Then
  [
  v_p(mathfrak G_9)=3d+v_p(Delta).
  ]
  For singleton-(D) support, (p
mid Q) and (v_p(Delta)=0). For diagonal support (XD), put (x=v_p(X)). The endpoint valuations are unequal, (v_p(q_X)=min(x,d)), and
  [
  v_p(Delta)=
  egin{cases}
  0,&x>d,\
  min(x,d-x),&d>x.
  end{cases}
  ]
  Thus the extra exponent beyond (3d) occurs exactly when (D) is the valuation-leading endpoint, and its size is the overlap of the absorbed face exponent with the residual own-body exponent.
- If (p
mid DZ), then (p
midmathfrak G_9).

The two prime regimes are disjoint because (gcd(D,Z)=1).

## 5. Why this is more than the nine-hypotenuse cube law

M-121 controls the product of the nine hypotenuses. M-123 and M-124 control the two nontrivial cross-network gcd matrices, while the matching/body matrix is all ones. M-125 combines these with the three *within-network* gcd products and evaluates the product over every unordered pair, not merely the nine cross-network entries.

The result separates two different kinds of repeated prime content:
1. (R), which is the three-way common divisor of the matching-derived hypotenuses and belongs to the (Z)-side, hence is coprime to the body diagonal;
2. (Delta), which is the diagonal self-overlap of the face/body matrix and belongs to the (D)-side.

This gives a single invariant that simultaneously records all 36 pairwise intersections among the nine primitive Pythagorean hypotenuses. It does not assert that (R=1) or (Delta=1), force (T) to be a square, prove E1, or rule out a perfect cuboid.

## 6. Prior-art boundary

The targeted literature check covered:
- van Luijk, *On Perfect Cuboids* (2000 thesis), which develops the perfect-cuboid surface and surveys classical arithmetic/parametrization work;
- Sharipov, *Perfect Cuboids and Multisymmetric Polynomials*, arXiv:1205.3135, which treats the (S_3)-symmetric seven-length equations and their multisymmetric factorization;
- Roberts, *Some constraints on the existence of a perfect cuboid* (2010), which proves modular edge-divisibility and body-diagonal prime restrictions;
- the AMRAL 2026 common-hypotenuse/body-diagonal and bounded-search programme;
- the repository's prior-art reviews for the Gaussian, matching, and E1 components.

These sources contain the standard seven lengths, the three body-diagonal triangles, Gaussian/common-hypotenuse methods, and prime restrictions. I did not locate the nine-triangle 36-pair gcd-energy product (1), its normalized factorization (2), or the squarefree-kernel identity (3) in the inspected material. The candidate novelty is specifically the exact aggregate over all 36 pairs, not the component Pythagorean, Gaussian, or gcd lemmas. This is a **provisional candidate-new synthesis relative to the inspected corpus**, not an absolute priority claim; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

Primary sources inspected:
- van Luijk, *On Perfect Cuboids* (2000): https://www.researchgate.net/publication/2365677_On_Perfect_Cuboids
- Sharipov, *Perfect Cuboids and Multisymmetric Polynomials* (2012): https://arxiv.org/abs/1205.3135
- Roberts, *Some constraints on the existence of a perfect cuboid* (2010): https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- AMRAL, *No perfect cuboid with body diagonal below 10^12* (2026): https://amral.evemisslab.com/en/perfect-cuboid/papers/search-to-1e12/

## 7. Dependencies and scope

- M-116: THREE_MATCHING_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-10.md.
- M-117: FOUR_STAR_GAUSSIAN_ACTIVATION_THEOREM_2026-12-10.md.
- M-121: NINE_TRIANGLE_CUBIC_HYPOTENUSE_LAW_2026-12-11.md.
- M-123: NINE_FACE_BODY_HYPOTENUSE_GCD_MATRIX_2026-12-11.md.
- M-124: MATCHING_FACE_HYPOTENUSE_GCD_MATRIX_2026-12-11.md.

The theorem is conditional only on a hypothetical primitive perfect cuboid with integral body diagonal. It does not require E1, a Kummer-rank assumption, or a computational search. It is an exact structural identity, not a nonexistence result.

\square
