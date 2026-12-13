# Complete 2-isogeny descent for the Peschmann minus factor at s=2/3

Date: 2026-12-12

## Result

For \((a,b)=(2,3)\), so \(s=a/b=2/3\), the Peschmann minus factor is
\[
E:y^2=x(x-25)(x-169)=x^3-194x^2+4225x.
\]
Its standard 2-isogenous curve is
\[
E':y^2=x(x+64)(x+324)=x^3+388x^2+20736x.
\]
The full rational Kummer images are
\[
\alpha_E(E(\mathbb Q))=\{1,13\},\qquad
\alpha_{E'}(E'(\mathbb Q))=\{1,-1\}.
\]
Therefore the 2-isogeny rank formula gives \(\operatorname{rank}E(\mathbb Q)=0\).

This proves a rank statement for this elliptic factor only; it is not a determination of the genus-five rational points.

## 1. The E descent

For \(y^2=x^3+Ax^2+Bx\), here \(A=-194\), \(B=4225=65^2\). The Kummer classes are signed squarefree divisors of \(B\):
\[
\delta\in\{\pm1,\pm5,\pm13,\pm65\}.
\]
For real points, \(x(x-25)(x-169)\geq0\) forces \(x\geq0\). Thus negative classes do not occur.

The quartic for a candidate positive class is
\[
N^2=\delta U^4-194U^2V^2+\frac{4225}{\delta}V^4,
\qquad \gcd(U,V)=1. \tag{1}
\]
For \(\delta=5\) or \(65\), reduce modulo 3. Since
\[
-194\equiv1,\quad 5\equiv65\equiv2,\quad
4225/5=845\equiv2,\quad4225/65=65\equiv2\pmod3,
\]
the right side of (1) is
\[
2U^4+U^2V^2+2V^4\equiv2\pmod3
\]
for every nonzero pair \((U,V)\pmod3\). (If exactly one coordinate is nonzero, its fourth-power term is 2; if both are nonzero, the sum is \(2+1+2=2\).) Since the only square residues modulo 3 are 0 and 1, these classes are impossible.

The class 1 occurs, and the class 13 is represented by the rational point
\[
P=(325,3900)\in E(\mathbb Q),
\]
whose x-coordinate has squareclass 13. Indeed \(325=13\cdot5^2\), and
\[
325(325-25)(325-169)=3900^2.
\]
Thus
\[
\alpha_E(E(\mathbb Q))=\{1,13\}.
\]

## 2. The E' descent

The 2-isogenous curve is
\[
E':y^2=x^3+388x^2+20736x.
\]
Its squarefree Kummer candidates are
\[
\delta\in\{\pm1,\pm2,\pm3,\pm6\},
\]
since \(20736=144^2=2^8 3^2\).

The even classes \(\pm2,\pm6\) are excluded by the 2-adic lemma for the dual curve
\[
y^2=x(x+4a^4)(x+4b^4)
\]
when \(v_2(ab)=1\). Here \(a=2,b=3\), so the hypothesis holds.

For \(\delta=\pm3\), the quartic is
\[
N^2=\delta U^4+388U^2V^2+(20736/\delta)V^4.
\]
Modulo 5, the coefficient triples \((\delta,388,20736/\delta)\) reduce to \((3,3,2)\) for \(\delta=3\), and \((2,3,3)\) for \(\delta=-3\). For any nonzero pair \((U,V)\pmod5\), the possible right-side residues are \(\{2,3\}\): if one coordinate is zero, the result is 2 or 3; if both are nonzero, use \(U^4=V^4=1\) and \(U^2V^2\in\{1,4\}\), giving \(3+3+2=3\) or \(3+3\cdot4+2=2\pmod5\). Neither 2 nor 3 is a square modulo 5. Hence \(\pm3\) are impossible.

The class 1 occurs, and \(-1\) is represented by the rational 2-torsion point \((-64,0)\) (its x-coordinate has squareclass \(-1\)). Therefore
\[
\alpha_{E'}(E'(\mathbb Q))=\{1,-1\}.
\]

## 3. Rank

The standard 2-isogeny descent formula gives
\[
2^r=\frac{|\alpha_E(E(\mathbb Q))|\,
|\alpha_{E'}(E'(\mathbb Q))|}{4}
=\frac{2\cdot2}{4}=1.
\]
Consequently
\[
\boxed{\operatorname{rank}E(\mathbb Q)=0.}
\]

## Scope

This is a second complete rank-zero calculation in the Peschmann family, at \(s=2/3\), with both Kummer images determined. Together with the \(s=2\) calculation, it motivates testing whether the same collapse occurs more broadly. Two examples do not establish a general theorem, and the rank-zero result for this elliptic factor alone does not settle the genus-five curve.
