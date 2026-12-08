# 24. Shared hypotenuse divisors: exact gcd/lcm structure

Status: proved elementary consequences of the pairwise-coprime body-triangle scales. This is a structural lemma, not a claimed solution or support bound.

## Setup

For a primitive cuboid let
[
r_4=gcd(x,c,g),quad r_5=gcd(y,b,g),quad r_6=gcd(z,a,g),
]
and
[
h_4=g/r_4,quad h_5=g/r_5,quad h_6=g/r_6.
]
The scales are pairwise coprime and each divides (g).

## Pairwise gcds and lcms

Because (r_4,r_5,r_6) are pairwise coprime divisors of (g),
[
oxed{gcd(h_4,h_5)=g/(r_4r_5),quad
gcd(h_5,h_6)=g/(r_5r_6),quad
gcd(h_6,h_4)=g/(r_6r_4).}
]
For example, at a prime (p), at most one of (r_4,r_5,r_6) has positive valuation. The minimum of the valuations of (g/r_4) and (g/r_5) is therefore (v_p(g)-v_p(r_4)-v_p(r_5)), exactly the valuation of (g/(r_4r_5)).

It follows that
[
oxed{operatorname{lcm}(h_i,h_j)=gquad(i
e j),qquad
gcd(h_4,h_5,h_6)=g/(r_4r_5r_6).}
]

In particular every prime divisor of (g) divides at least two of the three primitive Pythagorean hypotenuses (h_4,h_5,h_6).

## Prime divisors of the space diagonal

Each (h_j) is the hypotenuse of a primitive Pythagorean triple. Every odd prime dividing a primitive Pythagorean hypotenuse is (1mod4): if (pmid H=U^2+V^2) and (gcd(U,V)=1), then neither leg is zero modulo (p), so (-1) is a square modulo (p).

The space diagonal (g) is odd. Since each prime (pmid g) divides at least two of the (h_j), it follows that
[
oxed{pmid gimplies pequiv1pmod4.}
]
Equivalently, (g) itself is a sum of two integer squares.

## Scope and limitations

This is an exact consequence of the three primitive body-diagonal triangles and pairwise-coprime scales. It does not bound the number of prime factors of (g), their sizes, or their exponents. It does not constrain how the split primes are distributed between the Gaussian factors beyond the already established local orientation data.

No novelty claim is made: the result is an elementary structural consequence and should be compared with the classical divisibility properties of the space diagonal before being presented as new.
