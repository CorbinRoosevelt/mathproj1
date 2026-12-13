# Bounded rational-point search on the remaining elliptic factor

Date: 2026-12-13

Target:
\[
E_A'': y^2=x(x-49)(x-529).
\]

## Exact height parametrisation

For a rational point on this integral Weierstrass model, write
\[
x=\frac{a}{c^2},\qquad y=\frac{b}{c^3},\qquad
a,b,c\in\mathbb Z,\quad c>0,\quad \gcd(a,c)=1.
\]
Then
\[
b^2=a(a-49c^2)(a-529c^2).
\]
The right-hand side is negative for x<0 and for 49<x<529. Apart from the three rational 2-torsion points with x=0,49,529, a real rational point must therefore have x in (0,49) or x>529. The search tests exactly the positive primitive pairs (a,c) in the stated box for which the product is positive, and checks squarehood using integer arithmetic (128-bit product and integer square root).

## Computation

The C++ search in `scripts/peschmann_s4_eadoubleprime_rational_height_search.cpp` was compiled with g++ -O3 -std=c++17 and run with
- 1 <= a <= 1,000,000;
- 1 <= c <= 200;
- gcd(a,c)=1.

Output:
\[
\texttt{tested\_positive\_primitive\_pairs}=81,669,321,
\qquad
\texttt{non\_torsion\_hits}=0.
\]

This search includes non-integral x-coordinates with denominators up to 200; it is not merely an integer-x search.

## Logical status

This is a bounded search, **not** a proof that E_A'' has rank zero, and not a proof that it has no non-torsion rational points. It does not establish the Mordell-Weil rank or the analytic rank. The root number is -1, but that fact alone is not being used to assert odd Mordell-Weil rank.

A useful next step is an exact analytic-rank computation or a higher descent, rather than simply extending the same box without a height bound derived from arithmetic structure.


## Extended rectangles

I independently recompiled the committed C++ source with g++ -O3 -std=c++17 and reran it with two additional parameter rectangles:

| Numerator bound | Denominator bound | Primitive positive pairs tested | Non-torsion hits |
|---:|---:|---:|---:|
| 100,000 | 2,000 | 120,349,492 | 0 |
| 250,000 | 1,000 | 147,007,736 | 0 |

The original rectangle was also reproduced:
| 1,000,000 | 200 | 81,669,321 | 0 |

These are different rectangles in (a,c), not a single nested height ordering. In total, the three runs test 349,026,549 admissible primitive pairs with no non-torsion rational point found. The integer-square check is exact; the bounds remain finite and do not imply a global rank statement.


## Superseding exact rank result (2026-12-13)

The earlier statement above that the root number was -1 is incorrect. A full PARI/GP 2-descent on the explicit minimal model
\[
Y^2+XY=X^3-144X^2+1548X+396
\]
returns [0,0,2,[]] at both default effort and effort 10. PARI documents the first two entries as unconditional lower and upper bounds for the Mordell--Weil rank, so the rank is exactly zero. PARI also computes global root number +1 and analytic rank 0. The exact computation, run log, and workflow are recorded in
PESCHMANN_S4_EA_DOUBLE_PRIME_EXACT_RANK_2026-12-13.md.

The bounded searches above remain correct as finite searches, but they are no longer needed to decide the rank.
