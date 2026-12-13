# Complete 2-isogeny descent for the Peschmann minus factor at s=2

Date: 2026-12-12

## Result

For \(s=a/b=2\), take \((a,b)=(2,1)\). The Peschmann minus factor is
\[
E:\quad y^2=x(x-25)(x-9).
\]
Its 2-isogenous curve is
\[
E':\quad y^2=x(x+64)(x+4).
\]
A complete rational 2-isogeny descent gives
\[
\alpha_E(E(\mathbb Q))=\{1,5\},\qquad
\alpha_{E'}(E'(\mathbb Q))=\{1,-1\}.
\]
Consequently \(\operatorname{rank}E(\mathbb Q)=0\).

This is a rank result for this elliptic factor only. It does not by itself determine rational points on the associated genus-five curve.

## 1. Descent on E

Write
\[
E:y^2=x^3-34x^2+225x.
\]
For the standard Kummer map associated with the rational 2-isogeny, the image classes are signed squarefree divisors of \(225\), hence
\[
\delta\in\{\pm1,\pm3,\pm5,\pm15\}.
\]
Every real point of E has \(x\geq0\): the cubic \(x(x-9)(x-25)\) is nonnegative only for \(x\in[0,9]\) or \(x\geq25\). Thus negative Kummer classes cannot occur. It remains to test \(\delta=1,3,5,15\).

The corresponding homogeneous quartic is
\[
N^2=\delta U^4-34U^2V^2+\frac{225}{\delta}V^4,
\qquad \gcd(U,V)=1.                                      \tag{1}
\]
For primitive \(U,V\), direct reduction modulo 16 gives the following sets of possible right-hand residues:

| \(\delta\) | RHS residues modulo 16 | square residues modulo 16 |
|---:|---|---|
| 1 | \(\{0,1,9\}\) | \(\{0,1,9\}\) |
| 3 | \(\{3,11,12\}\) | none |
| 5 | \(\{0,5,13\}\) | \(\{0\}\) |
| 15 | \(\{7,12,15\}\) | none |

Since the square residues modulo 16 are \(0,1,4,9\), the classes 3 and 15 are impossible. The class 1 occurs (the identity class, or the rational 2-torsion). The class 5 is represented by
\[
P=(45,180)\in E(\mathbb Q),
\]
whose x-coordinate has squareclass 5. Therefore
\[
\alpha_E(E(\mathbb Q))=\{1,5\},\quad
|\alpha_E(E(\mathbb Q))|=2.
\]

The residue sets in the table follow by enumerating \(U,V\pmod{16}\) with at least one odd. Equivalently, use \(U^4,V^4\in\{0,1\}\pmod{16}\), and \(U^2,V^2\in\{0,1,4,9\}\pmod{16}\), retaining the primitive parity cases.

## 2. Descent on E'

Here
\[
E':y^2=x^3+68x^2+256x.
\]
The squarefree Kummer classes are supported on the primes dividing \(256\), so the candidates are
\[
\delta\in\{1,-1,2,-2\}.
\]
The even classes \(2,-2\) are excluded by the 2-adic proposition below (with \(v_2(ab)=1\)). The class 1 occurs, and \(-1\) is represented by the rational 2-torsion point \((-4,0)\). Hence
\[
\alpha_{E'}(E'(\mathbb Q))=\{1,-1\},\quad
|\alpha_{E'}(E'(\mathbb Q))|=2.
\]

## 3. The 2-adic exclusion used for E'

The Kummer quartic for \(E'\) is
\[
N^2=\delta U^4+4(a^4+b^4)U^2V^2+
\frac{16a^4b^4}{\delta}V^4.
\]
For \((a,b)=(2,1)\), and more generally whenever \(v_2(ab)=1\), every even squarefree \(\delta=2d\) is impossible.

Indeed, put \(S=a^4+b^4\), so \(S\equiv1\pmod8\) and \(v_2(a^4b^4)=4\). If \(U\) is odd, reduction modulo 8 gives 2 or 6, whether \(V\) is even or odd. Thus \(U=2u\), \(V\) odd. Dividing by 16 gives
\[
(N/4)^2=2du^4+Su^2V^2+\frac{a^4b^4}{2d}.
\]
The last term is 0 modulo 8. If \(u\) were odd the right side would be 3 or 7 modulo 8, so \(4\mid U\). Put \(U=4w\) and divide by 64:
\[
(N/8)^2=8dw^4+Sw^2V^2+\frac{a^4b^4}{8d}.
\]
The final term is 2 or 6 modulo 8. If \(w\) is even, \(w^2\equiv0\) or 4 modulo 8, so the middle term is 0 or 4 and the right side is 2 or 6. If \(w\) is odd, the middle term is 1 and the right side is 3 or 7. All are nonsquares modulo 8. This excludes every even class.

## 4. Rank

For a curve \(y^2=x^3+Ax^2+Bx\) and its standard 2-isogenous curve, the 2-isogeny descent formula is
\[
2^r=\frac{|\alpha_E(E(\mathbb Q))|\,
|\alpha_{E'}(E'(\mathbb Q))|}{4}.
\]
The two image sizes are both 2, so \(2^r=1\) and
\[
\boxed{\operatorname{rank}E(\mathbb Q)=0.}
\]

## Scope

This completes the rational 2-isogeny descent for the minus factor at \(s=2\). It is a useful control case for the proposed general descent programme: both Kummer images have been determined, not merely bounded by local conditions. The result does not establish a general rank-zero theorem, nor does it alone solve the genus-five rational-point problem at \(s=2\).
