# Resonance-amplified Smith determinant gap for the nine-triangle network

**Date:** 2026-12-11  
**Claim:** M-129  
**Status:** hand-proved quantitative refinement of M-127/M-128, conditional on a hypothetical primitive perfect cuboid with integral body diagonal. It is sharp in the abstract congruence class stated below; realization by a cuboid is not claimed. It is not an E1 obstruction or a nonexistence theorem.

## 1. Setup

Use the notation of M-127/M-128:
\[
Q=q_Aq_Bq_C,\quad T=D/Q,\quad
\Delta_X=\gcd(q_X,T),\quad \Delta=\gcd(Q,T)=\Delta_A\Delta_B\Delta_C,
\]
\[
H=q_Bq_C,\qquad \lambda_X=q_X/\Delta_X.
\]
For the matching/face residual core put
\[
x_E=E/(vq_C),\quad x_F=F/(uq_B),\quad x_G=G/(eq_A),
\]
\[
r_{EF}=\gcd(x_E,x_F),\quad r_{EG}=\gcd(x_E,x_G),\quad
r_{FG}=\gcd(x_F,x_G),
\]
\[
R=r_{EF}r_{EG}r_{FG},\quad
\epsilon_E=x_E/(r_{EF}r_{EG}),\quad
\epsilon_F=x_F/(r_{EF}r_{FG}),\quad
\epsilon_G=x_G/(r_{EG}r_{FG}).
\]
Let
\[
\delta_{FB}=\gcd(\lambda_A-1,\lambda_B-1,\lambda_C-1),\quad
\delta_{MF}=\gcd(\epsilon_E-1,\epsilon_F-1,\epsilon_G-1),
\]
and the M-128 resonance divisor
\[
J=\gcd(H,\delta_{FB},\delta_{MF}).
\]
The two normalized determinant cubics are
\[
\Phi_{FB}=\Phi(\lambda_A,\lambda_B,\lambda_C),\qquad
\Phi_{MF}=\Phi(\epsilon_E,\epsilon_F,\epsilon_G),
\]
where
\[
\Phi(r,s,t)=1-rs-rt-st+2rst.
\]
The cross-network determinants are
\[
\det C_{FB}=\Delta\Phi_{FB},\qquad
\det C_{MF}=R^2\Phi_{MF}.
\]

## 2. Theorem (M-129)

Assume \(J>1\). Let \(p\) be any odd prime dividing \(J\), set \(k=v_p(J)\), and put \(\mu=p^k\). Then:

1. **Six-coordinate resonance progression.** Every one of the six residual coordinates satisfies
   \[
   \boxed{\lambda_A,\lambda_B,\lambda_C,\epsilon_E,\epsilon_F,\epsilon_G
   \equiv1\pmod{4\mu}.}
   \tag{1}
   \]
   The \(\lambda\)-triple and the \(\epsilon\)-triple are each pairwise coprime.

2. **Sharp resonance-dependent determinant gap.** For either residual triple \((r,s,t)\), with \(\Phi_*=\Phi(r,s,t)\),
   \[
   \boxed{
   \Phi_*\ \in\
   \begin{cases}
   \{0\},&\text{at least two of }r,s,t\text{ equal }1,\\[2mm]
   [32\mu^2,\infty),&\text{exactly one equals }1,\\[2mm]
   [768\mu^3+176\mu^2,\infty),&\text{none equals }1.
   \end{cases}}
   \tag{2}
   \]
   Both positive lower bounds are sharp among abstract pairwise-coprime triples of positive integers congruent to \(1\bmod 4\mu\). The extremal triples are respectively
   \[
   (1,1+4\mu,1+8\mu),\qquad
   (1+4\mu,1+8\mu,1+12\mu).
   \]

3. **Cuboid-network determinant consequence.** With \(\Delta=\gcd(Q,T)\),
   \[
   \boxed{
   \det C_{FB}\ge\Delta\,G_\mu(\lambda_A,\lambda_B,\lambda_C),\qquad
   \det C_{MF}\ge R^2\,G_\mu(\epsilon_E,\epsilon_F,\epsilon_G),
   }
   \tag{3}
   \]
   where \(G_\mu\) is the piecewise lower bound in (2), with value zero in the singular case. In particular, if both matrices are nonsingular, then
   \[
   \boxed{\det C_{FB}\ge32\mu^2\Delta,\qquad
   \det C_{MF}\ge32\mu^2R^2.}
   \tag{4}
   \]
   If neither residual triple has a coordinate equal to \(1\), replace \(32\mu^2\) in the corresponding inequality by \(768\mu^3+176\mu^2\). M-128 also gives \(\mu\mid\Delta\) and \(\gcd(\mu,R)=1\), so in the nonsingular face/body case \(\det C_{FB}\ge32\mu^3\).

This theorem strengthens the fixed \(32/944\) gap of M-127: the gap grows quadratically or cubically with the exact prime-power depth of the E1–dual-Smith resonance.

## 3. Proof

By M-128, \(p\mid H=q_Bq_C\). The physical diagonal atoms are supported only on primes congruent to \(1\bmod4\), so \(p\equiv1\bmod4\). By the definition of \(J\),
\[
p^k\mid\delta_{FB},\qquad p^k\mid\delta_{MF}.
\]
Thus \(p^k\) divides each of
\[
\lambda_A-1,\lambda_B-1,\lambda_C-1,
\quad
\epsilon_E-1,\epsilon_F-1,\epsilon_G-1.
\]
M-127 gives that all six coordinates are \(1\bmod4\). Since \(\gcd(4,p^k)=1\), the Chinese remainder theorem gives (1). Pairwise coprimality of each triple is also part of M-126/M-127.

It remains to prove (2) for any pairwise-coprime triple \(r,s,t\) of positive integers congruent to \(1\bmod4\mu\). Write
\[
\Phi(r,s,t)=1-rs-rt-st+2rst.
\]
If at least two coordinates are \(1\), direct substitution gives \(\Phi=0\).

Suppose exactly one coordinate is \(1\), say \(r=1\). Then
\[
\Phi(1,s,t)=(s-1)(t-1).
\]
The remaining coordinates are distinct integers greater than \(1\) in the progression \(1+4\mu\mathbb Z_{\ge0}\). Hence, after ordering, \(s\ge1+4\mu\) and \(t\ge1+8\mu\), so
\[
\Phi(1,s,t)\ge(4\mu)(8\mu)=32\mu^2.
\]
Equality is attained by \((1,1+4\mu,1+8\mu)\); the two nonunit entries are coprime because
\[
\gcd(1+4\mu,1+8\mu)=1.
\]

Now suppose none of \(r,s,t\) is \(1\). They are pairwise coprime, so they are distinct. In increasing order they satisfy
\[
r\ge1+4\mu,\quad s\ge1+8\mu,\quad t\ge1+12\mu.
\]
For \(s,t\ge5\),
\[
\frac{\partial\Phi}{\partial r}=2st-s-t>0,
\]
and cyclically; thus \(\Phi\) is increasing in each variable on this range. Therefore
\[
\begin{aligned}
\Phi(r,s,t)
&\ge\Phi(1+4\mu,1+8\mu,1+12\mu)\\
&=768\mu^3+176\mu^2.
\end{aligned}
\]
The three displayed extremal entries are pairwise coprime:
\[
\gcd(1+4\mu,1+8\mu)=
\gcd(1+4\mu,1+12\mu)=
\gcd(1+8\mu,1+12\mu)=1.
\]
Hence the second positive bound is also sharp in the abstract progression class. This proves (2).

Finally substitute the two residual triples into the M-126 determinant factorizations. M-128 gives \(J\mid\Delta_B\Delta_C\mid\Delta\) and \(\gcd(J,R)=1\), so \(\mu\mid\Delta\) and \(\gcd(\mu,R)=1\). The inequalities (3)–(4) and the last assertion follow. \(\square\)

## 4. What is new, and what is not

The Smith normal forms, the cubic \(\Phi\), the \(1\bmod4\) restriction, and the resonance divisor \(J\) are established in M-126–M-128. The new assertion here is the **sharp quantitative amplification**: a resonance prime-power \(p^k\) forces both residual triples into the progression \(1\bmod4p^k\), and pairwise coprimality then raises the determinant gap from the fixed M-127 constants to \(32p^{2k}\) or \(768p^{3k}+176p^{2k}\).

The extremal triples prove sharpness only in the abstract congruence class. They are not asserted to be realizable as the \(\lambda\)- or \(\epsilon\)-coordinates of a cuboid. The result does not force either determinant to be nonzero, does not show \(J>1\), and does not prove E1 or perfect-cuboid nonexistence. Its potential use is to constrain any hypothetical cuboid with a nontrivial E1–dual-Smith resonance, and to provide explicit size bounds for the two cross-network determinants.

## 5. Literature boundary

Targeted searches were made for the exact cubic \(\Phi(r,s,t)=1-rs-rt-st+2rst\), for perfect-cuboid Smith/gcd-matrix determinant bounds, and for resonance-dependent residual-core gaps. No source located the progression-sensitive bounds (2) or this application to the two cuboid cross-network Smith cores.

The inspected prior art supplies important ingredients but not the statement above:
- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks* (2026), develops the master-tuple norm, the E1 square conjecture, and its two-factor Gaussian-square formulation: https://arxiv.org/abs/2605.00573.
- Korec, *Lower bounds for perfect rational cuboids*, Mathematica Slovaca 42 (1992), 565–582, proves body-diagonal prime restrictions and coordinates the three sum-of-two-squares representations of a prime-power multiple of the diagonal: https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf.
- Colman, *A Perfect Cuboid in Gaussian Integers* (1994; submitted 1992), develops Gaussian-integer parametrizations for cuboid equations: https://www.fq.math.ca/Scanned/32-3/colman.pdf.
- Wongpradit–Sangwisut, *The group of primitive Pythagorean triples over Gaussian integers*, Heliyon 9 (2023), e16747, studies the Gaussian group structure and enumeration of primitive triples with a common hypotenuse: https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/.
- General Smith normal form and gcd-matrix determinant methods are classical and are not claimed as new.

**Novelty assessment:** candidate new cuboid-specific quantitative synthesis relative to the sources inspected; not an absolute priority certificate. A broader review or independent expert check may uncover an equivalent formulation.

## 6. Dependencies and scope

Depends on M-126 (the two determinant factorizations), M-127 (pairwise-coprime \(1\bmod4\) residual coordinates), and M-128 (the common resonance divisor and its divisibility into \(\Delta\)). All cuboid assertions are conditional on a hypothetical primitive perfect cuboid with integral body diagonal. No assumption of E1 is needed for the determinant-gap part beyond the definition of the E1-linked divisor \(H=q_Bq_C\); the name “E1–dual-Smith resonance” reflects the cross-network interface. No proof of E1, no proof that \(T\) is square, and no proof of perfect-cuboid nonexistence is claimed.
