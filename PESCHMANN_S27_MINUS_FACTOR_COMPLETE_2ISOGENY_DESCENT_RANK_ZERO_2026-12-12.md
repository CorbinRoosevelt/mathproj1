# Complete 2-isogeny descent for the Peschmann minus factor at s=2/7

Date: 2026-12-12

## Result

For \((a,b)=(2,7)\), the two isogenous curves are
\[
E:y^2=x(x-2809)(x-2025)
=x^3-4834x^2+5688225x,
\]
\[
E':y^2=x(x+64)(x+9604)
=x^3+9668x^2+614656x.
\]
Their complete rational Kummer images are
\[
\alpha_E(E(\mathbb Q))=\{1,53\},\qquad
\alpha_{E'}(E'(\mathbb Q))=\{1,-1\}.
\]
Thus
\[
\boxed{\operatorname{rank}E(\mathbb Q)=0.}
\]

The calculation also corrects the earlier informal statement that the E-side class 15 survived local testing: it is excluded modulo 16.

## 1. E-side descent

Here \(B=(53\cdot45)^2=2385^2\), so the signed squarefree Kummer candidates are supported on \(3,5,53\). Since the real locus of E has \(x\geq0\), only
\[
1,3,5,15,53,159,265,795
\]
need be considered.

For each candidate \(\delta\), the quartic is
\[
N^2=\delta U^4-4834U^2V^2+\frac{5688225}{\delta}V^4,
\qquad \gcd(U,V)=1. \tag{1}
\]

### Classes 3, 5, 159, 265: modulo 7

For each of these four classes, direct reduction of the right side of (1) modulo 7, over all nonzero pairs \((U,V)\pmod7\), gives the residue set
\[
\{3,5,6\}.
\]
The square residues modulo 7 are \(\{0,1,2,4\}\), so none of these four classes is represented.

### Class 15: modulo 16

For \(\delta=15\), equation (1) becomes
\[
N^2=15U^4-4834U^2V^2+379215V^4.
\]
Modulo 16 the coefficients are \(15,14,15\). For primitive \((U,V)\), if exactly one coordinate is even, the right side is 7 or 15 modulo 16; if both are odd, it is 12 modulo 16. None is a square modulo 16. Thus class 15 is excluded.

### Class 795

Since \(795=15\cdot53\), and class 53 is represented below, representation of class 795 would imply representation of class 15 by the homomorphism property of the Kummer map. Hence 795 is excluded.

### Classes 1 and 53 occur

Class 1 is the identity class. The standard rational order-four point is
\[
P=(d(a+b)^2,\;2abd(a+b)^2)
=(4293,120204)\in E(\mathbb Q).
\]
Its x-coordinate is \(4293=53\cdot81\), so it represents class 53. Therefore
\[
\alpha_E(E(\mathbb Q))=\{1,53\}.
\]

## 2. E'-side descent

Here
\[
B'=64\cdot9604=784^2=2^8 7^4.
\]
The signed squarefree candidates are
\[
\pm1,\ \pm2,\ \pm7,\ \pm14.
\]

The 2-adic lemma for the dual curve excludes every even class because \(v_2(ab)=1\).

For \(\delta=7\) and \(\delta=-7\), the Kummer quartic is
\[
N^2=\delta U^4+9668U^2V^2+\frac{614656}{\delta}V^4.
\]
Modulo 5, for either \(\delta=7\) or \(\delta=-7\), the right-side residue set over nonzero pairs \((U,V)\pmod5\) is
\[
\{2,3\}.
\]
Neither residue is a square modulo 5. Thus both odd nontrivial candidates are excluded.

Class 1 is represented by the identity, and class \(-1\) is represented by the rational 2-torsion point \((-64,0)\). Consequently
\[
\alpha_{E'}(E'(\mathbb Q))=\{1,-1\}.
\]

## 3. Rank

The standard 2-isogeny descent formula yields
\[
2^r=
\frac{|\alpha_E(E(\mathbb Q))|\,
|\alpha_{E'}(E'(\mathbb Q))|}{4}
=\frac{2\cdot2}{4}=1.
\]
Therefore \(r=0\).

## 4. What this example adds

The \(s=2/7\) case is now a third complete rank-zero descent, following \(s=2\) and \(s=2/3\), while \(s=2/5\) has rank one. The pattern is therefore not uniform rank zero. The useful structural feature in this example is that different local primes eliminate different squareclasses: modulo 7 on one isogeny side, modulo 16 for the remaining class 15, and modulo 5 on the dual side.

This remains a statement about the elliptic factor. It does not by itself determine the genus-five rational points or solve the perfect cuboid problem.
