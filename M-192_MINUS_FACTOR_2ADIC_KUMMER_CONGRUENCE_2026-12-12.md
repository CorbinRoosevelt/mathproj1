# M-192: a uniform 2-adic congruence on the minus-factor Kummer image

**Date:** 2026-12-12

## Statement

Let (a,b) be coprime integers of opposite parity, and set
[
d=a^2+b^2,qquad e=a^2-b^2.
]
Then (d,e) are odd. Consider
[
E:quad Y^2=X(X-d^2)(X-e^2).
]
A squarefree signed Kummer representative (delta) for the standard 2-isogeny descent is supported on the squarefree divisors of (de). Its covering quartic is
[
N^2=delta U^4-(d^2+e^2)U^2V^2
       +rac{d^2e^2}{delta}V^4,
	ag{1}
]
with coprime integers (U,V).

**Theorem.** If (1) has a rational point, then
[
oxed{deltaequiv1pmod4.}
]
More precisely, if at least one of (U,V) is even, then
[
deltaequiv1pmod8.
]

## Proof

Since (d,e) are odd, (delta) is odd. We may take (U,V,N) integral and primitive in the homogeneous quartic model. Also
[
d^2+e^2equiv2pmod8,qquad d^2e^2equiv1pmod8.
]

### Case 1: at least one of (U,V) is even

Primitivity means exactly one of (U,V) is even.

If (V) is even, then modulo (8), equation (1) gives
[
N^2equivdelta U^4equivdeltapmod8.
]
An odd square is (1mod8), so (deltaequiv1mod8).

If (U) is even, then modulo (8),
[
N^2equivrac{d^2e^2}{delta}V^4
equivdelta^{-1}pmod8.
]
Thus (delta^{-1}equiv1mod8), equivalently (deltaequiv1mod8).

### Case 2: (U,V) are both odd

Odd squares modulo (16) are (1) or (9). Hence
[
(d^2+e^2,d^2e^2)equiv(2,1)pmod{16}
]
or
[
(d^2+e^2,d^2e^2)equiv(10,9)pmod{16}.
]
Also (U^4equiv V^4equiv1pmod{16}), while (U^2V^2equiv1) or (9pmod{16}). Write (w=U^2V^2mod16), so (win{1,9}). The right side of (1) is congruent to
[
delta-Aw+Bdelta^{-1}pmod{16},
]
where ((A,B)) is either ((2,1)) or ((10,9)).

For each of these two pairs, checking the eight odd residues (deltamod16) and the two values (w=1,9), the displayed residue belongs to the square classes ({0,1,4,9}mod16) only when (deltaequiv1mod4). This is a finite residue check and proves the theorem. (square)

## Consequence with the odd-prime obstruction

The separate odd-prime local obstruction shows that no prime (pequiv3mod4) can divide a soluble (delta). M-192 adds the independent signed congruence condition (deltaequiv1mod4).

Thus the first-isogeny Kummer image is restricted simultaneously by:
1. every odd prime factor of (delta) is (1mod4);
2. the signed squarefree representative satisfies (deltaequiv1mod4).

This does not determine the image and does not prove rank zero. The (1mod4) prime factors still require further analysis.

## Scope note

The congruence is a necessary condition on the first 2-isogeny Kummer image for this family. It is not a statement about the dual-isogeny image, and it does not by itself give a rank bound.
