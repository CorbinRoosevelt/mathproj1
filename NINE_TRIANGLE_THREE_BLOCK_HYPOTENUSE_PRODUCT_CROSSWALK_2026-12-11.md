# Nine-triangle three-block hypotenuse product crosswalk

**Date:** 2026-12-11  
**Type:** cross-era scan result; exact hand proof from M-116, M-117, and M-139.  
**Status:** a genuine missing bookkeeping identity, but not a new independent obstruction or M-theorem.

## 1. Question found by scanning beyond the late M-series

The main branch has three distinct triples among its nine primitive Pythagorean hypotenuses:

- the three matching-derived hypotenuses (h_A,h_B,h_C) (M-116);
- the three body hypotenuses (H_A,H_B,H_C) (M-117);
- the three face hypotenuses (F_A,F_B,F_C) (defined in M-139).

M-116 gives a square for the matching block, M-117 gives the body-block product (D^2T), and M-139 gives the product of all nine hypotenuses as the cube ((DZ)^3). The repository had used these results in several pairwise crosswalks, but its main theorem summaries did not isolate the complementary face-block product.

**Question.** Do the three block laws determine the product of the three primitive face hypotenuses exactly, and does this expose a third factor in the nine-hypotenuse network that is not visible from either the matching or body block alone?

## 2. Answer: yes, with an exact formula

Use the common notation
[
Q=q_Aq_Bq_C,qquad T=D/Q,
]
[
x_E=E/(vq_C),quad x_F=F/(uq_B),quad x_G=G/(eq_A),
qquad Z=x_Ex_Fx_G.
]
The nine primitive hypotenuses in M-139 are
[
egin{array}{lll}
F_A=G/e=q_Ax_G,&F_B=F/u=q_Bx_F,&F_C=E/v=q_Cx_E,\
H_A=D/q_A,&H_B=D/q_B,&H_C=D/q_C,\
h_A=x_Ex_F,&h_B=x_Ex_G,&h_C=x_Fx_G.
end{array}
]

The three block products are
[
oxed{F_AF_BF_C=QZ,}
	ag{1}
]
[
oxed{H_AH_BH_C=D^2T,}
	ag{2}
]
[
oxed{h_Ah_Bh_C=Z^2.}
	ag{3}
]
In particular, the face-block product is not generally a square: its squareclass is
[
oxed{operatorname{sf}(F_AF_BF_C)=operatorname{sf}(QZ).}
	ag{4}
]
Also (gcd(Q,Z)=1), since (Qmid D) and M-116 proves (gcd(D,Z)=1).

### Proof

Equation (1) follows immediately from the explicit face-hypotenuse factorization:
[
F_AF_BF_C=(q_Ax_G)(q_Bx_F)(q_Cx_E)=QZ.
]
For a second derivation that makes the three-block pattern visible, multiply the nine entries:
[
(F_AF_BF_C)(H_AH_BH_C)(h_Ah_Bh_C)=(DZ)^3
]
by M-139. Substitute (2) and (3), which are M-117 and M-116:
[
(F_AF_BF_C)(D^2T)(Z^2)=D^3Z^3.
]
Cancellation gives
[
F_AF_BF_C=rac{DZ}{T}=QZ,
]
because (D=QT). The two derivations agree, so the formula is not an inference from an unverified product rearrangement. (square)

## 3. The resulting three-block factorization

The nine-hypotenuse product is now resolved block by block:
[
oxed{
left(prod_{	ext{face}}F_Xight)
left(prod_{	ext{body}}H_Xight)
left(prod_{	ext{matching}}h_Xight)
=(QZ)(D^2T)(Z^2)
=(DZ)^3.
}
]
The roles are distinct:

| Block | Product | Squareclass |
|---|---:|---:|
| Face | (QZ) | ([QZ]) |
| Body | (D^2T) | ([T]) |
| Matching | (Z^2) | trivial |

Since (gcd(Q,Z)=1), the face block separates into two disjoint prime sources: the physical diagonal atoms (Q), and the matching square-root content (Z). The body block carries the (D)-side scale and the residual common content (T). The matching block contributes no squareclass at all.

Primewise, for every odd prime (p),
[
v_p(F_AF_BF_C)=v_p(Q)+v_p(Z),
]
[
v_p(H_AH_BH_C)=2v_p(D)+v_p(T),
qquad
v_p(h_Ah_Bh_C)=2v_p(Z).
]
Thus the parity in the face block is the disjoint sum of the (Q)- and (Z)-parities; it is not a new free parity coordinate. In the nine-entry occupancy classification of M-139, the face block is exactly the interface through which a (D)-supported prime enters the face family, or a (Z)-supported prime enters the face family.

## 4. Why this was easy to miss, and what it does not prove

The earlier results emphasized different pairs:
- M-116 isolates the matching block and its square root (Z);
- M-117 isolates the body block and its common gcd (T);
- M-118 combines those six hypotenuses and obtains squareclass ([T]);
- M-139 completes the nine-entry occupancy law and cube product.

The face block is the remaining complementary triple. Its product (QZ) is already latent in M-139's definitions and follows from the same block factorization, but it was not isolated as the third row of a single three-block table in the crosswalks inspected.

This is a **real pattern**, not a false identity. The novelty signal is organizational and cross-theorem: the nine-hypotenuse cube law has a canonical three-block factorization with three different arithmetic roles. It is **not** a new independent theorem, since (1) is immediate from the definitions and also follows by dividing M-139 by M-116/M-117. It gives no new obstruction, does not force (QZ) to be a square, and does not prove E1 or perfect-cuboid nonexistence.

## 5. Literature check

A targeted search used the exact normalized face-hypotenuse product, the six-atom normalizers, and the nine-hypotenuse product/cube formulation. The inspected literature establishes the underlying cuboid Pythagorean triangles, Gaussian parametrizations, and common-body-diagonal prime restrictions, but I did not locate this three-block product identity or its (QZ) factorization in the inspected sources.

Relevant sources:
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Korec, *Lower bounds for perfect rational cuboids* (1992): https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Plick, *A New Constraint on Perfect Cuboids* (2017): https://math.colgate.edu/~integers/r3/r3.pdf
- AMRAL, *Which body diagonals a perfect cuboid can have* (2026): https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/
- AMRAL, *No perfect cuboid with body diagonal below (10^{12})* (2026): https://amral.evemisslab.com/en/perfect-cuboid/papers/search-to-1e12/

The searches found no exact match, but this is a **targeted negative search**, not an exhaustive priority determination. The identity is elementary once M-116, M-117, and M-139 are in place; no claim of a standalone breakthrough or absolute novelty is made.

## 6. Dependencies and status

- M-116: matching-hypotenuse square-product theorem.
- M-117: body-hypotenuse gcd lattice and product (D^2T).
- M-139: nine-hypotenuse valuation trichotomy and cube-LCM law.
- M-118: six-hypotenuse squareclass cross-network theorem.

**Disposition:** record as a crosswalk/coverage completion, not a new M-number. The exact hand proof is complete. No computational or Lean verification is claimed.
