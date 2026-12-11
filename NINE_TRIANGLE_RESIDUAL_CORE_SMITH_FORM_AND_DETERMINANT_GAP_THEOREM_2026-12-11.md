# Nine-triangle residual-core Smith form and determinant-gap theorem

**Date:** 2026-12-11  
**Claim:** M-127  
**Status:** exact conditional theorem for every hypothetical primitive perfect cuboid with integral body diagonal. It strengthens M-126 by using the prime-factor restrictions of primitive Pythagorean hypotenuses. It is a structural necessary condition, not a nonexistence result.

## 1. Setup and the two residual cores

Retain the M-123–M-126 notation:
\[
Q=q_Aq_Bq_C,\quad T=D/Q,\quad
\Delta_X=\gcd(q_X,T),\quad
\lambda_X=q_X/\Delta_X,
\]
and
\[
x_E=\frac{E}{vq_C},\quad
x_F=\frac{F}{uq_B},\quad
x_G=\frac{G}{eq_A}.
\]
Put
\[
r_{EF}=\gcd(x_E,x_F),\quad
r_{EG}=\gcd(x_E,x_G),\quad
r_{FG}=\gcd(x_F,x_G),\quad R=r_{EF}r_{EG}r_{FG},
\]
and
\[
\epsilon_E=\frac{x_E}{r_{EF}r_{EG}},\quad
\epsilon_F=\frac{x_F}{r_{EF}r_{FG}},\quad
\epsilon_G=\frac{x_G}{r_{EG}r_{FG}}.
\]

The M-126 face/body matrix factors by rows as
\[
C_{FB}=\operatorname{diag}(\Delta_A,\Delta_B,\Delta_C)\,B_{FB},
\qquad
B_{FB}=
\begin{pmatrix}
1&\lambda_A&\lambda_A\\
\lambda_B&1&\lambda_B\\
\lambda_C&\lambda_C&1
\end{pmatrix}.
\]
The M-124 matching/face matrix factors by columns as
\[
C_{MF}=B_{MF}\operatorname{diag}(r_{EG}r_{FG},r_{EF}r_{FG},r_{EF}r_{EG}),
\]
where
\[
B_{MF}=
\begin{pmatrix}
1&\epsilon_F&\epsilon_E\\
\epsilon_G&1&\epsilon_E\\
\epsilon_G&\epsilon_F&1
\end{pmatrix}.
\]
Both residual cores have determinant
\[
\Phi(r,s,t)=1-rs-rt-st+2rst
\]
on their corresponding residual triples, as established in M-126.

## 2. The missing congruence: all six residual parameters are \(1\bmod4\)

**Lemma.** Every \(\lambda_A,\lambda_B,\lambda_C,\epsilon_E,\epsilon_F,\epsilon_G\) is a positive integer congruent to \(1\bmod4\). Each of the two triples is pairwise coprime.

**Proof.** The three physical atoms \(q_A,q_B,q_C\) are pairwise coprime to the corresponding opposite-edge gcds \(e,u,v\). Thus
\[
q_A\mid G/e,\qquad q_B\mid F/u,\qquad q_C\mid E/v.
\]
The quotients \(G/e,F/u,E/v\) are primitive Pythagorean hypotenuses. Every odd prime divisor of a primitive Pythagorean hypotenuse is \(1\bmod4\). Hence every prime divisor of each \(q_X\), and therefore of its divisors \(\Delta_X\) and \(\lambda_X\), is \(1\bmod4\). This proves \(\lambda_X\equiv1\bmod4\).

Next, \(x_E\) divides both primitive matching hypotenuses \(h_A=x_Ex_F\) and \(h_B=x_Ex_G\); similarly \(x_F\mid h_A,h_C\) and \(x_G\mid h_B,h_C\). Each \(h_X\) is a primitive Pythagorean hypotenuse. Thus every prime divisor of every \(x\)-coordinate is \(1\bmod4\). The same is true of their gcds \(r_{EF},r_{EG},r_{FG}\) and of the integer quotients \(\epsilon_E,\epsilon_F,\epsilon_G\). Therefore all three \(\epsilon\)'s are \(1\bmod4\). Pairwise coprimality of the \(\lambda\)-triple and of the \(\epsilon\)-triple is already part of M-126. \(\square\)

This is the key strengthening over M-126: oddness alone gives a determinant gap of \(4\) and \(140\), whereas the primitive-hypotenuse prime restriction puts the residual coordinates in the thinner class \(1\bmod4\).

## 3. Smith normal form of both residual cores

For positive pairwise-coprime integers \(r,s,t\), define
\[
\delta(r,s,t)=\gcd(r-1,s-1,t-1),
\]
with \(\gcd(0,0,0)=0\).

**Lemma (residual-core Smith form).** For either matrix shape
\[
M_1(r,s,t)=
\begin{pmatrix}1&r&r\\s&1&s\\t&t&1\end{pmatrix},
\qquad
M_2(r,s,t)=
\begin{pmatrix}1&s&r\\t&1&r\\t&s&1\end{pmatrix},
\]
if \(r,s,t\) are pairwise coprime, the Smith normal form is
\[
\boxed{\operatorname{SNF}(M_i)=
\operatorname{diag}\!\left(1,\delta(r,s,t),
\frac{\Phi(r,s,t)}{\delta(r,s,t)}\right)}
\tag{1}
\]
when \(\delta>0\). If \(r=s=t=1\), the Smith form is \(\operatorname{diag}(1,0,0)\).

Moreover,
\[
\boxed{\delta(r,s,t)^2\mid\Phi(r,s,t).}
\tag{2}
\]

**Proof.** Each matrix contains an entry \(1\), so its first determinantal divisor is \(1\). For \(M_1\), the nine \(2\times2\) minors are
\[
1-rs,\ -s(r-1),\ r(s-1),\ -t(r-1),\
1-rt,\ -r(t-1),\ t(s-1),\ -s(t-1),\ 1-st.
\]
Their gcd is \(\delta(r,s,t)\). One direction is immediate because \(\delta\) divides every displayed minor. Conversely, if a prime power divides all nine minors, pairwise coprimality means that at most one of \(r,s,t\) is divisible by its prime. The displayed minors then include a unit multiple of each of \(r-1,s-1,t-1\), so that prime power divides all three differences. The \(M_2\) minors give the same gcd, with \(r,s,t\) permuted among the coefficients. Thus the second determinantal divisor is \(\delta\), while the third is the absolute determinant \(\Phi\). This gives (1).

For (2), write \(x=r-1,y=s-1,z=t-1\). Direct expansion gives
\[
\Phi(r,s,t)=xy+xz+yz+2xyz.
\]
Since \(\delta\) divides \(x,y,z\), its square divides every term on the right. \(\square\)

By the congruence lemma, in both cuboid residual triples
\[
\delta(r,s,t)\equiv0\pmod4
\]
unless all three coordinates are \(1\), in which case \(\delta=0\). Consequently each nonzero normalized determinant is divisible by \(16\), and its Smith form has both nontrivial invariant factors divisible by \(4\) whenever the core has full rank.

For the face/body core put
\[
\delta_{FB}=\gcd(\lambda_A-1,\lambda_B-1,\lambda_C-1).
\]
For the matching/face core put
\[
\delta_{MF}=\gcd(\epsilon_E-1,\epsilon_F-1,\epsilon_G-1).
\]
Then
\[
\boxed{\delta_{FB}^{\,2}\mid
\frac{\det C_{FB}}{\Delta_A\Delta_B\Delta_C}
=\Phi(\lambda_A,\lambda_B,\lambda_C)}
\tag{3}
\]
and
\[
\boxed{\delta_{MF}^{\,2}\mid
\frac{\det C_{MF}}{R^2}
=\Phi(\epsilon_E,\epsilon_F,\epsilon_G).}
\tag{4}
\]
Both \(\delta_{FB}\) and \(\delta_{MF}\), when nonzero, are multiples of \(4\).

## 4. Sharp determinant gap

**Theorem (M-127).** For either residual triple \((r,s,t)\) in a hypothetical primitive perfect cuboid, the following trichotomy holds:
\[
\boxed{
\Phi(r,s,t)=
\begin{cases}
0,&\text{at least two of }r,s,t\text{ equal }1,\\
\ge32,&\text{exactly one of }r,s,t\text{ equals }1,\\
\ge944,&\text{none of }r,s,t\text{ equals }1.
\end{cases}}
\tag{5}
\]
Both positive lower bounds are sharp among abstract pairwise-coprime triples of positive integers congruent to \(1\bmod4\): the triples \((1,5,9)\) and \((5,9,13)\) attain \(32\) and \(944\), respectively. No assertion is made that these triples are realized by an actual cuboid.

**Proof.** If at least two coordinates are \(1\), the formula \(\Phi(1,s,t)=(s-1)(t-1)\) gives zero. If exactly one coordinate is \(1\), the other two are coprime integers greater than \(1\), each \(1\bmod4\). The smallest possible such pair is \(5,9\), so
\[
\Phi(1,s,t)=(s-1)(t-1)\ge4\cdot8=32.
\]

If none is \(1\), order the three coordinates as \(r\le s\le t\). They are pairwise coprime and all \(1\bmod4\), so
\[
r\ge5,\qquad s\ge9,\qquad t\ge13.
\]
For \(s,t\ge5\),
\[
\frac{\partial\Phi}{\partial r}=2st-s-t>0,
\]
and the analogous inequalities hold cyclically. Thus \(\Phi\) is increasing in each coordinate on this range, and
\[
\Phi(r,s,t)\ge\Phi(5,9,13)
=1-45-65-117+2(585)=944.
\]
The two displayed triples are pairwise coprime and attain the bounds. \(\square\)

## 5. Cuboid consequences

Combining (5) with M-126 gives the sharpened determinant alternatives
\[
\det C_{FB}\in
\{0\}\ \cup\ [32\Delta,\infty),
\qquad \Delta=\gcd(Q,T),
\]
and, if none of \(\lambda_A,\lambda_B,\lambda_C\) is \(1\),
\[
\det C_{FB}\ge944\Delta.
\]
Likewise,
\[
\det C_{MF}\in
\{0\}\ \cup\ [32R^2,\infty),
\]
and if none of \(\epsilon_E,\epsilon_F,\epsilon_G\) is \(1\),
\[
\det C_{MF}\ge944R^2.
\]
The singularity criteria remain those of M-126:
- \(C_{FB}\) is singular exactly when at least two \(q_X\mid T\);
- \(C_{MF}\) is singular exactly when at least two of \(\epsilon_E,\epsilon_F,\epsilon_G\) equal \(1\).

Thus the face/body and matching/face cross-networks each have a residual determinant that is either zero or separated from zero by a cuboid-specific gap, and each full-rank residual core has a square divisibility constraint on its determinant. These are strict refinements of M-126, not merely the generic determinant formula.

The theorem does not force either matrix to be singular or nonsingular. It does not eliminate a physical support stratum, prove E1, force \(T\) to be a square, or prove perfect-cuboid nonexistence.

## 6. Literature boundary

The generic ingredients are established:
- Smith normal form and determinantal divisors are standard integer-linear-algebra tools.
- General gcd-matrix determinant theory is substantial; Li's 1990 paper treats determinants of ordinary gcd matrices, and Altınışık–Sagan–Tuğlu (2005) develop determinant identities for poset-associated gcd matrices.
- The fact that prime divisors of a primitive Pythagorean hypotenuse are \(1\bmod4\) is classical.
- Korec's common-body-diagonal restrictions, Colman's Gaussian-integer cuboid parametrization, and the recent AMRAL common-hypotenuse programme are relevant perfect-cuboid prior art.

Targeted searches used the exact cubic \(\Phi\), the two residual core shapes, “perfect cuboid” with “Smith normal form” and “gcd matrix,” and “primitive Pythagorean hypotenuse” with “gcd matrix.” The inspected sources did not disclose the two cuboid residual-core Smith forms, the \(1\bmod4\) residual-coordinate refinement, or the sharp \(32/944\) determinant gap. The candidate novelty is this exact cuboid-specific synthesis and its strengthened arithmetic gap—not Smith normal form, general gcd-matrix theory, or the classical Pythagorean prime-factor lemma. This is a provisional literature assessment, not an absolute priority certificate.

Relevant sources:
- Zhongshan Li, *The determinants of GCD matrices*, Linear Algebra and its Applications 134 (1990), 137–143: https://doi.org/10.1016/0024-3795(90)90012-2
- Altınışık–Sagan–Tuğlu, *GCD matrices, posets, and nonintersecting paths* (2005): https://arxiv.org/abs/math/0406155
- Korec, *Lower bounds for perfect rational cuboids* (1992): https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf
- AMRAL, *No perfect cuboid with body diagonal below \(10^{12}\)* (2026): https://amral.evemisslab.com/en/perfect-cuboid/papers/search-to-1e12/
- M-123–M-126: the face/body and matching/face gcd matrices, nine-triangle gcd energy, and cross-network determinant theorem in this repository.

## 7. Scope and dependencies

- Conditional only on a hypothetical primitive perfect cuboid with integral body diagonal.
- Uses M-123 and M-124 for the exact cross-network gcd matrices and pairwise-coprime residual decompositions.
- Uses M-126 for the two residual core determinant factorizations and their singularity criteria.
- Uses only the classical prime-factor restriction for primitive Pythagorean hypotenuses beyond those repository theorems.
- No computational evidence is needed for the proof; the identities and bounds are hand-proved.
- Does not prove E1, \(T\) square, or perfect-cuboid nonexistence.

\(\square\)
