# Dual Smith cross-core determinant-energy theorem

**Date:** 2026-12-11  
**Claim:** M-130  
**Status:** exact hand-proved theorem for every hypothetical primitive perfect cuboid with integral body diagonal, conditional on both cross-network gcd matrices being nonsingular. It synthesizes M-123–M-129. It is not a nonexistence theorem.

## 1. Setup and inherited structure

Use the nine-triangle notation
\[
Q=q_Aq_Bq_C,\qquad T=D/Q,\qquad \Delta=\gcd(Q,T),
\]
\[
\Delta_X=\gcd(q_X,T),\qquad \lambda_X=q_X/\Delta_X,
\]
and
\[
x_E=E/(vq_C),\quad x_F=F/(uq_B),\quad x_G=G/(eq_A),
\]
\[
r_{EF}=\gcd(x_E,x_F),\quad r_{EG}=\gcd(x_E,x_G),\quad
r_{FG}=\gcd(x_F,x_G),\quad R=r_{EF}r_{EG}r_{FG}.
\]
Finally put
\[
\epsilon_E=x_E/(r_{EF}r_{EG}),\quad
\epsilon_F=x_F/(r_{EF}r_{FG}),\quad
\epsilon_G=x_G/(r_{EG}r_{FG}),
\]
\[
H=q_Bq_C,\quad
\delta_{FB}=\gcd(\lambda_A-1,\lambda_B-1,\lambda_C-1),
\]
\[
\delta_{MF}=\gcd(\epsilon_E-1,\epsilon_F-1,\epsilon_G-1),
\qquad J=\gcd(H,\delta_{FB},\delta_{MF}).
\]
Write
\[
\Phi(r,s,t)=1-rs-rt-st+2rst,
\]
\[
\Phi_{FB}=\Phi(\lambda_A,\lambda_B,\lambda_C),\qquad
\Phi_{MF}=\Phi(\epsilon_E,\epsilon_F,\epsilon_G).
\]

The M-126 determinant factorizations are
\[
\det C_{FB}=\Delta\Phi_{FB},\qquad
\det C_{MF}=R^2\Phi_{MF}.
\tag{1}
\]
M-128 gives \(J\mid\Delta\), and M-129 gives
\[
\lambda_A,\lambda_B,\lambda_C,\epsilon_E,\epsilon_F,\epsilon_G
\equiv1\pmod{4J}.
\tag{2}
\]

The six residual coordinates in (2) are in fact **pairwise coprime as one six-element family**, not merely pairwise coprime within each triple. The within-triple assertions are M-126/M-127. Across the two triples, every \(\lambda_X\mid q_X\mid D\), while every \(\epsilon_Y\mid x_Y\mid Z=x_Ex_Fx_G\), and M-116 gives \(\gcd(D,Z)=1\). Thus
\[
\gcd(\lambda_X,\epsilon_Y)=1
\quad\text{for all }X\in\{A,B,C\},\ Y\in\{E,F,G\}.
\tag{3}
\]

## 2. Theorem (M-130)

Assume both cross-network matrices \(C_{FB}\) and \(C_{MF}\) are nonsingular. Then
\[
\boxed{
\Phi_{FB}\Phi_{MF}\ge
\begin{cases}
6144J^4,&J\equiv0\pmod3,\\
18432J^4,&J\equiv1\pmod3,\\
46080J^4,&J\equiv2\pmod3.
\end{cases}}
\tag{4}
\]
Consequently,
\[
\boxed{
\det(C_{FB})\det(C_{MF})\ge
\begin{cases}
6144\,\Delta R^2J^4\ge6144\,R^2J^5,
  &J\equiv0\pmod3,\\
18432\,\Delta R^2J^4\ge18432\,R^2J^5,
  &J\equiv1\pmod3,\\
46080\,\Delta R^2J^4\ge46080\,R^2J^5,
  &J\equiv2\pmod3.
\end{cases}}
\tag{5}
\]
Equivalently, the product of the two cross-network matrix determinants has a resonance-controlled lower bound. The improvement over multiplying the separate M-129 bounds occurs in the potentially minimizing case where each residual triple has exactly one unit coordinate.

## 3. Proof

For positive integers \(r,s,t\), M-126 gives
\[
\Phi(r,s,t)=0
\quad\Longleftrightarrow\quad
\text{at least two of }r,s,t\text{ equal }1.
\]
Since both matrices are nonsingular, each residual triple has at most one coordinate equal to \(1\).

**Case I: each triple has exactly one coordinate equal to \(1\).**  
The two nonunit \(\lambda\)-coordinates and the two nonunit \(\epsilon\)-coordinates are four pairwise-coprime integers by (3). By (2), write them as
\[
1+4Jn_1,\quad1+4Jn_2,\quad1+4Jn_3,\quad1+4Jn_4,
\]
where the \(n_i\) are distinct positive integers. For a triple with coordinates \(1,1+4Ja,1+4Jb\),
\[
\Phi(1,1+4Ja,1+4Jb)=16J^2ab.
\]
It follows that
\[
\Phi_{FB}\Phi_{MF}=256J^4n_1n_2n_3n_4.
\tag{6}
\]

Each of the six residual coordinates has all its prime divisors congruent to \(1\pmod4\): every \(\lambda_X\) divides the corresponding primitive face hypotenuse, and every \(\epsilon_Y\) divides a primitive matching hypotenuse. In particular, none is divisible by \(3\). Therefore
\[
1+4Jn_i\not\equiv0\pmod3.
\]
Since \(4\equiv1\pmod3\), this excludes \(n_i\equiv2\pmod3\) when \(J\equiv1\pmod3\), and excludes \(n_i\equiv1\pmod3\) when \(J\equiv2\pmod3\). There is no restriction from \(3\) when \(J\equiv0\pmod3\).

The four \(n_i\) are distinct. Their smallest possible product under these respective exclusions is
\[
n_1n_2n_3n_4\ge
\begin{cases}
1\cdot2\cdot3\cdot4=24,&J\equiv0\pmod3,\\
1\cdot3\cdot4\cdot6=72,&J\equiv1\pmod3,\\
2\cdot3\cdot5\cdot6=180,&J\equiv2\pmod3.
\end{cases}
\]
Substitution in (6) gives the three bounds in (4).

**Case II: at least one residual triple has no coordinate equal to \(1\).**  
M-129 gives, for that triple,
\[
\Phi\ge768J^3+176J^2.
\]
The other nonsingular triple has \(\Phi\ge32J^2\): this is M-129's one-unit bound if it has a \(1\), and is weaker than its no-unit bound otherwise. Thus
\[
\Phi_{FB}\Phi_{MF}
\ge32J^2(768J^3+176J^2)
=24576J^5+5632J^4.
\]
It exceeds the relevant bound in every residue class: if \(J\equiv0\pmod3\), then \(J\ge3\) and \(24576J+5632>6144\); if \(J\equiv1\pmod3\), then \(J\ge1\) and \(24576J+5632>18432\); if \(J\equiv2\pmod3\), then \(J\ge5\) because \(J\) is odd, and \(24576J+5632>46080\). This completes the proof of (4).

Finally, multiply (4) by the positive scale factor \(\Delta R^2\) in (1). Since M-128 gives \(J\mid\Delta\), we have \(\Delta\ge J\), proving (5). \(\square\)

## 4. Why the cross-network coupling matters

M-129 gives the same individual lower alternatives for each determinant cubic: zero, at least \(32J^2\), or at least \(768J^3+176J^2\). Multiplying those bounds independently would permit the formal lower product \(1024J^4\) when both triples have exactly one unit coordinate.

That formal minimum cannot occur: equality in the individual \(32J^2\) bound forces the two nonunit coordinates in each triple to be \(1+4J\) and \(1+8J\). The two triples would then share nonunit residual coordinates, contradicting the cross-network coprimality (3). The four nonunit coordinates occupy four distinct progression indices. The primitive-hypotenuse condition says that none of the six residual coordinates has a prime factor congruent to \(3\pmod4\), in particular none is divisible by \(3\). Thus the index \(n\) of a nonunit coordinate \(1+4Jn\) cannot satisfy \(1+4Jn\equiv0\pmod3\). This excludes \(n\equiv2\pmod3\) for \(J\equiv1\pmod3\), and \(n\equiv1\pmod3\) for \(J\equiv2\pmod3\). The four smallest permitted distinct indices are respectively
\[
\{1,2,3,4\},\qquad \{1,3,4,6\},\qquad \{2,3,5,6\}
\]
for \(J\equiv0,1,2\pmod3\). Their products are \(24,72,180\), giving the three constants in (4).

Thus M-130 is not just the product of two separate determinant-gap statements: its improvement comes from the joint six-coordinate arithmetic, especially the coprimality between the face/body residual triple and the matching/face residual triple.

## 5. Scope and limitations

- The theorem is conditional on a hypothetical primitive perfect cuboid with integral body diagonal and on both cross-network gcd matrices being nonsingular.
- If either matrix is singular, its determinant is zero; M-130 makes no positive lower-bound claim in that case.
- The theorem does not force either matrix to be nonsingular, does not force \(J>1\), and does not eliminate any physical prime-support stratum.
- It does not prove E1, \(T\) square, or perfect-cuboid nonexistence.
- The proof is hand-written and exact. No computational or Lean formalization is claimed.
- The numerical constants are consequences of the progression and coprimality data used in the proof; no realization of the extremal abstract residual-coordinate patterns by an actual cuboid is asserted. In particular, the actual residual coordinates have further prime-factor restrictions not needed here.

## 6. Prior-art and novelty boundary

The inspected primary sources cover the component theories:
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (2026), for the master-tuple/E1 Gaussian-square framework: https://arxiv.org/abs/2605.00573.
- Korec, *Lower bounds for perfect rational cuboids* (1992), for the three common-body-diagonal Pythagorean representations and body-diagonal prime restrictions: https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf.
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), for Gaussian-integer parametrizations of the cuboid equations: https://www.fq.math.ca/Scanned/32-3/colman.pdf.
- Wongpradit–Sangwisut, *The group of primitive Pythagorean triples over Gaussian integers* (2023), for the individual Gaussian Pythagorean-triple group and common-hypotenuse structure: https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/.

Targeted searches were made for perfect-cuboid Smith/gcd-matrix determinants, nine-triangle cross-network gcd structures, and the exact joint determinant-energy bound (4). The inspected sources contain the common-hypotenuse, Gaussian, E1, and general Smith/gcd-matrix ingredients, but no statement coupling the two cuboid cross-network determinant cubics through a six-element pairwise-coprime residual family, nor the resulting \(J\bmod3\)-sensitive constants. Generic Smith normal form and the elementary progression-product estimate are not claimed as new.

**Novelty assessment:** M-130 is a candidate new cuboid-specific cross-network theorem relative to the inspected corpus. This is a targeted literature assessment, not an absolute priority certificate; an equivalent result may exist in a less readily indexed source.

## 7. Dependencies

- M-116: matching-hypotenuse square product and \(\gcd(D,Z)=1\).
- M-123/M-124: the face/body and matching/face cross-network gcd matrices and their residual coordinates.
- M-126: the two determinant factorizations.
- M-127: within-triple residual coprimality and Smith forms.
- M-128: the resonance divisor \(J\mid\Delta\).
- M-129: the common \(1\bmod4J\) progression and individual determinant gaps.

\(\square\)
