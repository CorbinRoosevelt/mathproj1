# M-192: a uniform 2-adic congruence on the minus-factor Kummer image

**Date:** 2026-12-13 (proof audited and sharpness added)

## Statement

Let \(a,b\) be coprime integers of opposite parity, and put
\[
d=a^2+b^2,\qquad e=a^2-b^2.
\]
Then \(d,e\) are odd. Consider
\[
E:\quad Y^2=X(X-d^2)(X-e^2).
\]
For the standard 2-isogeny descent, a squarefree signed Kummer representative \(\delta\) is supported on the squarefree divisors of \(de\). Its covering quartic is
\[
N^2=\delta U^4-(d^2+e^2)U^2V^2
       +\frac{d^2e^2}{\delta}V^4,\tag{1}
\]
where \(U,V\in\mathbb Z\) may be taken coprime.

**Theorem.** If (1) has a rational point, then
\[
\boxed{\delta\equiv1\pmod4.}
\]
More precisely, if at least one of \(U,V\) is even, then
\[
\boxed{\delta\equiv1\pmod8.}
\]

## Proof

Because \(d,e\) are odd, \(\delta\) is odd. Clear denominators and take \(U,V\) coprime; then \(N\) is an integer. We have
\[
d^2+e^2\equiv2\pmod8,\qquad d^2e^2\equiv1\pmod8.
\]

### Case 1: one of \(U,V\) is even

Coprimality means exactly one is even.

If \(V\) is even, reducing (1) modulo 8 gives
\[
N^2\equiv\delta U^4\equiv\delta\pmod8.
\]
Since \(N\) is odd, \(N^2\equiv1\pmod8\), so \(\delta\equiv1\pmod8\).

If \(U\) is even, then
\[
N^2\equiv\frac{d^2e^2}{\delta}V^4
\equiv\delta^{-1}\pmod8.
\]
Again the left side is 1 modulo 8, hence \(\delta^{-1}\equiv1\pmod8\), and therefore \(\delta\equiv1\pmod8\).

### Case 2: \(U,V\) are both odd

Every odd square modulo 16 is 1 or 9. Consequently the coefficient pair
\[
(A,B):=(d^2+e^2,d^2e^2)
\]
is either \((2,1)\) or \((10,9)\) modulo 16. Also
\[
U^4\equiv V^4\equiv1\pmod{16},\qquad
w:=U^2V^2\in\{1,9\}\pmod{16}.
\]
Thus the right side of (1) is
\[
\delta-Aw+B\delta^{-1}\pmod{16}.
\]
The complete residue check is:

| \(\delta\bmod16\) | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| RHS mod 16, for either \((A,B)\) and either \(w\) | 0 | 12 | 0 | 12 | 0 | 12 | 0 | 12 |

The square residues modulo 16 are \(0,1,4,9\). The residue 12 is not a square. Therefore \(\delta\) must be 1 modulo 4, proving the theorem. \(\square\)

## Sharpness: the modulo-eight conclusion cannot be made unconditional

Take \((a,b)=(1,2)\). Then \(d=5\), \(e=-3\), and \(de=-15\). The allowed squarefree divisor \(\delta=5\) gives
\[
N^2=5U^4-34U^2V^2+45V^4.
\]
At \((U,V,N)=(1,1,4)\), this is the exact identity
\[
16=5-34+45.
\]
Thus the covering has a rational point with \(\delta=5\equiv5\pmod8\). So the uniform conclusion \(\delta\equiv1\pmod4\) is sharp: modulo 8, the odd-coordinate branch genuinely permits the class 5.

## Consequence with the odd-prime obstruction

The separate odd-prime local obstruction excludes every prime \(p\equiv3\pmod4\) from the support of a soluble \(\delta\). Combining it with this theorem, every soluble first-isogeny class has:
1. no odd prime factor congruent to 3 modulo 4; and
2. signed representative \(\delta\equiv1\pmod4\).

This still allows products of primes congruent to 1 modulo 4, and it does not determine the first-isogeny image or prove rank zero. The dual-isogeny image is not addressed.

## Scope

This is a necessary local condition on the first 2-isogeny Kummer image for the displayed minus-factor family. It is not a rank computation and is not a global perfect-cuboid obstruction.
