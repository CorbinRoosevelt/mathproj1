# Dual 2-isogeny: exclusion of even Kummer classes when v2(ab)=1

Date: 2026-12-12

## Setup

Let a,b be coprime integers of opposite parity, and consider
\[
E':Y^2=X(X+4a^4)(X+4b^4).
\]
The standard 2-isogeny Kummer quartics are
\[
N^2=\delta U^4+4(a^4+b^4)U^2V^2+
\frac{16a^4b^4}{\delta}V^4,                 \tag{1}
\]
where \(\delta\) is a signed squarefree divisor supported on the primes dividing \(2ab\), and \(\gcd(U,V)=1\).

This note proves a restriction on the even classes in the case \(v_2(ab)=1\). It does not determine the odd classes or the full Kummer image.

## Proposition

Assume \(v_2(ab)=1\). No even signed squarefree class \(\delta\) is represented by (1).

Equivalently, every locally soluble (and hence every globally soluble) Kummer class for this dual is odd.

## Proof

Write \(\delta=2d\), where \(d\) is odd (it may be negative), and put \(S=a^4+b^4\). Since a,b have opposite parity and \(v_2(ab)=1\),
\[
S\equiv1\pmod8,\qquad v_2(a^4b^4)=4.
\]
Suppose (1) has a primitive integral solution.

First, U must be even. If U is odd and V is even, the right side of (1) is congruent to \(2d\pmod8\), which is 2 or 6. If U,V are both odd, it is congruent to \(2d+4S\pmod8\), again 2 or 6. Both are nonsquares modulo 8. Primitivity then gives V odd.

Put U=2u. Dividing (1) by 16 gives
\[
(N/4)^2=2d u^4+S u^2V^2+\frac{a^4b^4}{2d}.
\]
The last term is divisible by 8. If u were odd, the right side would be congruent to \(2d+1\pmod8\), hence 3 or 7, impossible for a square. Thus u is even, so \(4\mid U\).

Now write U=4w. Dividing (1) by 64 gives
\[
(N/8)^2=8d w^4+S w^2V^2+\frac{a^4b^4}{8d}.       \tag{2}
\]
The final term has 2-adic valuation exactly 1, so it is congruent to 2 or 6 modulo 8.

If w is even, then \(w^2\equiv0\) or \(4\pmod8\), while \(8dw^4\equiv0\pmod8\). Thus the right side of (2) is either \(2\) or \(6\), or \(4+2\) or \(4+6\), modulo 8; in every case it is 2 or 6, not a square.

If w is odd, then V is odd, \(8dw^4\equiv0\pmod8\), and \(S w^2V^2\equiv1\pmod8\). The right side is then 3 or 7 modulo 8, also not a square.

This contradiction proves the proposition. The argument is unchanged for negative d, since an odd inverse modulo 8 is still odd and twice it is 2 or 6 modulo 8. \(\square\)

## Scope and next question

The result removes every even class \(\delta\) from the dual Kummer image when the even member of \(\{a,b\}\) has exactly one factor of 2. Odd classes supported on the odd member's prime divisors remain possible; this proposition does not rule them out, and it does not imply a rank statement for \(E'\) or for the original factor.

A natural next test is the concrete family \((a,b)=(2,b)\) with b odd, where the even classes are eliminated uniformly and the remaining odd classes can be tested prime by prime.
