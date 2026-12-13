# Peschmann s=4: two successive gcd squeezes on the d=2 covering

Date: 2026-12-13

## Scope and status

This note proves the reduction from a rational point on the d=2 covering to
the constrained quartic and coupled norm system below. A subsequent
coprime-factor argument, recorded as [M-195](M195_D2_COPRIME_FACTOR_SPLIT_QUARTIC_OBSTRUCTION_2026-12-13.md),
proves that the reduced quartic has no integer solutions. Consequently the
d=2 covering displayed here has no rational point. This closes this
particular covering, but does **not** by itself determine the full
Mordell--Weil rank or prove the perfect-cuboid conjecture.

The companion script scripts/peschmann_s4_d2_covering_audit.py checks the
polynomial identities and performs bounded primitive searches. The proofs
below are independent of the searches.

## 1. The covering

The d=2 covering is

    N^2 = 2 (U^2 - 960 V^2)(U^2 + 98 V^2).

Put

    X = U^2 - 960 V^2,       Y = U^2 + 98 V^2.

Then

    N^2 = 2XY,       Y - X = 1058 V^2 = 2 * 23^2 * V^2.

Represent a rational point by coprime integers U,V, not both zero, after clearing denominators in the weighted homogeneous equation. Since the right side is then an integer and is a rational square, N is an integer. The case V=0 gives N^2=2U^4, impossible for nonzero U. Thus V is nonzero.

## 2. The prime 23 divides neither X nor Y

Modulo 23, 960=17 and 98=6. Hence

    X = U^2 - 960 V^2 = U^2 + 6 V^2 (mod 23),
    Y = U^2 + 98 V^2 = U^2 + 6 V^2 (mod 23).

Also -6=17 (mod 23), and 17 is a quadratic nonresidue, since 17^11=-1 (mod 23).

If 23 divides X (equivalently Y), then U^2+6V^2=0 modulo 23. If 23 does not divide V, this would make (U/V)^2=17, impossible. If 23 divides V, then 23 divides U, contradicting gcd(U,V)=1. Therefore

    23 does not divide XY.

## 3. Odd-prime valuations

If an odd prime p divides both X and Y, then p divides Y-X=2*23^2*V^2. Since p is not 23, p divides V, and then X=U^2 modulo p gives p divides U, a contradiction.

Thus no odd prime divides both X and Y. From N^2=2XY, every odd-prime valuation of each factor is even. Together with 23 not dividing XY, the odd parts of X and Y are squares.

## 4. The 2-adic condition

If U were odd, X,Y would both be odd and v_2(2XY)=1, impossible. Thus U is even and V is odd; both X,Y are even.

Since v_2(Y-X)=1, min(v_2(X),v_2(Y))=1. Also v_2(X)+v_2(Y) is odd.

Now Y=U^2+98V^2=U^2+2 modulo 8. If U=2 modulo 4, then Y=6 modulo 8, so v_2(Y)=1 and Y/2=3 modulo 4. But all odd-prime valuations of Y are even, so Y/2 is an integer square, contradiction. Hence 4 divides U. Then Y=2 modulo 8, so v_2(Y)=1; the odd valuations of Y are even, and therefore Y=2s^2. The valuation parity forces X=r^2.

We have proved

    X = r^2,       Y = 2s^2,       4 divides U.

Write U=4u and r=4r0. Then

    r0^2 = u^2 - 60V^2,
    s^2  = 8r0^2 + 529V^2,

with gcd(u,V)=1 and V odd.

Also X>0: since Y>0 and N^2=2XY, X is nonnegative; X=0 would give U^2=960V^2, impossible for nonzero rational U,V.

## 5. First further gcd squeeze: a,b parametrisation

First, gcd(r0,V)=1: a common prime divisor would divide u by r0^2=u^2-60V^2, contradicting gcd(u,V)=1.

Next, gcd(V,15)=1. If 3 divides V, then 3 does not divide u and r0^2=u^2 modulo 3. The second equation gives s^2=2r0^2 modulo 3, a nonzero nonsquare. If 5 divides V, then 5 does not divide u, r0^2=u^2 modulo 5, and s^2=3r0^2 modulo 5, again a nonsquare.

Modulo 8, r0^2=u^2-4 modulo 8. Thus u is even. If u=0 modulo 4, then r0=2 modulo 4; if u=2 modulo 4, then r0=0 modulo 4. In either case u-r0 and u+r0 are both 2 modulo 4.

Set

    A = (u-r0)/2,       B = (u+r0)/2.

Choose u,r0 positive; since u^2-r0^2=60V^2, we have u>r0 and A,B are positive odd integers. Moreover

    AB = 15V^2.

Any common divisor of A and B divides both u and r0, hence divides 60. Since A,B are odd, only 3 and 5 could divide their gcd. But 3 and 5 each occur to exponent exactly one in AB, because gcd(V,15)=1. Therefore

    gcd(A,B)=1.

It follows that the factors 3 and 5 must occur in different factors, and every other prime exponent is even. Thus, after naming a,b according to which factor carries 3 and which carries 5,

    {A,B} = {3a^2, 5b^2},
    V = ab,

where a,b are positive, odd, coprime, and neither is divisible by 3 or 5.

Consequently

    u = 3a^2 + 5b^2,
    r0^2 = (5b^2 - 3a^2)^2,

and the second equation becomes

    s^2 = 8(5b^2 - 3a^2)^2 + 529a^2b^2
        = 72a^4 + 289a^2b^2 + 200b^4.

This is a substantial reduction: any rational point on the original d=2 covering gives a positive odd coprime pair a,b, with gcd(ab,15)=1, satisfying the displayed quartic-square equation.

## 6. Second gcd squeeze: a pair of coprime squares

We can push the factorisation one step further. Since

    s^2 - (23V)^2 = 8r0^2,

and r0 is nonzero, take s>23V>0 and put

    C = s - 23V,       D = s + 23V.

Both C,D are positive even integers, and

    CD = 8r0^2,       D-C = 46V.

We have gcd(s,V)=1: if a prime divides both, the equation s^2=8r0^2+529V^2 forces it to divide r0 (the prime 2 is impossible since V is odd), contradicting gcd(r0,V)=1.

There is one exceptional prime in the difference D-C=46V, namely 23, so gcd(s,V)=1 alone does not dispose of it. We prove separately that 23 does not divide s. If 23 divides s, then the second equation gives 23|r0. The first then gives u^2 = 60V^2 = 14V^2 (mod 23). Since 14 is a quadratic nonresidue modulo 23, this forces 23|V, and then 23|u, contradicting gcd(u,V)=1. Thus 23 does not divide s.

If an odd prime p divides both C and D, it divides 2s=C+D. For p=23 this contradicts 23 not dividing s. For p≠23, it also divides D-C=46V, hence V, and then contradicts gcd(s,V)=1. Therefore gcd(C,D) has no odd prime factor and is a power of 2. Since both are even and D-C has 2-adic valuation exactly 1,

    gcd(C,D)=2.

The odd-prime valuations in CD are all even. Also

    v_2(C)+v_2(D)=3+2v_2(r0)

is odd, while min(v_2(C),v_2(D))=1. Therefore one factor is a square and the other is twice a square:

    {s-23V, s+23V} = {n^2, 2m^2},

where m,n are positive coprime integers, m is odd and n is even.

Comparing sum and difference gives the further necessary conditions

    mn = 2r0 = 2|5b^2-3a^2|,
    |n^2 - 2m^2| = 46V = 46ab.

This is a second, independent factorisation squeeze. At the time this section was written, it was not yet an infinite descent; M-195 subsequently proves the reduced quartic impossible directly, so the coupled system has no solutions either.

## 7. Computation and honest status

The companion script checks the identities and searches:
- primitive U,V with 0<=U,V<=1000 on the d=2,3,5 quartics;
- positive odd coprime a,b<=1000, with 3,5 not dividing ab, on the reduced d=2 quartic.

The searches find no points in those boxes. This is computational evidence only, not a proof of insolubility.

The proved result is the implication from a rational point on the d=2 covering to the constrained system above. The original note did not yet rule out this system. M-195 now does so via the coprime-factor split in Section 12; the full Mordell--Weil rank and the perfect-cuboid conjecture remain separate questions.

## 8. Higher-descent computational route

The Magma handbook documents TwoPowerIsogenyDescentRankBound(E,T), a higher 2-power isogeny descent using Cassels--Tate and quadratic-form refinements. It is designed for cases where ordinary 2-isogeny descent leaves a rank bound:

https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/mordell-weil.html

This is the appropriate computational follow-up. The earlier visual resemblance with the class group of Q(sqrt(-30)) remains only a structural observation; no class-group obstruction is claimed here.


## 7. Congruence consequences of the reduced quartic

The reduced equation is

    s^2 = 72a^4 + 289a^2b^2 + 200b^4,

where a,b are odd and coprime, and neither is divisible by 3 or 5.

Modulo 3, the right side is zero, so 3 divides s.

Modulo 9, using 3|s and the coefficient reductions 72=0, 289=1, 200=2, we obtain

    0 = b^2(a^2 + 2b^2) (mod 9).

Since 3 does not divide b,

    a^2 = 7b^2 (mod 9).

Modulo 5, the equation becomes

    s^2 = 2a^2(a^2+2b^2) (mod 5).

Since a,b are units modulo 5, checking the two nonzero square classes 1 and 4 shows this is a square only if

    a^2 = b^2 (mod 5).

Combining the last two congruences by the Chinese remainder theorem gives

    a^2 = 16b^2 (mod 45).

Equivalently, 45 divides (a-4b)(a+4b). The two factors are odd and coprime: any common odd prime divides both 8b and 2a, hence divides a and b, impossible; their gcd therefore divides 8 and is odd, so it is 1.

Thus the factors a-4b and a+4b are coprime odd integers whose product is divisible by 45. This is an additional exact restriction on any hypothetical rational point. It does not by itself finish the descent.

## 8. Computation and honest status

The companion script checks the identities and searches:
- primitive U,V with 0<=U,V<=1000 on the d=2,3,5 quartics;
- positive odd coprime a,b<=1000, with 3,5 not dividing ab, on the reduced d=2 quartic.

The searches find no points in those boxes. This is computational evidence only, not a proof of insolubility.

The proved result is the implication from a rational point on the d=2 covering to the constrained system above. We have not shown that this system is impossible, so the rank upper bound remains unchanged.

## 9. Higher-descent computational route

The Magma handbook documents TwoPowerIsogenyDescentRankBound(E,T), a higher 2-power isogeny descent using Cassels--Tate and quadratic-form refinements. It is designed for cases where ordinary 2-isogeny descent leaves a rank bound:

https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/mordell-weil.html

This is the appropriate computational follow-up. The earlier visual resemblance with the class group of Q(sqrt(-30)) remains only a structural observation; no class-group obstruction is claimed here.


### Reproducible higher-descent script

A Magma driver is now committed at
scripts/peschmann_s4_eadoubleprime_magma_higher_descent.m. It invokes
TwoPowerIsogenyDescentRankBound on the integral model
y^2=x(x-49)(x-529), using T=(0,0), requests up to six steps, and separately
requests the 4-coverings. It has not been run here; no Magma output or rank
improvement is claimed.

The Magma documentation states that the sixth step is available when one of
the isogenous curves has full rational 2-torsion, as it does here, and that
each step can improve the rank bound by an even integer or leave it unchanged.
It also explains that the global calculations use quadratic forms of ranks
3 and 4 rather than class-group/unit computations. This is a cleaner
computational route than the speculative class-group interpretation.


## 10. The final coupled norm system

The first reduction also gives gcd(5,r0)=gcd(3,r0)=1: modulo 3,
r0^2=u^2 and u is a unit; modulo 5 the same is true. Equivalently this
follows from r0=|5b^2-3a^2| and 3,5 not dividing ab. Since mn=2r0,
neither m nor n is divisible by 3 or 5.

The two equations

    mn = 2|5b^2 - 3a^2|,
    |n^2 - 2m^2| = 46ab

can be read as a coupled product/norm system. In particular,

    Norm_Q(sqrt(2)/Q)(n + m*sqrt(2)) = n^2 - 2m^2 = +/-46ab,

with gcd(m,n)=1, m odd, n even, and 3,5 not dividing mn. The quadratic
ring Z[sqrt(2)] is norm-Euclidean, so this formulation offers a possible
ideal-factorisation/continued-fraction route that is quite different from
the original elliptic-curve coordinates. No contradiction or infinite
descent has yet been extracted from it.


## 11. Larger reproducible bounded search

An optimized C++ search is committed at scripts/peschmann_s4_d2_reduced_search.cpp. Compiled with g++ -O3 -std=c++17 and run with bound 50000, it tested 168,884,071 admissible pairs (a,b) and found zero square values. Here “admissible” means positive odd a,b <= 50000, gcd(a,b)=1, and 3,5 do not divide ab.

This is a materially larger search on the *proved necessary reduced quartic*, not on arbitrary original coordinates. It still does not prove that the quartic has no rational point; a rational point could have larger parameters.


## 12. Subsequent closure of the reduced quartic

The quartic at the end of Section 5 factors as

    s^2 = (9a^2+8b^2)(8a^2+25b^2).

The two factors are coprime: their gcd divides 161 by the linear
combinations 9Q-8P=161b^2 and 25P-8Q=161a^2; neither 7 nor 23 can divide
either factor, by the quadratic-nonresidue checks in M-195. Hence each
factor would have to be a square. If 3 does not divide b, the first factor is 2 modulo 3; if 3 divides
b, coprimality makes the second factor 2 modulo 3. Either case is a
contradiction. See [M-195](M195_D2_COPRIME_FACTOR_SPLIT_QUARTIC_OBSTRUCTION_2026-12-13.md)
for the complete proof and exact finite-field audit. Therefore the d=2
covering in Section 1 has no rational point.


## 13. Hasse-principle failure for the empty covering

Although the d=2 covering has no rational points by M-195, it has points over every completion of Q. The local witnesses at 2,3,5,7,23 and the real place, together with the Hasse bound at all other good primes, are recorded in [M-196](M196_D2_EVERYWHERE_LOCAL_TORSOR_SHA2_2026-12-13.md). Its Jacobian is Y^2=X^3+3448X^2+4477456X, and the torsor gives a nonzero order-two Sha class. This is a Hasse-principle failure for the covering curve, not a perfect-cuboid conclusion.
