# A universal obstruction to fixed finite-prime root sieves

**Date:** 2026-12-09  
**Status:** exact algebraic construction; not a perfect cuboid and not a nonexistence proof.

## 1. Why this matters

Sharipov's Theorem 4.1 characterizes a perfect cuboid by positive integer parameters (a,b,u) with (gcd(a,b,u)=1), and a rational root (t) of the monic integer polynomial (P_{a,b,u}(T)), subject to
[
t>a,\qquad t>b,\qquad t>u,\qquad (a+t)(b+t)>2t^2.
]
The polynomial is even and has constant term (a^4b^4u^4). Since it is monic with integer coefficients, a rational root is an integer.

The modular root sieve therefore imposes the necessary condition that (P_{a,b,u}(T)) have a root modulo every prime in the chosen finite set. A natural question is whether adding Sharipov's inequalities and the primitive-parameter condition could make some fixed finite set of primes sufficient. The following construction shows that this cannot work if the only modular information used is the existence of a root of (P_{a,b,u}), even when one insists that the *same integer (t)* be a root modulo every selected prime.

## 2. Construction for an arbitrary finite set of primes

Let (S) be any finite set of primes. Choose an integer (N>4) divisible by every prime in (S), and set
[
a=N,\qquad b=N+3,\qquad u=N+4,\qquad t=2N.
]

All the elementary Sharipov side conditions hold:

- (a,b,u) are positive and pairwise distinct.
- (gcd(a,b,u)=gcd(N,3,4)=1).
- (t>a,b,u), since (N>4).
- The strict inequality has the exact positive margin
  [
  (a+t)(b+t)-2t^2=N^2+9N>0.
  ]
- The two exceptional relations are avoided:
  [
  bu-a^2=7N+12\ne0,\qquad au-b^2=-2N-9.
  ]

Now fix any (p\in S). Since (p\mid N),
[
(a,b,u,t)\equiv(0,3,4,0)\pmod p.
]
The constant term of (P_{0,3,4}(T)) is zero, so
[
P_{a,b,u}(t)\equiv P_{0,3,4}(0)=0\pmod p.
]
Thus the same candidate integer (t=2N) passes every root-modulo-(p) test for (p\in S).

## 3. But it is not an integer root

Substitution into Sharipov's explicit polynomial (equation (5.1) in the 2012 paper) and exact expansion give
[
\begin{aligned}
P_{N,N+3,N+4}(2N)=N^4(&5625N^8+43500N^7+152750N^6\\
&+195980N^5+207041N^4+118992N^3\\
&+299232N^2+435456N+186624).
\end{aligned}
]
Every coefficient in the parenthesis is positive. Hence this value is strictly positive for every (N>0), and in particular is never zero.

This proves:

**Proposition.** For every finite set of primes (S), there are positive, pairwise distinct, primitive, non-exceptional Sharipov parameters (a,b,u) and an integer (t) satisfying all four Sharipov inequalities such that (P_{a,b,u}(t)\equiv0\pmod p) for every (p\in S), while (P_{a,b,u}(t)\ne0) over the integers.

The proposition does not produce a perfect cuboid. It shows that no fixed finite list of congruences of the form “(P_{a,b,u}) has a root modulo (p)” can by itself prove nonexistence, even after imposing the elementary parameter inequalities and gcd condition.

### Reproducibility check

The file verify_finite_prime_root_sieve_limitation.py evaluates the degree-12 polynomial exactly using the P=f(T^2) coefficient expansion, constructs (N=5\prod_{p\in S}p), and checks the gcd, inequalities, non-exceptional conditions, positive closed-form value, and every supplied congruence. It uses only the Python standard library. This script is a regression/reproducibility check for finite input sets; the universal quantifier over all finite sets is supplied by the algebraic argument above, not by running the script.

Independent symbolic verification in this session substituted (a,b,u,t)=(N,N+3,N+4,2N) into the full coefficient expression and recovered exactly the displayed factorization. The standard-library verifier was also run successfully on (S)={2,3,5,7,11,13}; it returned (N=150150) and a strictly positive integer value.

## 4. Concrete instance for the current (p\le127) sieve

For (S) equal to all primes at most (127), take
[
N=4014476939333036189094441199026045136645885247730.
]
Then ((a,b,u,t)=(N,N+3,N+4,2N)) passes the root test at every prime (p\le127), and satisfies all Sharipov side conditions. It is not a root; for example,
[
P_{a,b,u}(t)\equiv118\pmod{131}.
]
Adding (131) to the finite sieve removes this particular example, but the proposition constructs a new one for any enlarged finite prime set.

## 5. Consequence for the research strategy

The 31-prime root sieve remains useful: it gives a very thin necessary set of parameter residue classes, and its local counts are exactly reproducible. But simply appending more fixed primes cannot turn this one-polynomial local-root condition into a contradiction.

A successful continuation must add information not captured by this finite root test. Possible sources include the arithmetic of the root itself (height/divisibility constraints), the additional Diophantine identities in Sharipov's parametrization, or a global descent/curve argument. In particular, the sieve should be treated as a filter feeding a global argument, not as a route to a contradiction by density alone.

## References

- R. A. Sharipov, [*Perfect cuboids and irreducible polynomials*](https://arxiv.org/abs/1108.5348), especially Theorem 4.1 and equations (4.7), (5.1).
- The current exact local root computation is documented in THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE_2026-12-09.md.


## Cross-program links (second-generation)

THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE_2026-12-09.md and THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py contain the finite sieve being limited; the result proves that no fixed finite set of root-mod-p tests alone suffices. Any stronger route must import height, global curve, master-tuple, or Kummer/E1 information rather than merely append primes.
