# Peschmann s=4: rigorous gcd reduction for the d=2 quartic covering

Date: 2026-12-13

## Scope and status

This note proves a sharper elementary reduction for the d=2 quartic covering arising in the second 2-isogeny descent on the dual curve. It does **not** prove that the covering has no rational point, does not determine the Mordell--Weil rank of E_A'', and does not improve the established rank upper bound.

The companion script `scripts/peschmann_s4_d2_covering_audit.py` verifies the algebraic identities and performs a bounded primitive integer search. The proof below is independent of the search.

## 1. The covering and its factorisation

The d=2 covering is

    N^2 = 2 (U^2 - 960 V^2)(U^2 + 98 V^2).

Put

    X = U^2 - 960 V^2,       Y = U^2 + 98 V^2.

Then

    N^2 = 2XY,       Y - X = 1058 V^2 = 2 * 23^2 * V^2.

A rational point can be represented by coprime integers U,V, not both zero, after clearing denominators in the weighted homogeneous equation. Since the right side is then an integer and is a rational square, N is an integer as well.

The case V=0 gives N^2=2U^4, impossible for nonzero U. Thus V is nonzero.

## 2. The prime 23 divides neither factor

Modulo 23, we have 960 = 17 and 98 = 6. Hence

    X = U^2 - 960 V^2 = U^2 + 6 V^2  (mod 23),
    Y = U^2 + 98 V^2 = U^2 + 6 V^2  (mod 23).

Also -6 = 17 (mod 23), and 17 is a quadratic nonresidue modulo 23, since

    17^11 = -1 (mod 23).

If 23 divides X (equivalently Y), then U^2+6V^2=0 modulo 23. If 23 does not divide V, this would make (U/V)^2=17, impossible. If 23 divides V, then 23 divides U, contradicting gcd(U,V)=1.

Therefore

    23 does not divide X or Y.

## 3. No odd prime divides both factors

Suppose an odd prime p divides both X and Y. It divides

    Y-X = 2 * 23^2 * V^2,

so p divides V (the p=23 case has already been excluded). But then X = U^2 modulo p, giving p divides U, contrary to gcd(U,V)=1.

Thus X,Y have no common odd prime divisor.

For any odd prime p, N^2=2XY says v_p(X)+v_p(Y) is even. Since p cannot divide both factors, every odd-prime valuation of each factor is even. Together with 23 not dividing XY, this proves that the odd parts of X and Y are squares.

## 4. The 2-adic condition forces the squareclass pattern

If U were odd, then X,Y would both be odd, so v_2(2XY)=1, impossible for a square. Therefore U is even and, by coprimality, V is odd. Both X,Y are then even.

Since Y-X=2*23^2*V^2 has 2-adic valuation exactly 1, we have

    min(v_2(X),v_2(Y))=1.

Also v_2(X)+v_2(Y) is odd, because N^2=2XY. Thus exactly one of X,Y has odd 2-adic valuation, and the other has even 2-adic valuation.

Now

    Y = U^2 + 98V^2 = U^2 + 2 (mod 8).

If U=2 modulo 4, then Y=6 modulo 8. In particular v_2(Y)=1, and Y/2=3 modulo 4. But every odd prime valuation of Y is even, so Y/2 is an integer square; an odd square is 1 modulo 4. Contradiction.

Therefore 4 divides U. It follows that Y=2 modulo 8, so v_2(Y)=1. Since the odd valuations of Y are all even, Y=2s^2 for an integer s. Since the odd valuations of X are all even and its 2-adic valuation is even, X=r^2 for an integer r.

We have proved the necessary condition

    U^2 - 960V^2 = r^2,
    U^2 + 98V^2 = 2s^2.

Moreover 4 divides U. Writing U=4u and r=4r0 gives

    r0^2 = u^2 - 60V^2,
    s^2  = 8r0^2 + 529V^2,

with gcd(u,V)=1 and V odd.

This is the main proved reduction.

## 5. What it does and does not establish

It replaces the unrestricted quartic by a simultaneous pair of quadratic-form equations with strong coprimality and parity restrictions. In particular, the prime 23 disappears entirely from the gcd/squarefree support of the two factors.

It does **not** yet show that this simultaneous system has no integer solutions. A proof of insolubility would require a further global argument; local congruences alone cannot settle a covering already known to represent a locally soluble Selmer class.

The companion bounded search checks primitive 0<=U,V<=1000 for d=2,3,5. It finds no points in that box. This is explicitly computational evidence only.

## 6. A further descent-shaped reformulation

The two equations imply

    (u-r0)(u+r0) = 60V^2,
    (s-23V)(s+23V) = 8r0^2.

These factorizations may support a second gcd squeeze. Note that gcd(u-r0,u+r0) divides 2u, gcd(u,r0) divides 60, and gcd(u,V)=1. The exceptional primes in the first factorization are therefore restricted to 2,3,5. This is a concrete next step, but no infinite descent has yet been completed.

## 7. References and computational route

The Magma handbook documents TwoPowerIsogenyDescentRankBound(E,T), a higher 2-power isogeny descent using Cassels--Tate and quadratic-form refinements. It is designed for exactly the situation where ordinary 2-isogeny descent leaves a rank bound. See the Magma handbook, “Higher 2-power Isogeny Descents”:

https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/mordell-weil.html

That is a more principled next computational target than inventing a class-group obstruction. The apparent relation with Q(sqrt(-30)) remains an observation; this note makes no class-field-theoretic claim.
