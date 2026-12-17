# Fixed ratio 5/13 — strengthened Gaussian product constraint

**Status: proved necessary condition; no impossibility conclusion.**

This note strengthens the Entry 32 consequence (36\mid AB) to (72\mid AB), by using both the sum and difference of the two primitive Pythagorean representations of the same hypotenuse.

## Setup retained from the exact reduction

A hypothetical (5/13) cuboid gives positive coprime (U,V) of opposite parity and
\[
U^2+V^2=k^2,\qquad
x^2=169U^2+25V^2,\qquad y^2=25U^2+169V^2.
\]
The paired Gaussian argument already established
\[
R=(x+y)/2,\quad S=(x-y)/2,\quad
R^2+S^2=97k^2,\quad RS=36(U^2-V^2),
\]
and
\[
R+iS=\varepsilon(9+4i)(A+iB)
\quad\hbox{or}\quad
R+iS=\varepsilon(9-4i)(A+iB),
\]
where \(\varepsilon\in\{\pm1,\pm i\}\), and
\[
A=m^2-n^2,\quad B=2mn,\quad A^2+B^2=k^2,
\quad \gcd(A,B)=1,\quad A\text{ odd},\quad 4\mid B.
\]
By changing the signs/order of the Gaussian parameters, take \(A,B>0\).

## Exact unit/conjugate audit

For the (9+4i) choice,
\[
(9+4i)(A+iB)=(9A-4B)+i(4A+9B),
\]
so the product of real and imaginary coordinates is
\[
36(A^2-B^2)+65AB.
\]
For the (9-4i) choice,
\[
(9-4i)(A+iB)=(9A+4B)+i(-4A+9B),
\]
and that coordinate product is
\[
-36(A^2-B^2)+65AB.
\]
Multiplication by \(\pm1\) leaves the coordinate product unchanged; multiplication by \(\pm i\) negates it. Consequently there are signs \(\tau,\delta\in\{\pm1\}\) such that
\[
36(U^2-V^2)=RS
=36\tau(A^2-B^2)+65\delta AB.
\tag{1}
\]
The two signs are independent across the four conjugate/unit possibilities.

But the two triples have the same hypotenuse:
\[
U^2+V^2=A^2+B^2=k^2.
\tag{2}
\]
Adding (1), after division by 36, to (2), and dividing by two, gives
\[
U^2=
\begin{cases}
A^2+\delta\,65AB/72,&\tau=1,\\
B^2+\delta\,65AB/72,&\tau=-1.
\end{cases}
\]
The left side and the displayed base square are integers. Since \(\gcd(65,72)=1\), this forces
\[
\boxed{72\mid AB.}
\tag{3}
\]
This argument covers every Gaussian unit and both conjugate choices; it does not depend on which of \(U,V\) is even.

Because \(A\) is odd, \(B\) is even, and \(\gcd(A,B)=1\), (3) has exactly two forms:
\[
\boxed{\text{I. }A=9a,\ B=8b,\quad \gcd(a,b)=1,\ 3\nmid b;}
\]
or
\[
\boxed{\text{II. }A=a,\ B=72b,\quad \gcd(a,b)=1,\ 3\nmid a;}
\]
Here \(a,b\) are positive integers; in Case I, \(a\) is odd and \(b\) is unrestricted in parity, while in Case II, \(a\) is odd.

## Resulting pair of square factorizations

Put \(T=\delta\,65AB/72\). Equation (1) together with (2) says that, in one of the two possible assignments,
\[
\{U^2,V^2\}
=\{A^2+T,\ B^2-T\}
\quad\hbox{or}\quad
\{B^2+T,\ A^2-T\}.
\tag{4}
\]
Thus the two expressions on the right are both integer squares.

In Case I, \(T=\delta 65ab\), so the two expressions are
\[
81a^2+\delta65ab=a(81a+\delta65b),
\]
\[
64b^2-\delta65ab=b(64b-\delta65a).
\tag{5}
\]
In Case II, \(T=\delta65ab\) again, and they are
\[
a^2+\delta65ab=a(a+\delta65b),
\]
\[
5184b^2-\delta65ab=b(5184b-\delta65a).
\tag{6}
\]
In each displayed product, the gcd of the two factors divides 65:
\[
\gcd(a,81a\pm65b)\mid65,\quad
\gcd(b,64b\mp65a)\mid65,
\]
and similarly with 81,64 replaced by 1,5184 in Case II. This follows from \(\gcd(a,b)=1\) and \(\gcd(65,81)=\gcd(65,64)=\gcd(65,5184)=1\). Hence each square product has a common squarefree factor supported only on \(5,13\).

This is a new exact reduction of the two Gaussian branches to two pairs of square products with gcd supported on \(\{5,13\}\). It is **not yet** a contradiction: neither Case I nor Case II has been eliminated, and the signs/assignment in (4) must be retained in any further descent.

## Audit scope and next task

The coordinate products were checked by direct complex multiplication for all four units and both conjugate factors; the standard-library script records this finite sign audit. The universal divisibility (3) follows from the displayed algebra, not from a bounded search.

**Next task:** split the two square products in (5) and (6) into their common squarefree parts (1,5,13,65), then combine those classes with the original paired-factor branches ((d,d')=(1,1),(1,5),(5,1)). Seek a strict descent or eliminate a complete branch; do not promote the present necessary conditions to nonexistence.
