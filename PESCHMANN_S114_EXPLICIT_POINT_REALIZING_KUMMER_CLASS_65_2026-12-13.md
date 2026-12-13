# An actual rational point realizing the surviving class for (a,b)=(1,14)

Date: 2026-12-13

The Legendre matrix for (a,b)=(1,14) leaves the normalized candidate u=65. This candidate is not merely a locally admissible possibility: it is represented by an explicit rational point on the elliptic curve.

Here
\[
d=197,\qquad e=-195,
\]
and
\[
E:Y^2=X(X-197^2)(X-195^2).
\]
The point
\[
Q=(88985,-15084160)
\]
lies on E. Indeed,
\[
88985=65\cdot37^2,
\]
and direct substitution gives
\[
(-15084160)^2
=88985(88985-197^2)(88985-195^2).
\]
Therefore its Kummer class is
\[
\alpha(Q)=[88985]=[65]
\quad\text{in }\mathbb Q^*/\mathbb Q^{*2}.
\]
Since 65 is neither a square nor in the squareclass of d=197, it is independent of the known order-four class d.

One way to obtain Q is from the covering quartic for delta=65:
\[
N^2=65U^4-(197^2+195^2)U^2V^2+
\frac{197^2\cdot195^2}{65}V^4.
\]
The primitive integer solution
\[
(U,V,N)=(-37,1,6272)
\]
maps to
\[
X=\delta(U/V)^2=88985,\qquad
Y=\delta U N/V^3=-15084160.
\]

This confirms that the one-dimensional kernel left by the Legendre-symbol matrix in this example is genuinely present in the Kummer image. In particular, the matrix sieve cannot be expected to force the normalized class to be trivial in every parameter pair.

This is only a Kummer-image statement; no rank conclusion is asserted here.


## Non-torsion certificate

The prime 23 is a prime of good reduction for this model: the discriminant factor
\[
B(A^2-4B),\qquad A=-(197^2+195^2),\quad B=197^2\cdot195^2,
\]
is congruent to 8 modulo 23. The reduction of Q is (21,22) and has order 16 in E(F_23), as direct finite-field addition verifies. Reduction is injective on the 2-primary torsion subgroup at a prime of good reduction different from 2. Thus, if Q were rational torsion, its 2-primary component would have order divisible by 16. Mazur's theorem on rational torsion excludes a rational torsion point of order divisible by 16. Hence Q is non-torsion and
\[
\operatorname{rank}E(\mathbb Q)\geq1.
\]
