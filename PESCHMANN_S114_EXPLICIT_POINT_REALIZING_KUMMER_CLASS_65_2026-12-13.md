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

The point is in fact non-torsion; see the corrected two-good-prime certificate below.


## Non-torsion certificate (corrected)

The reductions at 11 and 23 are both good. Direct point counting gives
\[
\#E(\mathbb F_{11})=8,
\]
so the 2-primary subgroup at 11 has order 8. Direct finite-field addition gives
\[
\operatorname{ord}(Q\bmod23)=16.
\]
If Q were rational torsion, its 2-primary component would inject under reduction at both good primes (since both primes are odd). The first reduction forces that component to have order at most 8, while the second forces it to have order at least 16, a contradiction. Thus Q is non-torsion and
\[
\operatorname{rank}E(\mathbb Q)\geq1.
\]
See the companion correction note for the explicit correction to the earlier invalid Mazur inference.
