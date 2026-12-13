# The next test case: local descent sieve at (a,b)=(2,5)

Date: 2026-12-12

## Curves and candidate classes

For coprime opposite-parity parameters \(a=2,b=5\), one has
\[
d=a^2+b^2=29,\qquad e=a^2-b^2=-21.
\]
The Peschmann minus factor and its 2-isogenous curve are
\[
E:y^2=x(x-441)(x-841)
=x^3-1282x^2+370881x,
\]
\[
E':y^2=x(x+64)(x+2500)
=x^3+2564x^2+160000x.
\]

For E, \(B=370881=609^2\), so the signed squarefree Kummer candidates are supported on \(3,7,29\). The real locus forces \(x\geq0\), leaving
\[
1,3,7,21,29,87,203,609.
\]
The standard order-four point
\[
P=(1421,28420)
\]
has \(x=29\cdot 7^2\), so class 29 is represented. The identity gives class 1.

For E', \(B'=160000=400^2=2^8 5^4\), so the candidates are
\[
\pm1,\ \pm2,\ \pm5,\ \pm10.
\]
Since \(v_2(ab)=1\), the previously proved 2-adic obstruction excludes every even class. The class 1 occurs, and \(-1\) is represented by the 2-torsion point \((-64,0)\).

## Explicit local sieve on E

The Kummer quartic is
\[
N^2=\delta U^4-1282U^2V^2+\frac{370881}{\delta}V^4.
\]
For each of \(\delta=3,7,87,203\), reduction modulo 5 gives the same set of right-hand residues for nonzero pairs \((U,V)\pmod5\):
\[
\{2,3\}.
\]
Neither residue is a square modulo 5. Hence these four classes are excluded.

The remaining candidate classes after this test are
\[
1,21,29,609.
\]
The classes 1 and 29 are represented. This elementary sieve does not decide 21 or 609.

## Explicit local sieve on E'

The Kummer quartic is
\[
N^2=\delta U^4+2564U^2V^2+\frac{160000}{\delta}V^4.
\]
The even classes \(\pm2,\pm10\) are excluded by the 2-adic lemma for the dual curve when \(v_2(ab)=1\). The odd candidates \(\pm5\) are not excluded by the simple modulo-5 test: modulo 5, the quartic right side reduces to \(4U^2V^2\), which is always a square residue.

Thus the remaining candidates are
\[
1,-1,5,-5,
\]
with 1 and -1 represented. This calculation does not prove that either 5 or -5 is locally soluble over \(\mathbb Q_5\), much less globally soluble; it only records that this particular residue test does not exclude them.

## What this tells us

The \(s=2\) and \(s=2/3\) cases both had complete rank-zero descents. The \((2,5)\) case does not collapse under the same elementary tests. There are unresolved candidate classes on both sides of the isogeny.

No rank claim is made here. In particular, local survival is not the same as global representability, and a class surviving several finite-field tests is not evidence that it belongs to the rational Kummer image. The next real task is to decide these residual classes by a stronger local analysis or a global argument, rather than to infer a general theorem from the first two examples.
