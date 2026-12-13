# Peschmann s=4: a rigorous gcd reduction for the d=2 quartic covering

Date: 2026-12-13

## Scope and status

This note proves a sharper elementary reduction for the (d=2) quartic covering arising in the second 2-isogeny descent on the dual curve. It does **not** prove that the covering has no rational point, does not determine the Mordell--Weil rank of (E_A''), and does not improve the established rank upper bound.

The companion script `scripts/peschmann_s4_d2_covering_audit.py` verifies the algebraic identities and performs a bounded primitive integer search. The proof below is independent of the search.

## 1. The covering and its factorisation

The (d=2) covering is
[
N^2=2(U^2-960V^2)(U^2+98V^2).
]
Put
[
X=U^2-960V^2,qquad Y=U^2+98V^2.
]
Then
[
N^2=2XY,qquad Y-X=1058V^2=2cdot23^2V^2.
]

A rational point can be represented by coprime integers (U,V), not both zero, after clearing denominators in the weighted homogeneous equation. Since the right side is then an integer and is a rational square, (N) is an integer as well.

The case (V=0) gives (N^2=2U^4), impossible for nonzero (U). Thus (V
e0).

## 2. The prime 23 divides neither factor

Modulo 23,
[
960equiv11,qquad 98equiv6,
]
so
[
Xequiv U^2-11V^2equiv U^2+12V^2pmod{23},
]
and
[
Yequiv U^2+6V^2pmod{23}.
]
Correction: (960equiv 11), hence (-960equiv12), while (98equiv6). These residues are **not equal**. The relevant common-divisor argument uses (Y-X=1058V^2), and (1058equiv0pmod{23}), so the correct residue check is:
[
1058=2cdot23^2,quad
960+98=1058,
]
and (960equiv-98pmod{23}). Since (98equiv6), (-960equiv6). Therefore
[
Xequiv Yequiv U^2+6V^2pmod{23}.
]
Also (-6equiv17pmod{23}), and 17 is a quadratic nonresidue modulo 23:
[
17^{11}equiv-1pmod{23}.
]
If (23mid X) (equivalently (23mid Y)), then (U^2+6V^2equiv0). If (23
mid V), this would make ((U/V)^2equiv-6equiv17), impossible. If (23mid V), then (23mid U), contradicting (gcd(U,V)=1).

Hence
[
oxed{23
mid X Y.}
]

## 3. No odd prime divides both factors

Suppose an odd prime (p
e23) divides both (X) and (Y). It divides
[
Y-X=2cdot23^2V^2,
]
so (pmid V). But then (Xequiv U^2pmod p), giving (pmid U), contrary to (gcd(U,V)=1).

Thus (X,Y) have no common odd prime divisor.

For any odd prime (p), the equation (N^2=2XY) says (v_p(X)+v_p(Y)) is even. Since (p) cannot divide both factors, every odd-prime valuation of each factor is even. Together with (23
mid XY), this proves that the odd parts of (X) and (Y) are squares.

## 4. The 2-adic condition forces the squareclass pattern

If (U) were odd, then (X,Y) would both be odd, so (v_2(2XY)=1), impossible for a square. Therefore (U) is even and, by coprimality, (V) is odd. Both (X,Y) are then even.

Since
[
Y-X=2cdot23^2V^2
]
has 2-adic valuation exactly 1, we have
[
min(v_2(X),v_2(Y))=1.
]
Also (v_2(X)+v_2(Y)) is odd, because (N^2=2XY). Thus exactly one of (X,Y) has odd 2-adic valuation, and the other has even 2-adic valuation.

Now
[
Y=U^2+98V^2equiv U^2+2pmod8.
]
If (Uequiv2pmod4), then (Yequiv6pmod8). Since (v_2(Y)=1) in this case (the minimum valuation is 1), its odd part is (3pmod4), which cannot be a square in (mathbb Q_2). Therefore (4mid U).

It follows that (Yequiv2pmod8), so (v_2(Y)=1) and its odd part is a 2-adic square. Hence (Y=2s^2) for an integer (s). Since the odd valuations of (X) are all even and its 2-adic valuation is even, (X=r^2) for an integer (r).

We have proved the following necessary condition for a rational point:
[
oxed{U^2-960V^2=r^2,qquad U^2+98V^2=2s^2.}
]

Moreover (4mid U). Writing (U=4u) and (r=4r_0), the equations become
[
oxed{r_0^2=u^2-60V^2,qquad s^2=8r_0^2+529V^2,}
]
with (gcd(u,V)=1) and (V) odd.

This is the main proved reduction.

## 5. What it does and does not establish

It replaces the unrestricted quartic by a simultaneous pair of quadratic-form equations with strong coprimality and parity restrictions. In particular, the prime 23 disappears entirely from the gcd/squarefree support of the two factors.

It does **not** yet show that this simultaneous system has no integer solutions. A proof of insolubility would require a further global argument; local congruences alone cannot settle a covering already known to represent a locally soluble Selmer class.

The companion bounded search checks primitive (0le U,Vle1000) for (d=2,3,5). It finds no points in that box. This is explicitly computational evidence only.

## 6. A further descent-shaped reformulation

The two equations imply
[
(u-r_0)(u+r_0)=60V^2
]
and
[
(s-23V)(s+23V)=8r_0^2.
]
These factorizations may support a second gcd squeeze. Note that
[
gcd(u-r_0,u+r_0)mid 2u,quad
gcd(u,r_0)mid60,
]
and (gcd(u,V)=1). The exceptional primes in the first factorization are therefore restricted to (2,3,5). This is a concrete next step, but no infinite descent has yet been completed.

## 7. References and computational route

The Magma handbook documents `TwoPowerIsogenyDescentRankBound(E,T)`, a higher 2-power isogeny descent using Cassels--Tate and quadratic-form refinements. It is designed for exactly the situation where ordinary 2-isogeny descent leaves a rank bound. See the Magma handbook, “Higher 2-power Isogeny Descents”:
https://docs magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/mordell-weil.html

That is a more principled next computational target than inventing a class-group obstruction. The apparent relation with (mathbb Q(sqrt{-30})) remains an observation; this note makes no class-field-theoretic claim.
