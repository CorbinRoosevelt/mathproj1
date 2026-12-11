# E1–dual Smith resonance theorem for the nine-triangle gcd network

**Date:** 2026-12-11  
**Claim:** M-128  
**Status:** exact hand-proved interface theorem, conditional on a hypothetical primitive perfect cuboid with integral body diagonal; its E1 clauses are conditional on the master-hit/E1 square assumptions. It does not prove E1 or cuboid nonexistence.

## 1. Notation

Retain the M-123–M-127 notation:
\[
Q=q_Aq_Bq_C,\quad T=D/Q,\quad
\Delta_X=\gcd(q_X,T),\quad \lambda_X=q_X/\Delta_X,
\]
\[
H=q_Bq_C,
\]
and
\[
x_E=E/(vq_C),\quad x_F=F/(uq_B),\quad x_G=G/(eq_A).
\]
Let
\[
r_{EF}=\gcd(x_E,x_F),\quad
r_{EG}=\gcd(x_E,x_G),\quad
r_{FG}=\gcd(x_F,x_G),
\]
\[
\epsilon_E=x_E/(r_{EF}r_{EG}),\quad
\epsilon_F=x_F/(r_{EF}r_{FG}),\quad
\epsilon_G=x_G/(r_{EG}r_{FG}).
\]
The two M-127 Smith middle invariants are
\[
\delta_{FB}=\gcd(\lambda_A-1,\lambda_B-1,\lambda_C-1),
\]
\[
\delta_{MF}=\gcd(\epsilon_E-1,\epsilon_F-1,\epsilon_G-1),
\]
with the convention \(\gcd(0,0,0)=0\). Define the **E1–dual Smith resonance divisor**
\[
\boxed{J=\gcd(H,\delta_{FB},\delta_{MF}).}
\tag{1}
\]
Here gcd with zero has its usual meaning, so \(J\) is always a positive integer.

Write the common determinant cubic as
\[
\Phi(r,s,t)=1-rs-rt-st+2rst.
\]

## 2. Theorem (M-128)

For every hypothetical primitive perfect cuboid with integral body diagonal:

**(a) Exact E1/face-body overlap.**
\[
\boxed{\gcd(\delta_{FB},H)
=\gcd(\delta_{FB},\Delta_B\Delta_C).}
\tag{2}
\]
Consequently
\[
\boxed{J\mid\Delta_B\Delta_C\mid T,\qquad \gcd(J,R)=1,}
\tag{3}
\]
where \(R=r_{EF}r_{EG}r_{FG}\).

**(b) Simultaneous Smith divisibility.**
\[
\boxed{J^2\mid
\gcd\!\left(
\Phi(\lambda_A,\lambda_B,\lambda_C),
\Phi(\epsilon_E,\epsilon_F,\epsilon_G)
\right).}
\tag{4}
\]
Equivalently, for the two M-126 cross-network matrices,
\[
\boxed{J^3\mid\det C_{FB},\qquad
J^2\mid\det C_{MF}.}
\tag{5}
\]
These divisibilities include singular cases, where the relevant determinant is zero.

**(c) Primewise localization.** Let \(p\) be an odd prime dividing \(J\), and let \(X\in\{B,C\}\) be the unique index for which \(p\mid q_X\). Put
\[
c=v_p(q_X)=v_p(X),\qquad d=v_p(D).
\]
Then
\[
\boxed{d\ge2c,\qquad v_p(T)=d-c\ge c.}
\tag{6}
\]
Moreover
\[
p\mid\lambda_A-1,\lambda_B-1,\lambda_C-1,
\qquad
p\mid\epsilon_E-1,\epsilon_F-1,\epsilon_G-1,
\tag{7}
\]
while
\[
p\nmid\lambda_A\lambda_B\lambda_C\,
\epsilon_E\epsilon_F\epsilon_G.
\tag{8}
\]
In particular, every prime of \(J\) is a \(D\)-leading diagonal-atom prime on the \(B\)- or \(C\)-atom, with the stronger endpoint valuation inequality \(v_p(D)\ge2v_p(X)\). For \(k=v_p(J)\), all six residual coordinates are \(1\bmod p^k\), \(p^k\mid\Delta_X\), and \(p^{2k}\) divides both normalized determinant cubics.

**(d) E1 parity at a resonance prime.** If the master-hit also satisfies E1, write its exact coprime Brahmagupta factorization as
\[
R_E=H U^2,\qquad L_E=H V^2,\qquad \gcd(U,V)=1.
\tag{9}
\]
For every \(p\mid J\), with \(c=v_p(H)\),
\[
\boxed{v_p(R_E)=v_p(L_E)=c\pmod2,\qquad
v_p(UV)=0\ \text{at the }p\text{-adic valuation level only if }p\nmid UV.}
\tag{10}
\]
More plainly, the exact valuations are
\[
v_p(R_E)=c+2v_p(U),\qquad
v_p(L_E)=c+2v_p(V).
\tag{11}
\]
Thus the same prime is simultaneously:
- in the E1 common content \(H=\gcd(R_E,L_E)\);
- in both Smith middle invariants;
- in the residual body content \(T\);
- a prime for which the body diagonal valuation is at least twice the corresponding edge valuation.

No contradiction follows: (11) is compatible with E1's required square conditions.

## 3. Proof

By M-127, each \(\lambda_X\) is a positive integer and \(\delta_{FB}\) divides every \(\lambda_X-1\). Hence
\[
\gcd(\delta_{FB},\lambda_X)=1
\]
for each \(X\), including the all-unit case \(\lambda_X=1,\delta_{FB}=0\). Since
\[
H=q_Bq_C=\Delta_B\Delta_C\lambda_B\lambda_C,
\]
cancellation of the coprime factor \(\lambda_B\lambda_C\) in the gcd gives (2). Because \(\Delta_B,\Delta_C\) are coprime divisors of \(T\), their product divides \(T\), proving \(J\mid T\).

M-124 gives \(R\mid Z=x_Ex_Fx_G\), while M-116 gives \(\gcd(D,Z)=1\). Since \(J\mid T\mid D\), this proves \(\gcd(J,R)=1\).

By M-127,
\[
\delta_{FB}^{\,2}\mid\Phi(\lambda_A,\lambda_B,\lambda_C),
\qquad
\delta_{MF}^{\,2}\mid\Phi(\epsilon_E,\epsilon_F,\epsilon_G).
\]
As \(J\) divides both Smith invariants, (4) follows. M-126 gives
\[
\det C_{FB}=\Delta_A\Delta_B\Delta_C\,
\Phi(\lambda_A,\lambda_B,\lambda_C),
\]
\[
\det C_{MF}=R^2\Phi(\epsilon_E,\epsilon_F,\epsilon_G).
\]
Now \(J\mid\Delta_B\Delta_C\mid\Delta_A\Delta_B\Delta_C\), and \(J^2\) divides each cubic. This proves (5).

For (c), let \(p\mid J\). Then \(p\mid H=q_Bq_C\), and the physical atoms \(q_B,q_C\) are coprime, so exactly one \(q_X\), \(X=B\) or \(C\), contains \(p\). Also \(p\mid\delta_{FB}\), so \(p\mid\lambda_X-1\), hence \(p\nmid\lambda_X\). From \(q_X=\Delta_X\lambda_X\) it follows that the entire \(p\)-power of \(q_X\) lies in \(\Delta_X\):
\[
v_p(\Delta_X)=v_p(q_X)=c.
\]
But \(\Delta_X=\gcd(q_X,T)\), and \(v_p(T)=d-c\), so
\[
c=\min(c,d-c),
\]
which is equivalent to \(d\ge2c\). The six congruences in (7) follow from \(p\mid\delta_{FB},\delta_{MF}\). Since \(\epsilon_E\epsilon_F\epsilon_G\mid Z\) and \(\gcd(D,Z)=1\), no prime dividing \(H\mid D\) divides any \(\epsilon\); this proves the epsilon part of (8). The lambda part follows from \(\delta_{FB}\mid\lambda_X-1\). If \(k=v_p(J)\), then \(p^k\) divides both Smith invariants and all six residual-coordinate differences. Since \(J\mid\Delta_B\Delta_C\) and the two factors are coprime, \(p^k\mid\Delta_X\). The determinant divisibilities in (4) give the stated \(p^{2k}\) divisibility.

Finally, under E1, M-44 gives \(\gcd(R_E,L_E)=H\) and \(R_E/H=U^2,L_E/H=V^2\), with \(U,V\) coprime. For \(p\mid J\), \(p\mid H\), so (11) follows by taking valuations. This proves (d) and the theorem. \(\square\)

## 4. What the theorem adds—and the exact remaining gap

M-127 separately constrained the two residual Smith invariants. M-128 identifies their common part that is also visible in the E1 common factor \(q_Bq_C\). The resonance divisor \(J\) is not an arbitrary gcd:
- it is supported only on the \(q_B\)- and \(q_C\)-atoms;
- it lies in the part of those atoms also absorbed by \(T\);
- its primes must have \(D\)-valuation at least twice the corresponding edge valuation;
- its square divides both normalized cross-network determinant cubics;
- it is coprime to the matching overlap scale \(R\).

This is a strict cross-interface theorem. It still does **not** show \(J>1\), \(J=1\), or that either Smith matrix must be singular. Nor does it contradict E1: at a resonance prime, E1 simply requires the two Brahmagupta factors to have the same odd/even valuation parity prescribed by \(H\), as in (11).

The missing obstruction would have to force an incompatibility between (7) and the actual master equations
\[
R_E=W_1W_2+V_1V_2,\qquad
L_E=W_1W_2-V_1V_2,
\]
together with the shared-coordinate equations of the six Pythagorean triangles. M-128 localizes where such an incompatibility would have to occur; it does not yet establish one.

## 5. Literature boundary

The generic Smith normal form and gcd-matrix tools are classical. The relevant perfect-cuboid prior art includes:
- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573, for the master tuple, E1 conjecture, and the exact two-factor square formulation;
- Korec, *Lower bounds for perfect rational cuboids* (1992), for common-body-diagonal prime restrictions;
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), for Gaussian-integer cuboid structure;
- the AMRAL common-hypotenuse/body-diagonal programme (2026), for recent prime-support and bounded-search results.

Targeted searches for the exact E1/Smith resonance divisor, its localization to \(q_B,q_C\), and the \(v_p(D)\ge2v_p(X)\) threshold did not find this formulation. The candidate novelty is the **joint divisor \(J\)** and its simultaneous E1, face/body, and matching/face localization—not the underlying Smith-form identities or E1 factorization. This is a provisional literature assessment, not an absolute priority certificate.

Sources:
- Peschmann: https://arxiv.org/abs/2605.00573
- Korec: https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Colman: https://www.fq.math.ca/Scanned/32-3/colman.pdf
- AMRAL common-hypotenuse programme: https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/
- M-123–M-127: the repository's face/body and matching/face gcd matrices, their determinant/Smith forms, and the E1/body common-content interface.

## 6. Scope

M-128 is hand-proved from M-116, M-123–M-127, and M-44. Its cuboid statements are conditional on a hypothetical primitive perfect cuboid; its E1 clause is conditional on E1. It does not prove E1, force \(T\) square, or prove perfect-cuboid nonexistence.

\(\square\)
