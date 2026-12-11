# Two-adic rigidity of the singular matching/face gcd core

**Date:** 2026-12-11  
**Claim:** M-134  
**Status:** hand-proved cross-theorem for every hypothetical primitive perfect cuboid with integral body diagonal. It couples the M-126 singularity criterion, M-133 face-overlap congruences, and the classical two-adic type of a primitive Pythagorean hypotenuse. It does not eliminate the singular core or prove nonexistence.

## 1. Setup

Let \(A\) be the odd edge and \(B,C\) the even edges of a hypothetical primitive perfect cuboid. Let \(E,F,G,D\) be the three face diagonals and body diagonal, with
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2.
\]
Use the M-124 six-atom normalizers
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\]
and the normalized face-diagonal coordinates
\[
x_E=\frac{E}{vq_C},\quad
x_F=\frac{F}{uq_B},\quad
x_G=\frac{G}{eq_A}.
\]
The primitive matching hypotenuses are
\[
h_A=x_Ex_F,\qquad h_B=x_Ex_G,\qquad h_C=x_Fx_G.
\]
Define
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
Finally, put
\[
\delta_2=\left|v_2(B)-v_2(C)\right|.
\]

## 2. Theorem (M-134)

For every hypothetical primitive perfect cuboid with integral body diagonal, the matching/face gcd matrix \(C_{MF}\) is singular if and only if at least two of \(\epsilon_E,\epsilon_F,\epsilon_G\) equal \(1\) (M-126). In that singular case, the following sharper two-adic dichotomy holds:
\[
\boxed{
\begin{array}{ll}
\delta_2=2:
&\epsilon_E=\epsilon_F=1,\quad
\epsilon_G\equiv5\pmod8;\\[1mm]
\delta_2\ge3:
&\epsilon_E\equiv\epsilon_F\equiv\epsilon_G\equiv1\pmod8.
\end{array}}
\tag{1}
\]
In particular, when \(\delta_2=2\), the singular unit pair is forced to be exactly \(\{\epsilon_E,\epsilon_F\}\), the third residual coordinate is nontrivial, and at least one prime \(p\equiv5\pmod8\) divides \(\epsilon_G\).

No additional branch hypothesis (such as the rank-two Kummer-\(T\) branch) is needed.

## 3. Proof

### 3.1 The two matching hypotenuses have a common mod-8 type

The integers \(u,v,q_A,q_B,q_C\) are odd. Since \(e=\gcd(B,C)\),
\[
v_2(e)=\min\{v_2(B),v_2(C)\}.
\]
The primitive matching triangle with hypotenuse \(h_B\) has legs
\[
\frac{AC}{veq_Aq_C},\qquad
\frac{BD}{veq_Aq_C},
\]
and the one with hypotenuse \(h_C\) has legs
\[
\frac{AB}{ueq_Aq_B},\qquad
\frac{CD}{ueq_Aq_B}.
\]
All factors in these denominators except \(e\) are odd, and \(A,D\) are odd. Thus, in each of these two primitive triangles, the two leg valuations at \(2\) are
\[
0,\quad \delta_2.
\]
In particular, \(\delta_2\ge2\), and it is the exact 2-adic valuation of the even leg in both triangles.

For a primitive Pythagorean triple, write its legs as \(2mn\) and \(m^2-n^2\), and its hypotenuse as \(m^2+n^2\), with \(m,n\) coprime and of opposite parity. If \(v_2(2mn)=2\), the even parameter has valuation \(1\), so its square is \(4\pmod8\), while the odd parameter square is \(1\pmod8\); the hypotenuse is \(5\pmod8\). If \(v_2(2mn)\ge3\), the even parameter is divisible by \(4\), so its square is \(0\pmod8\); the hypotenuse is \(1\pmod8\). Consequently,
\[
h_B\equiv h_C\equiv
\begin{cases}
5\pmod8,&\delta_2=2,\\
1\pmod8,&\delta_2\ge3.
\end{cases}
\tag{2}
\]

### 3.2 Insert the face-overlap theorem

M-133 proves
\[
r_{EF}\equiv r_{EG}\equiv r_{FG}\equiv1\pmod8.
\]
Using the definitions of the residual coordinates,
\[
x_E\equiv\epsilon_E,\quad
x_F\equiv\epsilon_F,\quad
x_G\equiv\epsilon_G\pmod8.
\tag{3}
\]
M-126 gives the singularity criterion: at least two of the three \(\epsilon\)'s are exactly \(1\).

Suppose first that \(\delta_2=2\). If \(\epsilon_G=1\), singularity forces at least one of \(\epsilon_E,\epsilon_F\) to equal \(1\). If \(\epsilon_E=1\), then (3) gives \(x_E\equiv x_G\equiv1\pmod8\), so \(h_B=x_Ex_G\equiv1\pmod8\), contradicting (2). If \(\epsilon_F=1\), the same contradiction follows from \(h_C=x_Fx_G\). Therefore \(\epsilon_G\ne1\). Since at least two residual coordinates equal \(1\), it follows that
\[
\epsilon_E=\epsilon_F=1.
\]
Now \(x_E\equiv x_F\equiv1\pmod8\), and (2) with \(h_B=x_Ex_G\) gives \(x_G\equiv5\pmod8\). Equation (3) yields
\[
\epsilon_G\equiv5\pmod8.
\]

Suppose next that \(\delta_2\ge3\). By singularity, at least one of \(\epsilon_E,\epsilon_F\) equals \(1\): this is immediate if the singular pair is \(E,F\), and otherwise one of the two unit coordinates is \(E\) or \(F\). If \(\epsilon_E=1\), then \(x_E\equiv1\pmod8\), and \(h_B=x_Ex_G\equiv1\pmod8\) from (2), so \(x_G\equiv1\pmod8\). Then \(h_C=x_Fx_G\equiv1\pmod8\) gives \(x_F\equiv1\pmod8\). The case \(\epsilon_F=1\) is symmetric. Thus all three \(x\)-coordinates are \(1\pmod8\), and (3) gives
\[
\epsilon_E\equiv\epsilon_F\equiv\epsilon_G\equiv1\pmod8.
\]
This proves (1).

Finally, M-127 shows that every prime factor of each \(\epsilon\)-coordinate is \(1\pmod4\). An integer congruent to \(5\pmod8\) whose prime factors are all \(1\pmod4\) must have at least one prime factor congruent to \(5\pmod8\), occurring to odd total multiplicity. Hence the final assertion follows. \(\square\)

## 4. Why the result is a genuine cross-network restriction

The three inputs contribute different information:

- M-126 says that singularity is an exact *unit-coordinate* condition in the matching/face Smith core.
- M-133 says that the pairwise-overlap factors of the normalized face diagonals are all \(1\pmod8\), so the \(\epsilon\)-coordinates and \(x\)-coordinates have the same residue modulo \(8\).
- The primitive matching triangles translate the two-adic gap between the even edges into the common residue class of \(h_B,h_C\).

None of these statements alone gives (1). The conclusion locates the remaining Smith degeneracy in a specific two-adic stratum. It also shows that the \(\delta_2=2\) singular case necessarily carries a prime \(5\pmod8\) in the third residual coordinate, whereas the \(\delta_2\ge3\) singular case has all three residual coordinates \(1\pmod8\).

This is a necessary-condition theorem, not an elimination: both alternatives in (1) remain arithmetically possible from the present argument.

## 5. Literature and novelty boundary

The standard ingredients are prior art:

- Roberts, *Some constraints on the existence of a perfect cuboid* (2010), establishes classical prime-divisor restrictions on the body diagonal and modular edge constraints.
- Plick, *A New Constraint on Perfect Cuboids* (2017), proves a modulo-\(125\) distribution of factors \(5\) among the seven segment lengths.
- The AMRAL R26 package (2026-11-21) gives an elementary two-adic normalization in which the two even-edge valuations differ by at least \(2\); its page explicitly labels the Lean source uncompiled and the package not independently rerun.
- Primitive Pythagorean hypotenuse residues modulo \(8\) are elementary consequences of Euclid's parametrization.

The targeted literature searches for the exact conjunction of (i) singularity of the matching/face cross-gcd matrix, (ii) the two-adic gap \(\delta_2\), and (iii) the forced \(\epsilon\)-coordinate residue pattern did not locate this theorem. The inspected sources contain the separate modular, two-adic, and Pythagorean ingredients, but not this Smith-degeneracy classification. Accordingly, M-134 is a **candidate novel cuboid-specific synthesis relative to the inspected corpus**, not an absolute priority certificate. The claim is the exact cross-theorem implication (1), not novelty of the individual ingredients.

## 6. Dependencies

- M-124: pairwise-coprime overlap factors and the matching/face hypotenuse gcd matrix.
- M-126: matching/face determinant and singularity criterion.
- M-127: prime factors of residual coordinates are \(1\pmod4\).
- M-133: all pairwise-overlap factors are \(1\pmod8\).
- The standard two-adic valuation separation of the two even edges in a primitive perfect cuboid.

External literature checked: Roberts (2010), Plick (2017), and AMRAL R26 (2026-11-21).
