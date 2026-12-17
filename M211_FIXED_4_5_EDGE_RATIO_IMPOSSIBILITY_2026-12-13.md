# Former attempted proof of the edge/body-diagonal ratio 4/5 exclusion

> **Audit correction (2026-12-16): this proof is withdrawn and does not establish the \(4/5\) exclusion.**
>
> Section 1 asserts that \(-1\) is a quadratic nonresidue modulo \(5\). This is false: \(2^2\equiv-1\pmod5\). Therefore the claim \(5\nmid k\) is not proved. The subsequent claim that exactly one of \(b,c\) is divisible by \(5\), the construction of the two primitive Pythagorean triples, and the quartic reduction all depend on that missing step. The elliptic-curve descent in later sections may be valid for the displayed quartic, but the link from an arbitrary hypothetical cuboid to that quartic is not established. The fixed ratio \(4/5\) is open pending a repaired reduction.


**Date:** 2026-12-13  
**Scope:** a fixed-ratio theorem only. This does not solve the unrestricted perfect-cuboid problem.

## Withdrawn theorem claim

The following statement was claimed, but the proof below is invalid as explained in the audit correction above. There is currently no proof here that a perfect cuboid cannot have an edge \(a\) and space diagonal \(d\) satisfying
\[
\frac a d=\frac45.
\]

A perfect cuboid means positive integers \(a,b,c\) for which all three face diagonals and the space diagonal \(d\) are integers.

## 1. Reduction to a quartic

Divide all four lengths by the gcd of the edges. We may assume
\(\gcd(a,b,c)=1\). Write
\[
a=4k,\qquad d=5k.
\]
The body-diagonal identity gives
\[
b^2+c^2=d^2-a^2=9k^2. \tag{1}
\]
Modulo \(3\), the only squares are \(0,1\), so (1) implies \(3\mid b\) and
\(3\mid c\). Write \(b=3B,\ c=3C\); then
\[
B^2+C^2=k^2. \tag{2}
\]

We have \(5\nmid k\): otherwise (1) modulo \(5\) gives
\(b^2+c^2\equiv0\pmod5\), and since \(-1\) is not a square modulo \(5\),
both \(5\mid b,c\). Then \(5\) divides \(a,b,c\), contrary to primitivity.
Since \(9k^2\) is a nonzero square modulo \(5\), (1) also shows that exactly
one of \(b,c\) is divisible by \(5\). Interchanging \(b,c\) if necessary,
take \(5\mid b\). Thus
\[
b=15U,\qquad c=3C,
\]
and (1) becomes
\[
k^2=C^2+25U^2. \tag{3}
\]

The integers \(U,C\) are positive and coprime. Indeed, if a prime divided
both, (3) would make it divide \(k\), and hence all of \(a,b,c\). Also
\(5\nmid C\), since (3) and \(5\mid C\) would imply \(5\mid k\).

Let \(y_1\) be the integral face diagonal between \(a\) and \(c\). Then
\[
y_1^2=a^2+c^2
=16k^2+9C^2
=25(C^2+16U^2).
\]
Consequently \(y_1=5v\) for a positive integer \(v\), and
\[
v^2=C^2+16U^2. \tag{4}
\]
Equations (3) and (4) give two Pythagorean triples with common hypotenuse:
\[
C^2+(5U)^2=k^2,\qquad v^2+(3U)^2=k^2. \tag{5}
\]

Both triples in (5) are primitive. For the first this follows from
\(\gcd(U,C)=1\) and \(5\nmid C\). For the second, if a prime \(q\ne3\)
divided both \(v\) and \(3U\), then \(q\mid U,v\), and (4) would give
\(q\mid C\), a contradiction. If \(3\mid v\), the second equation in (5)
would give \(3\mid k\); but \(3\mid a,b,c\) would then contradict
primitivity. Thus \(\gcd(v,3U)=1\) as well. In particular \(k\) is odd,
and \(C\) has parity opposite to \(U\), as does \(v\).

## 2. Both parity cases give the same quartic

We use the standard parametrization of primitive Pythagorean triples.

### Case I: \(U\) is even

There are coprime opposite-parity positive integers \(m>n\) and \(r>s\)
such that
\[
\begin{aligned}
5U&=2mn,& C&=m^2-n^2,& k&=m^2+n^2,\\
3U&=2rs,& v&=r^2-s^2,& k&=r^2+s^2.
\end{aligned}
\]
Put
\[
T=\frac{k}{mn},\qquad A=\frac{C}{mn},\qquad B_0=\frac{v}{rs}.
\]
The two Pythagorean identities give
\[
A^2=T^2-4,\qquad B_0^2=\frac{25}{9}T^2-4.
\]
Set \(p=(T+A)/2\). Since
\((T+A)(T-A)=4\), we have \(T=p+p^{-1}\). Moreover
\[
p=\frac{m}{n}>1.
\]
Substitution in the equation for \(B_0\) yields
\[
(3pB_0)^2=25p^4+14p^2+25. \tag{6}
\]

### Case II: \(U\) is odd

There are coprime opposite-parity positive integers \(m>n\) and \(r>s\)
such that
\[
\begin{aligned}
C&=2mn,&5U&=m^2-n^2,&k&=m^2+n^2,\\
v&=2rs,&3U&=r^2-s^2,&k&=r^2+s^2.
\end{aligned}
\]
Put
\[
T=\frac{k}{5U},\qquad A=\frac{C}{5U},\qquad B_0=\frac{v}{3U}.
\]
Now
\[
A^2=T^2-1,\qquad B_0^2=\frac{25}{9}T^2-1.
\]
Set \(p=T+A\). Since \((T+A)(T-A)=1\), we have
\(T=(p+p^{-1})/2\), and the Euclidean parametrization gives
\[
p=\frac{m+n}{m-n}>1.
\]
Substitution again gives (6), this time with
\[
(6pB_0)^2=25p^4+14p^2+25.
\]

Thus any hypothetical cuboid with the stated ratio supplies a rational
solution of
\[
\boxed{q^2=25p^4+14p^2+25,\qquad p>1.} \tag{Q}
\]

## 3. Map the quartic to an elliptic curve

For a rational point \((p,q)\) on (Q) with \(p\ne0\), define
\[
X=\frac{q+5}{p^2},\qquad Y=(X^2-25)p.
\]
Using (Q), direct simplification gives
\[
Y^2=(X^2-25)(10X+14).
\]
Set
\[
x=10X+14,\qquad w=10Y.
\]
Then
\[
\boxed{E:\quad w^2=x(x-64)(x+36).} \tag{7}
\]
The inverse formula for the parameter is
\[
p=\frac{10w}{(x-14)^2-2500}. \tag{8}
\]
The denominator in (8) vanishes only at \(x=64,-36\), the two points
where \(X=5,-5\). Neither can arise from (Q) with \(p\ne0\):
\(X=5\) would give \(q=5p^2-5\), which in (Q) forces \(64p^2=0\);
\(X=-5\) similarly forces \(36p^2=0\). Hence every point of (Q) with
\(p>1\) maps to a rational point of \(E\) at which (8) is defined.

## 4. Exact two-isogeny descent proves rank zero

Write
\[
E:\quad w^2=x^3-28x^2-2304x.
\]
For a curve \(y^2=x^3+ax^2+bx\), the standard 2-isogenous curve is
\[
y^2=x^3-2ax^2+(a^2-4b)x.
\]
Thus the 2-isogenous partner is
\[
E':\quad y^2=x^3+56x^2+10000x
=x(x^2+56x+10000).
\]

The standard descent maps \(\alpha,\alpha'\) take values in
\(\mathbb Q^\times/\mathbb Q^{\times2}\). Their images are represented by
signed squarefree divisors of \(b=-2304\) and \(b'=10000\), respectively.
A class \(d\) occurs precisely when its quartic covering
\[
N^2=dU^4+aU^2V^2+(b/d)V^4,\qquad \gcd(U,V)=1, \tag{9}
\]
has a rational point (including the limiting cases \(U=0\) or \(V=0\)).

### The image for \(E\)

The candidate classes are
\[
1,-1,2,-2,3,-3,6,-6.
\]
The classes \(1,-1\) occur: they are the identity class and the class of
\((0,0)\), since \(b=-2304\) has squareclass \(-1\).

For each remaining class, (9) has no primitive solution, by the following
explicit congruences. For \(d=2,-2\), reduce modulo \(25\). As
\((U,V)\) is not simultaneously divisible by \(5\), the complete set of
possible right-hand residues is
\[
\{2,3,7,8,12,13,17,18,22,23\},
\]
whereas the square residues modulo \(25\) are
\[
\{0,1,4,6,9,11,14,16,19,21,24\}.
\]
These sets are disjoint.

For \(d=3,-3,6,-6\), reduce modulo \(9\). The possible right-hand
residues are
\[
\{2,3,5,6,8\},
\]
whereas the square residues modulo \(9\) are \(\{0,1,4,7\}\).
Again they are disjoint. Therefore
\[
|\alpha(E(\mathbb Q))|=2. \tag{10}
\]

### The image for \(E'\)

The quadratic factor \(x^2+56x+10000\) is everywhere positive: its
discriminant is \(56^2-4\cdot10000<0\). Hence every real point has
\(x\ge0\), so negative squareclasses cannot occur. The candidate classes
are therefore \(1,2,5,10\).

The class \(1\) occurs at the identity. The class \(5\) occurs at
\((x,y)=(20,480)\), since
\[
20(20^2+56\cdot20+10000)=480^2
\]
and \(20\) has squareclass \(5\).

For \(d=2,10\), reduce (9) modulo \(16\). For primitive \((U,V)\),
the possible right-hand residues are respectively
\[
\{2,8\},\qquad \{8,10\},
\]
neither of which is a square modulo \(16\), whose square residues are
\(\{0,1,4,9\}\). Thus
\[
|\alpha'(E'(\mathbb Q))|=2. \tag{11}
\]

The 2-isogeny rank formula is
\[
2^{r+2}=|\alpha(E(\mathbb Q))|\,
|\alpha'(E'(\mathbb Q))|.
\]
Equations (10) and (11) give \(2^{r+2}=4\), so
\[
\boxed{\operatorname{rank}E(\mathbb Q)=0.} \tag{12}
\]

This is a hand-checkable descent: every candidate squareclass is listed,
and every excluded class has an explicit local obstruction.

## 5. Determine all rational points on \(E\)

The discriminant of (7) is
\[
\Delta=2^{24}3^4 5^4,
\]
so \(7\) and \(11\) are primes of good reduction. Direct counting gives
\[
\#E(\mathbb F_7)=8,\qquad \#E(\mathbb F_{11})=16.
\]
For the 7-primary torsion, reduction at 11 shows it is trivial, since
\(7\nmid16\); for the 11-primary torsion, reduction at 7 shows it is
trivial, since \(11\nmid8\). For every other prime \(\ell\), the
\(\ell\)-primary torsion injects at both 7 and 11, so its order divides
both 8 and 16. Hence the full rational torsion order divides
\(\gcd(8,16)=8\).

The following eight distinct rational points lie on \(E\):
\[
\mathcal O,\quad (0,0),\quad(64,0),\quad(-36,0),\quad
(144,\pm1440),\quad(-16,\pm160).
\]
Since (12) says the rank is zero, all rational points are torsion.
The torsion bound and these eight points therefore give the complete list
of \(E(\mathbb Q)\).

For the five nonexceptional affine points, formula (8) gives
\[
\begin{array}{c|c}
(x,w)&p\\ \hline
(0,0)&0\\
(144,\pm1440)&\pm1\\
(-16,\pm160)&\mp1.
\end{array}
\]
At \((64,0)\) and \((-36,0)\), the denominator of (8) vanishes; as
shown in Section 3, these are not images of any point of (Q) with
\(p\ne0\). Thus every rational point of (Q) has \(p\in\{0,1,-1\}\)
when it is in the birational chart. In particular, no point has \(p>1\).

This contradicts the necessary inequality \(p>1\) from Section 2.

## Conclusion — withdrawn

The argument does not establish the (4/5) exclusion. The quartic descent is conditional on a reduction whose initial modulo-5 step is invalid. The fixed ratio (4/5) remains open in this project.

## Reproducibility and references

The companion standard-library script
scripts/m211_fixed_4_5_ratio_audit.py checks the finite residue
enumerations used in the descent, the two finite-field group orders,
and the eight listed curve points. It is an arithmetic regression audit;
the proof of the rank statement is the explicit hand descent above.

For the standard 2-isogeny descent construction and rank formula, see
[the SageMath two-isogeny descent reference](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/descent_two_isogeny.html)
and Silverman, *The Arithmetic of Elliptic Curves*, Chapter X. The
committed arithmetic audit passed GitHub Actions run
[49217534048](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49217534048).
