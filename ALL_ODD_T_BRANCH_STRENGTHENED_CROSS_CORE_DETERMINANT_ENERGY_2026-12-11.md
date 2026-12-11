# All-odd T-branch strengthened dual cross-core determinant energy

**Date:** 2026-12-11  
**Claim:** M-132  
**Status:** exact hand-proved theorem for a hypothetical primitive perfect cuboid in the all-odd rank-two Kummer-\(T\) branch. This sharpens M-130 by using the pairwise coprimality of the four nonunit residual coordinates. It is not a nonexistence theorem.

## 1. Setup

Use the notation of M-127–M-131:
\[
Q=q_Aq_Bq_C,\quad T=D/Q,\quad
\Delta_X=\gcd(q_X,T),\quad
\Delta=\Delta_A\Delta_B\Delta_C,
\]
\[
\lambda_X=q_X/\Delta_X,\qquad
x_E=\frac{E}{vq_C},\quad x_F=\frac{F}{uq_B},\quad x_G=\frac{G}{eq_A},
\]
\[
r_{EF}=\gcd(x_E,x_F),\quad r_{EG}=\gcd(x_E,x_G),\quad
r_{FG}=\gcd(x_F,x_G),\quad R=r_{EF}r_{EG}r_{FG},
\]
\[
\epsilon_E=\frac{x_E}{r_{EF}r_{EG}},\quad
\epsilon_F=\frac{x_F}{r_{EF}r_{FG}},\quad
\epsilon_G=\frac{x_G}{r_{EG}r_{FG}}.
\]
Let
\[
\Phi(r,s,t)=1-rs-rt-st+2rst.
\]
The two cross-network determinant identities are
\[
\det C_{FB}=\Delta\Phi(\lambda_A,\lambda_B,\lambda_C),
\qquad
\det C_{MF}=R^2\Phi(\epsilon_E,\epsilon_F,\epsilon_G).
\tag{1}
\]

Assume the all-odd rank-two Kummer-\(T\) branch. M-131 gives
\[
\gcd(q_Bq_C,T)=1,\qquad
\Delta_B=\Delta_C=1,\qquad
\lambda_B=q_B,\quad\lambda_C=q_C.
\tag{2}
\]
In particular,
\[
\Delta=\Delta_A.
\tag{3}
\]
Assume also
\[
q_B>1,\qquad q_C>1.
\tag{4}
\]
Then \(C_{FB}\) is automatically nonsingular, since at most one of the pairwise-coprime coordinates \(\lambda_A,q_B,q_C\) can equal \(1\).

The six residual coordinates
\[
\lambda_A,\lambda_B,\lambda_C,\epsilon_E,\epsilon_F,\epsilon_G
\]
are pairwise coprime as one six-element family: pairwise coprimality within each triple is M-127, and across triples follows from \(\lambda_X\mid D\), \(\epsilon_Y\mid Z=x_Ex_Fx_G\), and \(\gcd(D,Z)=1\). Every prime divisor of every residual coordinate is \(1\bmod4\). Thus every residual coordinate is \(1\bmod4\), and none is divisible by \(3\).

## 2. Theorem (M-132)

Under (2)–(4), exactly one of the following holds:

1. \(C_{MF}\) is singular, equivalently at least two of \(\epsilon_E,\epsilon_F,\epsilon_G\) equal \(1\); or
2. \(C_{MF}\) is nonsingular and
\[
\boxed{
\det C_{FB}\det C_{MF}\ge
\begin{cases}
21504\,\Delta_A R^2,&\lambda_A=1,\\[2mm]
88320\,\Delta_A R^2,&\lambda_A>1.
\end{cases}}
\tag{5}
\]

In particular, whenever both cross-network matrices are nonsingular in this branch,
\[
\boxed{\det C_{FB}\det C_{MF}\ge21504\,\Delta_A R^2.}
\tag{6}
\]
The constant \(21504\) improves the \(18432\) supplied by direct substitution of \(J=1\) into M-130.

The constant (21504) is sharp for the four-coordinate pairwise-coprime progression minimization in Case A: the indices (1,3,4,7) attain it. The (88320) bound in the no-unit face/body case uses the stronger fact that every prime divisor of every residual coordinate is congruent to 1 modulo 4, so the smallest eligible pair and triple are (5,13) and (5,13,17), not (5,9) and (5,9,13). No claim is made that any abstract extremal coordinate pattern is realized by a perfect cuboid.

## 3. Proof

Suppose \(C_{MF}\) is nonsingular. Then each residual triple has at most one coordinate equal to \(1\).

### Case A: \(\lambda_A=1\)

By (2), the face/body residual triple is
\[
(1,q_B,q_C),
\]
with \(q_B,q_C>1\). It has exactly one unit coordinate. If the matching/face triple has no unit coordinate, the prime-factor restriction sharpens the separate M-127 bounds. The two nonunit face/body coordinates are pairwise coprime and have all prime factors congruent to 1 modulo 4, so they are at least (5,13), giving \(\Phi(1,q_B,q_C)\ge48\). The three matching/face coordinates are pairwise coprime, have all prime factors congruent to 1 modulo 4, and exceed (1), so in increasing order they are at least (5,13,17). Monotonicity of \(\Phi\) gives \(\Phi(\epsilon_E,\epsilon_F,\epsilon_G)\ge\Phi(5,13,17)=1840\). Their product is therefore at least \(48\cdot1840=88320\).

It remains to consider the case where the matching/face triple also has exactly one unit coordinate. The four nonunit residual coordinates across the two triples are pairwise coprime and all are \(1\bmod4\), so they have the form
\[
1+4n_1,\quad1+4n_2,\quad1+4n_3,\quad1+4n_4,
\]
where the \(n_i\) are distinct positive integers and the four displayed integers are pairwise coprime.

None of these four integers is divisible by \(3\). Since
\[
1+4n\equiv1+n\pmod3,
\]
each index satisfies \(n\not\equiv2\pmod3\). The smallest possible four distinct positive indices subject only to this congruence restriction are
\[
1,\ 3,\ 4,\ 6,
\]
whose product is \(72\). But that four-set would give the four residual coordinates
\[
5,\ 13,\ 17,\ 25,
\]
which are not pairwise coprime because \(\gcd(5,25)=5\). Any other four-element set of allowed indices has product at least
\[
1\cdot3\cdot4\cdot7=84:
\]
indeed, replacing at least one member of the first four allowed indices by a larger allowed index gives a product no smaller than replacing \(6\) by \(7\).

For a triple \((1,1+4a,1+4b)\), direct substitution gives
\[
\Phi(1,1+4a,1+4b)=16ab.
\]
Therefore, in the present two-one-coordinate case,
\[
\Phi_{FB}\Phi_{MF}
=256n_1n_2n_3n_4
\ge256\cdot84
=21504.
\tag{7}
\]
Multiplying by \(\Delta R^2=\Delta_A R^2\) in (1) proves the first line of (5).

The abstract lower bound \(84\) is attained by the indices \(1,3,4,7\), giving the pairwise-coprime values \(5,13,17,29\). This establishes sharpness of the four-index arithmetic minimization, not cuboid realizability.

### Case B: \(\lambda_A>1\)

Now all three face/body residual coordinates \(\lambda_A,q_B,q_C\) exceed \(1\). They are pairwise coprime and all their prime factors are congruent to 1 modulo 4, so in increasing order they are at least (5,13,17). Monotonicity gives
\[
\Phi(\lambda_A,q_B,q_C)\ge\Phi(5,13,17)=1840.
\]
If the nonsingular matching/face triple has one unit coordinate, its other two coordinates are pairwise coprime with all prime factors congruent to 1 modulo 4, hence at least (5,13), giving \(\Phi_{MF}\ge48\). If it has no unit coordinate, the same three-coordinate argument gives \(\Phi_{MF}\ge1840\), which is stronger. Therefore
\[
\Phi_{FB}\Phi_{MF}\ge1840\cdot48=88320.
\]
Multiplication by \(\Delta R^2=\Delta_A R^2\) proves the second line of (5).

This completes the proof. \(\square\)

## 4. Relation to M-130

M-130 already proves the general joint bound
\[
\Phi_{FB}\Phi_{MF}\ge18432J^4
\quad\text{when }J\equiv1\pmod3.
\]
M-131 forces \(J=1\) throughout the all-odd rank-two \(T\)-branch. M-132 then uses additional information not used in M-130's four-index minimization: the four nonunit residual coordinates in the one-unit/one-unit case are pairwise coprime. The only four smallest admissible indices with product below \(84\) are \(1,3,4,6\), but their corresponding coordinates share the prime \(5\). This excludes the M-130 formal minimum \(72\) and raises the normalized determinant-product lower bound from \(18432\) to \(21504\).

If \(\lambda_A>1\), the face/body triple has no unit coordinate at all. Its prime-factor restriction gives the lower bound \(1840\), and a nonsingular matching/face triple has cubic at least \(48\), yielding \(88320\).

## 5. What this does and does not establish

- In the all-odd rank-two \(T\)-branch, \(q_B,q_C>1\) forces the face/body matrix to have full rank.
- If the matching/face matrix also has full rank, the product of the two integer determinants has the explicit lower bound (5).
- If the matching/face matrix is singular, at least two of \(\epsilon_E,\epsilon_F,\epsilon_G\) equal \(1\); this is now the only remaining determinant-degeneracy possibility when \(q_B,q_C>1\).
- The theorem does not prove that this matching/face singular case is impossible.
- It does not eliminate the all-odd \(T\)-branch, prove E1, force \(T\) to be a square, or prove perfect-cuboid nonexistence.

## 6. Literature boundary

The perfect-cuboid literature reviewed for M-127–M-130 covers the classical common-hypotenuse, Gaussian-integer, and cuboid-parametrization ingredients. The present sharpening is a small but exact refinement of the M-130 progression argument: it uses pairwise coprimality to exclude the only four-index configuration attaining the earlier formal minimum. Targeted searches for the exact determinant product, the constant \(21504\), and the pairwise-coprime four-coordinate progression refinement did not locate this statement in the inspected literature. The generic determinant cubic, Smith forms, and prime-factor restriction for primitive Pythagorean hypotenuses are not claimed as new.

Relevant background sources include:
- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks*: https://arxiv.org/abs/2605.00573
- Korec, *Lower bounds for perfect rational cuboids* (1992): https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Wongpradit–Sangwisut, *The group of primitive Pythagorean triples over Gaussian integers* (2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/

This is a **candidate novel branch-specific sharpening**, not an absolute priority certification. It is a theorem conditional on the stated cuboid branch and nonsingularity assumptions, not a solution of the perfect-cuboid problem.

## 7. Dependencies

- M-116: \(\gcd(D,Z)=1\) and the matching-hypotenuse product structure.
- M-123/M-124: the exact face/body and matching/face gcd matrices.
- M-126/M-127: determinant cubics, residual-coordinate coprimality, \(1\bmod4\) restrictions, and determinant gaps.
- M-128/M-130: the six-coordinate cross-network coprimality and joint determinant-energy framework.
- M-131: \(\Delta_B=\Delta_C=1\), \(J=1\), and automatic nonsingularity of \(C_{FB}\) when \(q_B,q_C>1\).
