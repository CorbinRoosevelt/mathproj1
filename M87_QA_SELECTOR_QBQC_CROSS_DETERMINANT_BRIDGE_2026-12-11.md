# M-87 two-factor selector and the q_B/q_C cross-determinant bridge

**Date:** 2026-12-11  
**Type:** exact cross-theorem divisibility consequence.  
**Status:** proved from the M-87 global selector and the six cuboid equations. It relates the q_A twist selectors to a q_Bq_C-normalized determinant, but does not force either selector to be trivial and gives no E1/nonexistence result. No new M-number is assigned.

## 1. Setup

Let (A,B,C) be the edges, (E,F,G) the face diagonals, and (D) the integral body diagonal of a hypothetical primitive perfect cuboid:
[
E^2=A^2+B^2,quad F^2=A^2+C^2,quad
G^2=B^2+C^2,quad D^2=A^2+B^2+C^2.
]
Use the physical diagonal atoms
[
q_A=gcd(A,G),quad q_B=gcd(B,F),quad q_C=gcd(C,E),
]
which are pairwise coprime and divide (D).

Recall the M-87 global selector construction:
[
N_1=ED,quad M_1=EG+AC,qquad
N_2=FD,quad M_2=FG+AB,
]
[
g_1=gcd(N_1,M_1),quad g_2=gcd(N_2,M_2),
]
[
X_j=(N_j-M_j)/g_j,qquad Y_j=(N_j+M_j)/g_j,
]
[
C_+=gcd(X_1,X_2),qquad C_-=gcd(Y_1,Y_2).
]
For odd primes in M-87's q_A/Kummer-T scope, (	au_p=+1) exactly on (C_+), and (	au_p=-1) exactly on (C_-); also (gcd(C_+,C_-)mid2).

Write (C_+^{m odd}) and (C_-^{m odd}) for the odd parts. They are coprime.

## 2. The cross-determinant identity

**Theorem.** Put
[
k_1=g_1/q_C,qquad k_2=g_2/q_B,qquad
Delta=rac{EB-CF}{q_Bq_C}.
]
Then (k_1,k_2,Delta) are integers, and
[
oxed{
X_1Y_2-X_2Y_1=rac{2AD,Delta}{k_1k_2}.
}
	ag{1}
]
Consequently,
[
oxed{
C_+^{m odd}C_-^{m odd}
 midX_1Y_2-X_2Y_1
=rac{2AD,Delta}{k_1k_2}.
}
	ag{2}
]

Thus the odd support of the two M-87 twist selectors is constrained by a single global cross-determinant in which the q_B and q_C factors have been removed explicitly.

### Proof

First, (q_Cmid g_1): it divides (N_1=ED), and it divides both summands of (M_1=EG+AC). Likewise (q_Bmid g_2), since it divides (N_2=FD) and both summands of (M_2=FG+AB). Hence (k_1,k_2) are integers.

Also (q_Bq_Cmid EB-CF). Indeed, (q_B) divides (B,F), while (q_C) divides (E,C), and the two atoms are coprime. Thus (Deltainmathbb Z).

Direct expansion gives
[
egin{aligned}
N_1M_2-N_2M_1
&=ED(FG+AB)-FD(EG+AC)\
&=AD(EB-CF).
end{aligned}
]
Therefore
[
egin{aligned}
X_1Y_2-X_2Y_1
&=rac{(N_1-M_1)(N_2+M_2)
 -(N_2-M_2)(N_1+M_1)}{g_1g_2}\
&=rac{2(N_1M_2-N_2M_1)}{g_1g_2}\
&=rac{2AD(q_Bq_CDelta)}
 {(q_Ck_1)(q_Bk_2)}
=rac{2ADDelta}{k_1k_2}.
end{aligned}
]
This proves (1).

For (2), (C_+^{m odd}) divides both (X_1,X_2), and (C_-^{m odd}) divides both (Y_1,Y_2). The two odd parts are coprime, so their product divides each of (X_1Y_2) and (X_2Y_1), hence divides their difference. (square)

## 3. What the bridge does and does not say

The q_B/q_C composition selectors from M-53 are not identified with the M-87 sign (	au_p). The new identity is more limited and precise:

- (q_C) is forced into the global gcd (g_1), and (q_B) into (g_2).
- The same product (q_Bq_C) divides the cross-difference (EB-CF).
- These factors cancel in the determinant of the normalized M-87 sum/difference coordinates, leaving the normalized determinant (Delta) in (1).
- The two twist-selector odd parts jointly divide that determinant.

This is a genuine bridge between the q_A twist channel and the q_B/q_C physical atoms, but it is not a sign-identification theorem. In particular, it does not show that (C_+=1) or (C_-=1), nor that either selector is supported only on one of the q_B/q_C composition channels. The factors (k_1,k_2) and the residual determinant (Delta) can carry nontrivial arithmetic information.

The six cuboid equations also give
[
(EB-CF)(EB+CF)=D^2(B^2-C^2),
]
because (E^2B^2-F^2C^2=(B^2-C^2)(A^2+B^2+C^2)). This records the conjugate determinant partner, but it does not by itself force either sign selector to vanish.

## 4. Literature boundary

The inspected literature includes Colman's Gaussian-integer treatment of perfect cuboids, Wongpradit–Sangwisut's Gaussian-integer structure for primitive Pythagorean triples, and the recent AMRAL common-hypotenuse/body-diagonal programme. These sources provide the cuboid equations, Gaussian factorization, and common-hypotenuse setting. The targeted searches did not locate the specific normalized cross-determinant identity (1) or its use to constrain the two M-87 selector supports. This is a candidate-new cross-theorem consequence relative to the inspected sources, not an absolute priority claim.

References:
- W. J. A. Colman, *A Perfect Cuboid in Gaussian Integers* (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Wongpradit–Sangwisut, *The group of primitive Pythagorean triples over Gaussian integers* (2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/
- AMRAL, *Which body diagonals a perfect cuboid can have* (2026): https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

## 5. Open continuation

The sharp remaining question is whether the global perfect-cuboid equations impose extra restrictions on
[
(k_1,k_2,Delta)
]
that force one of the two odd selector supports to be empty, or whether both signs can occur on distinct q_A primes in a single hypothetical cuboid. The determinant identity alone does not decide this.
