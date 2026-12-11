# Universal two-adic synchronization of the diagonal gcd atoms

**Date:** 2026-12-11  
**Claim:** M-138  
**Status:** exact hand-proved necessary-condition theorem for every hypothetical primitive perfect cuboid with integral body diagonal. It composes the full two-adic residual-coordinate dichotomy with all three primitive face triangles. It is not an elimination theorem.

## 1. Setup

Let \(A\) be the odd edge and \(B,C\) the even edges of a hypothetical primitive perfect cuboid. Write
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2.
\]
Put
\[
b=v_2(B),\qquad c=v_2(C),\qquad \delta=|b-c|.
\]
For a primitive perfect cuboid, \(b,c\ge2\), \(\delta\ge2\), and \(b,c\) cannot both equal \(2\).

Use the six physical gcd atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
The three primitive face hypotenuses are
\[
P_A=G/e,\qquad P_B=F/u,\qquad P_C=E/v.
\]
As in M-124, define
\[
x_E=\frac{E}{vq_C},\qquad
x_F=\frac{F}{uq_B},\qquad
x_G=\frac{G}{eq_A},
\]
and
\[
r_{EF}=\gcd(x_E,x_F),\quad
r_{EG}=\gcd(x_E,x_G),\quad
r_{FG}=\gcd(x_F,x_G).
\]
The residual coordinates are
\[
\epsilon_E=\frac{x_E}{r_{EF}r_{EG}},\quad
\epsilon_F=\frac{x_F}{r_{EF}r_{FG}},\quad
\epsilon_G=\frac{x_G}{r_{EG}r_{FG}}.
\]
Thus
\[
P_A=q_Ax_G,\qquad P_B=q_Bx_F,\qquad P_C=q_Cx_E.
\]

For \(k\ge2\), set
\[
\chi(k)=
\begin{cases}
5\pmod8,&k=2,\\
1\pmod8,&k\ge3.
\end{cases}
\]

## 2. Theorem (M-138)

There is a single sign-class
\[
\sigma\in\{1,5\}\subset(\mathbb Z/8\mathbb Z)^\times
\]
such that
\[
\boxed{
(q_A,q_B,q_C)\equiv
\bigl(\sigma,\ \sigma\chi(c),\ \sigma\chi(b)\bigr)
\pmod8.
}
\tag{1}
\]
In particular,
\[
\boxed{
q_A\equiv q_B\pmod8\iff c\ge3,\qquad
q_A\equiv q_C\pmod8\iff b\ge3.
}
\tag{2}
\]
Equivalently:
- if \(b,c\ge3\), then \(q_A,q_B,q_C\) are all congruent modulo \(8\);
- if \(b=2\), then \(q_A\equiv q_B\not\equiv q_C\pmod8\);
- if \(c=2\), then \(q_A\equiv q_C\not\equiv q_B\pmod8\).

The common-content atom product
\[
H=q_Bq_C
\]
has a residue independent of \(\sigma\):
\[
\boxed{
H\equiv
\begin{cases}
5\pmod8,&\min(b,c)=2,\\
1\pmod8,&\min(b,c)\ge3.
\end{cases}
}
\tag{3}
\]
For the full diagonal-atom product \(Q=q_Aq_Bq_C\),
\[
\boxed{Q\equiv \sigma H\pmod8.}
\tag{4}
\]

This theorem is unconditional within the stated primitive perfect-cuboid hypotheses; it assumes neither E1 nor a Kummer-rank/target branch.

## 3. Proof

M-133 proves that every prime divisor of each overlap factor
\(r_{EF},r_{EG},r_{FG}\) is \(1\pmod8\). Hence
\[
r_{EF}\equiv r_{EG}\equiv r_{FG}\equiv1\pmod8,
\]
and the definitions give
\[
x_E\equiv\epsilon_E,\qquad
x_F\equiv\epsilon_F,\qquad
x_G\equiv\epsilon_G\pmod8.
\tag{5}
\]

M-135 gives the complete alternatives
\[
(\epsilon_E,\epsilon_F,\epsilon_G)\equiv
\begin{cases}
(1,1,5)\text{ or }(5,5,1),&\delta=2,\\
(1,1,1)\text{ or }(5,5,5),&\delta\ge3
\end{cases}
\pmod8.
\tag{6}
\]
In particular, there is a \(\sigma\in\{1,5\}\) such that
\[
\epsilon_E\equiv\epsilon_F\equiv\sigma\pmod8,
\]
and
\[
\epsilon_G\equiv
\begin{cases}
5\sigma\pmod8,&\delta=2,\\
\sigma\pmod8,&\delta\ge3.
\end{cases}
\tag{7}
\]
Since \(1^{-1}=1\) and \(5^{-1}=5\) modulo \(8\), each of these residue classes is its own inverse.

Now use the three primitive face triangles.

First, \((B/e,C/e,P_A)\) is primitive. Exactly one of \(B/e,C/e\) is even, and its 2-adic valuation is \(\delta\). The standard primitive-Pythagorean residue rule therefore gives
\[
P_A\equiv
\begin{cases}
5\pmod8,&\delta=2,\\
1\pmod8,&\delta\ge3.
\end{cases}
\tag{8}
\]
Since \(P_A=q_Ax_G\), equations (5), (7), and (8) imply
\[
q_A\equiv
\begin{cases}
5(5\sigma)^{-1}=\sigma,&\delta=2,\\
\sigma^{-1}=\sigma,&\delta\ge3,
\end{cases}
\pmod8.
\]

Second, \((A/u,C/u,P_B)\) is primitive. The even leg \(C/u\) has valuation \(c\), because \(u\) is odd. Thus
\[
P_B\equiv\chi(c)\pmod8.
\]
As \(P_B=q_Bx_F\), equations (5) and (6) yield
\[
q_B\equiv\chi(c)\sigma^{-1}
\equiv\sigma\chi(c)\pmod8.
\]

Third, \((A/v,B/v,P_C)\) is primitive. Its even leg \(B/v\) has valuation \(b\), so
\[
P_C\equiv\chi(b)\pmod8.
\]
As \(P_C=q_Cx_E\), the same argument gives
\[
q_C\equiv\sigma\chi(b)\pmod8.
\]
This proves (1) and (2).

Finally, \(b,c\ge2\) and \(\delta\ge2\), so at most one of \(b,c\) equals \(2\). Multiplying the last two congruences in (1) gives
\[
H=q_Bq_C\equiv
\sigma^2\chi(b)\chi(c)
=\chi(b)\chi(c)\pmod8.
\]
This is \(5\pmod8\) exactly when one of \(b,c\) equals \(2\), and \(1\pmod8\) otherwise. Multiplying all three congruences gives
\[
Q\equiv\sigma^3\chi(b)\chi(c)=\sigma H\pmod8.
\]
The theorem follows. \(\square\)

## 4. E1 consequence: the common Brahmagupta content has a forced two-adic type

In the master-tuple notation, let
\[
H=q_Bq_C,\qquad
R_E=W_1W_2+V_1V_2,\qquad
L_E=W_1W_2-V_1V_2.
\]
Under the E1 square condition, the exact coprime factorization is
\[
R_E=H X^2,\qquad L_E=H Y^2
\]
for odd integers \(X,Y\). Hence
\[
R_E\equiv L_E\equiv H\pmod8.
\]
Combining this with (3) gives the explicit E1 refinement
\[
\boxed{
R_E\equiv L_E\equiv
\begin{cases}
5\pmod8,&\min(v_2(B),v_2(C))=2,\\
1\pmod8,&\min(v_2(B),v_2(C))\ge3.
\end{cases}
}
\tag{9}
\]
In particular \(W_1W_2\equiv H\pmod8\): indeed \(V_1V_2=4abmn\) is divisible by \(16\), since each primitive Euclid parameter pair has one even member. Thus (9) identifies the previously abstract E1 common-content residue directly from the 2-adic edge geometry.

This is a necessary condition under E1, not a proof of E1. It does not decide whether either normalized factor is a square.

## 5. Relation to the earlier singular-stratum theorem

M-137 proved that if the matching/face gcd matrix is singular, then \(q_A\equiv1\pmod8\), with \(q_C\equiv5\) exactly when \(b=2\), and \(q_B\equiv5\) exactly when \(c=2\). In the present theorem, singularity forces the M-134 residual alternatives, for which \(\epsilon_E=\epsilon_F=1\); therefore \(\sigma=1\). M-138 recovers M-137 as the singular case and removes the singularity hypothesis: the same atom allocation holds with either common sign \(\sigma=1\) or \(5\).

The result also sharpens the E1/body/face bridge M-122. That bridge identifies \(q_A\) with the exclusive E1 channel and \(q_Bq_C\) with the common E1 content; M-138 now determines the latter's residue solely from the two even-edge valuations and synchronizes the three individual diagonal atoms.

## 6. Literature boundary

The literature check focused on the exact atom-level assertion (1), the invariant product residue (3), and their derivation from the three face triangles—not merely on the standard fact that a primitive Pythagorean hypotenuse is \(1\) or \(5\pmod8\).

Primary sources inspected:
- Ivan Korec, *Lower bounds for perfect rational cuboids*, Mathematica Slovaca 42 (1992), 565–582. Section 2 establishes the primitive-cuboid parity setup and gives a Gaussian factorization lemma for odd common hypotenuses; Sections 3–4 develop prime-power body-diagonal restrictions and congruence conditions. I did not find the simultaneous \(q_A,q_B,q_C\) residue synchronization (1) or the \(q_Bq_C\) formula (3).
- Tim S. Roberts, *Some constraints on the existence of a perfect cuboid* (2010). The paper gives edge-divisibility constraints and proves that every prime factor of the body diagonal is \(1\pmod4\); it does not state the diagonal-atom allocation (1).
- Thomas A. Plick, *A New Constraint on Perfect Cuboids*, Integers 17 (2017), A3. Its modulo-\(125\) theorem controls divisibility among the seven segment lengths, but does not state the mod-\(8\) atom synchronization.
- The AMRAL 2026 common-hypotenuse/body-diagonal papers were searched for the exact atom names and residue pattern; they develop body-diagonal prime support and bounded searches, but no matching statement was located.

The standard Pythagorean residue rule, Gaussian factorization, and the component results M-133/M-135 are not claimed as new. The candidate novelty is the **single-sign synchronization of all three physical diagonal gcd atoms**, especially the sign-free formula for the E1 common content \(q_Bq_C\), for every hypothetical primitive perfect cuboid. This is a provisional literature assessment relative to the inspected corpus, not an absolute priority certificate; no exhaustive MathSciNet/zbMATH or multilingual search has been completed.

Sources:
- Korec (1992): https://dml.cz/handle/10338.dmlcz/132903
- Roberts (2010): https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf
- Plick (2017): https://math.colgate.edu/~integers/r3/r3.pdf
- AMRAL common-hypotenuse programme: https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

## 7. Scope and limitations

- The theorem is hand-proved and unconditional within the primitive integral-body-diagonal cuboid hypotheses.
- It does not assume E1, a Kummer-rank condition, or a chosen torsion target.
- The E1 consequence in Section 4 is conditional on the E1 square condition.
- It is a strict necessary-condition theorem. It does not eliminate any cuboid stratum, prove E1, force \(T=D/(q_Aq_Bq_C)\) to be a square, or prove perfect-cuboid nonexistence.
- No computational or Lean formalization is claimed.

## 8. Dependencies

- M-123/M-124: face/body and matching/face hypotenuse gcd matrices and normalized face coordinates.
- M-133: pairwise face-diagonal overlap factors are \(1\pmod8\).
- M-135: complete two-adic residual-coordinate dichotomy.
- M-137: singular-stratum diagonal-atom residues, recovered here as a special case.
- M-122 and M-44: E1 common-content and square-factor identities.

\(\square\)
