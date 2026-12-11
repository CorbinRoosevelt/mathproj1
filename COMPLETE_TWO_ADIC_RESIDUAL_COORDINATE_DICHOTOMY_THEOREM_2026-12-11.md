# Complete two-adic residual-coordinate dichotomy

**Date:** 2026-12-11  
**Claim:** M-135  
**Status:** exact hand-proved necessary-condition theorem for every hypothetical primitive perfect cuboid with integral body diagonal. It strengthens M-134 from the singular matching/face Smith stratum to the full cuboid class. It is not an elimination theorem.

## 1. Setup

Let \(A\) be the odd edge and \(B,C\) the even edges of a hypothetical primitive perfect cuboid. Let
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2.
\]
Use the M-124 normalized face-diagonal coordinates
\[
x_E=\frac{E}{vq_C},\qquad
x_F=\frac{F}{uq_B},\qquad
x_G=\frac{G}{eq_A},
\]
where
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
Put
\[
r_{EF}=\gcd(x_E,x_F),\quad
r_{EG}=\gcd(x_E,x_G),\quad
r_{FG}=\gcd(x_F,x_G),
\]
and
\[
\epsilon_E=\frac{x_E}{r_{EF}r_{EG}},\quad
\epsilon_F=\frac{x_F}{r_{EF}r_{FG}},\quad
\epsilon_G=\frac{x_G}{r_{EG}r_{FG}}.
\]
Finally let
\[
\delta_2=|v_2(B)-v_2(C)|.
\]
The primitive matching hypotenuses are
\[
h_B=x_Ex_G,\qquad h_C=x_Fx_G.
\]

## 2. Theorem (M-135)

For every hypothetical primitive perfect cuboid,
\[
\boxed{\epsilon_E\equiv\epsilon_F\pmod8}
\tag{1}
\]
and
\[
\boxed{
\epsilon_E\epsilon_G\equiv
\begin{cases}
5\pmod8,&\delta_2=2,\\
1\pmod8,&\delta_2\ge3.
\end{cases}}
\tag{2}
\]
Since each \(\epsilon\)-coordinate has all prime factors congruent to \(1\pmod4\), each is \(1\) or \(5\pmod8\). Therefore the complete possibilities are
\[
\boxed{
\begin{array}{c|c}
\delta_2&(\epsilon_E,\epsilon_F,\epsilon_G)\pmod8\\ \hline
2&(1,1,5)\ \text{or}\ (5,5,1),\\
\ge3&(1,1,1)\ \text{or}\ (5,5,5).
\end{array}}
\tag{3}
\]

In particular:
- if \(\delta_2=2\) and the residue pattern is \((5,5,1)\), the matching/face gcd matrix is necessarily nonsingular;
- if \(\delta_2\ge3\) and the residue pattern is \((5,5,5)\), that matrix is necessarily nonsingular.

More precisely, by M-126 its singularity requires at least two of the three \(\epsilon\)-coordinates to equal \(1\) as integers. Thus the only possible singular residue patterns are \((1,1,5)\) when \(\delta_2=2\), and \((1,1,1)\) when \(\delta_2\ge3\). In the former case singularity forces \(\epsilon_E=\epsilon_F=1\), recovering M-134.

## 3. Proof

M-133 proves
\[
r_{EF}\equiv r_{EG}\equiv r_{FG}\equiv1\pmod8.
\]
The definitions therefore give
\[
x_E\equiv\epsilon_E,\quad
x_F\equiv\epsilon_F,\quad
x_G\equiv\epsilon_G\pmod8.
\tag{4}
\]

The two primitive matching triples in question are
\[
\left(\frac{BD}{veq_Aq_C},\frac{AC}{veq_Aq_C},h_B\right),
\qquad
\left(\frac{CD}{ueq_Aq_B},\frac{AB}{ueq_Aq_B},h_C\right).
\]
Their hypotenuses are \(h_B=x_Ex_G\) and \(h_C=x_Fx_G\). The only even factor in either normalizer is \(e\), and
\[
v_2(e)=\min(v_2(B),v_2(C)),
\]
while \(u,v,q_A,q_B,q_C,A,D\) are odd. Thus in each displayed triangle the two leg valuations at \(2\) are exactly \(0\) and \(\delta_2\). In particular, their even legs have exact 2-adic valuation \(\delta_2\). A primitive Pythagorean triple has hypotenuse \(5\pmod8\) when its even leg has valuation exactly \(2\), and \(1\pmod8\) when that valuation is at least \(3\). Hence
\[
h_B\equiv h_C\equiv
\begin{cases}
5\pmod8,&\delta_2=2,\\
1\pmod8,&\delta_2\ge3.
\end{cases}
\tag{5}
\]

Using \(h_B=x_Ex_G\), \(h_C=x_Fx_G\), and the fact that \(x_G\) is odd, division of the two congruences in (5) gives
\[
x_E\equiv x_F\pmod8.
\]
Together with (4), this proves (1). Also, (4) and \(h_B=x_Ex_G\) give
\[
\epsilon_E\epsilon_G\equiv h_B\pmod8,
\]
which proves (2).

By M-127, every prime divisor of each \(\epsilon\)-coordinate is \(1\pmod4\); the coordinates are odd. Thus each is \(1\) or \(5\pmod8\). Combining this with (1) and (2) gives exactly the two alternatives in each row of (3).

Finally, M-126 says that the matching/face gcd matrix is singular exactly when at least two of \(\epsilon_E,\epsilon_F,\epsilon_G\) equal \(1\). Neither coordinate congruent to \(5\pmod8\) can equal \(1\). This proves the two nonsingularity consequences and the stated singular-stratum restrictions. \(\square\)

## 4. Relation to M-134 and the all-odd T-branch

M-134 established the singular-case implication:
- \(\delta_2=2\) and singularity force \(\epsilon_E=\epsilon_F=1\), \(\epsilon_G\equiv5\pmod8\);
- \(\delta_2\ge3\) and singularity force all three \(\epsilon\)-coordinates to be \(1\pmod8\).

M-135 removes the singularity hypothesis and gives the complementary nonsingular residue alternatives as well. In particular, the residue pattern \((5,5,1)\) at gap \(2\), and \((5,5,5)\) at gap at least \(3\), are automatically nonsingular strata. This supplies a clean partition of the full cuboid class before any Kummer-branch assumption is made.

In the all-odd rank-two Kummer-\(T\) branch with \(q_B,q_C>1\), M-132 already gives
\[
\det(C_{FB})\det(C_{MF})\ge21504\,\Delta_A R^2
\]
whenever \(C_{MF}\) is nonsingular, with the stronger \(88320\,\Delta_A R^2\) bound if \(\lambda_A>1\). M-135 identifies two entire two-adic residue strata where this nonsingularity hypothesis is automatic. It does not remove the remaining singular stratum \((1,1,5)\) at \(\delta_2=2\), or the possible singular part of the \((1,1,1)\) stratum when \(\delta_2\ge3\).

## 5. Prior-art boundary

The standard ingredients are established: Euclid's parametrization gives the mod-\(8\) class of a primitive Pythagorean hypotenuse from the valuation of its even leg, and earlier perfect-cuboid work gives general modular and prime-divisor constraints. The inspected sources include:
- Tim S. Roberts, *Some constraints on the existence of a perfect cuboid* (2010): https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf
- Thomas A. Plick, *A New Constraint on Perfect Cuboids*, Integers 17 (2017), A3: https://math.colgate.edu/~integers/r3/r3.pdf
- AMRAL, *Which body diagonals a perfect cuboid can have* (2026), including its common-hypotenuse and 2-adic valuation framework: https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/
- The repository's M-133 and M-134 primary derivations.

The targeted searches used the exact residual-coordinate names and the displayed mod-\(8\) patterns, together with searches for perfect-cuboid matching/face gcd-matrix and two-adic constraints. The inspected literature records general modular restrictions and the standard two-adic/common-hypotenuse ingredients, but I did not locate the full-cuboid residual-coordinate dichotomy (1)–(3), or the automatic nonsingularity of the two complementary residue strata. The novelty claim is therefore **candidate new cuboid-specific synthesis relative to the inspected corpus**, not an absolute priority certificate. The individual mod-\(8\) Pythagorean facts are not claimed as new.

## 6. Scope and limitations

- The theorem is unconditional within the stated hypothetical primitive integral-body-diagonal cuboid setup.
- It does not require E1 or the all-odd rank-two Kummer-\(T\) branch.
- It is a strict necessary condition and a classification of the residual coordinates modulo \(8\), not an elimination.
- It does not prove the matching/face matrix is always nonsingular, prove E1, force \(T\) to be a square, or prove perfect-cuboid nonexistence.
- The proof is hand-written and exact; no computational or Lean formalization is claimed.

## 7. Dependencies

- M-124: normalized face-diagonal coordinates and matching/face gcd matrix.
- M-126: singularity criterion for the matching/face gcd matrix.
- M-127: every residual coordinate has prime factors only \(1\pmod4\).
- M-133: \(r_{EF},r_{EG},r_{FG}\equiv1\pmod8\).
- M-134, Section 3.1: the matching hypotenuse residue calculation, restated here for both \(\delta_2=2\) and \(\delta_2\ge3\).
