# Complete 2-isogeny descent at (a,b)=(2,5): rank one

Date: 2026-12-12

## Result

For \(a=2,b=5\), the minus factor and its 2-isogenous curve are
\[
E:y^2=x(x-441)(x-841)=x^3-1282x^2+370881x,
\]
\[
E':y^2=x(x+64)(x+2500)=x^3+2564x^2+160000x.
\]
Their complete rational Kummer images are
\[
\alpha_E(E(\mathbb Q))=\{1,29\},\qquad
\alpha_{E'}(E'(\mathbb Q))=\{1,-1,5,-5\}.
\]
It follows that
\[
\boxed{\operatorname{rank}E(\mathbb Q)=1.}
\]

This is the first tested example in this sequence with positive rank. It rules out extrapolating a rank-zero pattern from the \(s=2\) and \(s=2/3\) cases.

## 1. The E descent

Here \(A=-1282\), \(B=370881=609^2\). The Kummer candidates are signed squarefree divisors supported on \(3,7,29\). The real locus forces \(x\geq0\), so only
\[
1,3,7,21,29,87,203,609
\]
remain.

The quartic for a candidate \(\delta\) is
\[
N^2=\delta U^4-1282U^2V^2+\frac{370881}{\delta}V^4,
\qquad \gcd(U,V)=1. \tag{1}
\]

### Modulo 5

For each \(\delta=3,7,87,203\), direct reduction of (1) modulo 5 gives the right-side residue set \(\{2,3\}\) for nonzero pairs \((U,V)\pmod5\). Neither is a square modulo 5. These four classes are excluded.

### Modulo 9

For \(\delta=21\), the quartic becomes
\[
N^2\equiv 3U^4+5U^2V^2+3V^4\pmod9.
\]
Primitivity means \(U,V\) are not both divisible by 3. If exactly one is divisible by 3, the right side is 3 modulo 9. If both are units, their squares modulo 9 lie in \(\{1,4,7\}\); enumerating these nine pairs gives right-side residues \(\{2,5,8\}\). Thus the complete residue set is \(\{2,3,5,8\}\), disjoint from the square residues \(\{0,1,4,7\}\). Hence class 21 is excluded.

Class 609 is excluded as well: the Kummer map is a homomorphism into \(\mathbb Q^\times/\mathbb Q^{\times2}\), and \(609=21\cdot29\). Since class 29 is represented, representation of 609 would imply representation of 21.

The classes 1 and 29 do occur. In particular,
\[
P=(1421,28420)\in E(\mathbb Q),\qquad 1421=29\cdot7^2.
\]
Therefore
\[
\alpha_E(E(\mathbb Q))=\{1,29\}.
\]

## 2. The E' descent

Since \(B'=160000=400^2=2^8 5^4\), the candidate classes are
\[
\pm1,\ \pm2,\ \pm5,\ \pm10.
\]
The dual-curve 2-adic obstruction proved in the companion note excludes every even class because \(v_2(ab)=1\).

The remaining four classes all occur:
- \(1\) is the identity class;
- \(-1\) is represented by \((-64,0)\);
- \(5\) is represented by
  \[
  Q'=(125,7875)\in E'(\mathbb Q),\qquad 125=5\cdot5^2;
  \]
- \(-5\) follows from the homomorphism property, as the product of the classes \(-1\) and \(5\).

For a direct check,
\[
125(125+64)(125+2500)=7875^2.
\]
Thus
\[
\alpha_{E'}(E'(\mathbb Q))=\{1,-1,5,-5\}.
\]

## 3. Rank and an independent non-torsion point

The standard 2-isogeny descent formula gives
\[
2^r=\frac{|\alpha_E(E(\mathbb Q))|\,
|\alpha_{E'}(E'(\mathbb Q))|}{4}
=\frac{2\cdot4}{4}=2.
\]
Hence \(r=1\).

There is also an explicit non-torsion point on E:
\[
Q=(121,5280)\in E(\mathbb Q).
\]
Good reduction gives
\[
\#E(\mathbb F_{13})=\#E(\mathbb F_{17})=16,
\]
so the rational torsion subgroup has order dividing 16. The reduction of Q modulo 13 has order 9. Since 13 is a good prime and the torsion order is prime to 13, reduction is injective on the torsion subgroup; Q therefore cannot be torsion. This independently confirms \(r\geq1\), consistent with the descent calculation.

## 4. Interpretation

The first two test cases had rank zero; this one has rank one. The local sieve is still effective, but the outcome is not a uniform collapse to the order-four subgroup. In particular, the dual Kummer image acquires the additional classes \(\pm5\), represented by an explicit rational point.

This does not prove a general rank formula and does not settle the genus-five curve. It does give a concrete change of arithmetic behavior inside the family and a fully determined pair of Kummer images at \(s=2/5\).
