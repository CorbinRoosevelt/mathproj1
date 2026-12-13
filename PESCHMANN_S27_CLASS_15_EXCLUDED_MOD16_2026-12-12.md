# The (a,b)=(2,7) candidate class 15 is excluded modulo 16

Date: 2026-12-12

## Correction and result

For \(a=2,b=7\), put
\[
d=a^2+b^2=53,\qquad e=a^2-b^2=-45.
\]
The Peschmann minus factor is
\[
E:y^2=x(x-2809)(x-2025)
=x^3-4834x^2+5688225x.
\]
Its 2-isogeny Kummer quartic for the candidate class \(\delta=15\) is
\[
N^2=15U^4-4834U^2V^2+379215V^4,\qquad \gcd(U,V)=1. \tag{1}
\]

An earlier informal update said that class 15 survived the prime-power checks. That was incorrect: it is already excluded modulo 16.

## Proposition

Equation (1) has no primitive integer solution. Thus the Kummer class \(15\) is not in \(\alpha_E(E(\mathbb Q))\).

## Proof

Reduce (1) modulo 16. The coefficients satisfy
\[
15\equiv15,\qquad -4834\equiv14,\qquad 379215\equiv15\pmod{16}.
\]
Every primitive pair \((U,V)\) has one of the three parity patterns: \(U\) even and \(V\) odd; \(U\) odd and \(V\) even; or both odd.

If \(U\) is even and \(V\) odd, then \(U^4\equiv0\pmod{16}\), \(V^4\equiv1\pmod{16}\), and \(U^2V^2\equiv0\) or \(4\pmod{16}\). Therefore the right side of (1) is
\[
15+14\cdot0=15
\quad\hbox{or}\quad
15+14\cdot4=15+8=7\pmod{16}.
\]
Neither 7 nor 15 is a square modulo 16.

The case \(U\) odd and \(V\) even is symmetric and gives the same two residues.

If both \(U,V\) are odd, then \(U^4\equiv V^4\equiv1\pmod{16}\), and \(U^2V^2\equiv1\) or \(9\pmod{16}\). In either case \(14U^2V^2\equiv14\pmod{16}\). The right side is consequently
\[
15+14+15=44\equiv12\pmod{16},
\]
which is not a square modulo 16.

All primitive parity cases are impossible. Hence (1) has no primitive integral solution. \(\square\)

## Scope

This excludes only the class \(15\) on the E side of the descent. The other candidate classes for this curve still need to be classified before any rank conclusion can be drawn. No statement about the genus-five curve follows from this local obstruction.
