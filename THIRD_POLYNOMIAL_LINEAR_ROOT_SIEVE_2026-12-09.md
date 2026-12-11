# A modular linear-root sieve for Sharipov's third cuboid polynomial

**Date:** 2026-12-09  
**Status:** exact finite computation; formalization is the next task, not yet completed.

## 1. The key change of target

Sharipov's Theorem 4.1 states that a perfect cuboid exists if and only if there are positive coprime integers (a,b,u) and a rational (t) such that

[
t>a,qquad t>b,qquad t>u,qquad (a+t)(b+t)>2t^2,
]

and (t) is a root of the degree-12 polynomial (P_{a,b,u}(T)). In the notation of the Lean project, set (c=u); then (P_{a,b,u}(T)) is exactly `cuboidThreePoly a b c`. Sharipov stresses that (a,b,u) are parameters, not the cuboid's edges. See [Sharipov, *Perfect cuboids and irreducible polynomials*, Theorem 4.1](https://arxiv.org/abs/1108.5348), especially the reduction at the end of §4.

The polynomial is monic with integer coefficients. Thus any rational root (t) is an integer by the rational-root theorem. Consequently, a hypothetical perfect cuboid forces the following local condition:

> For every prime (p), the reduction of (P_{a,b,u}(T)) modulo (p) has a root in (mathbb F_p).

This is more targeted than testing irreducibility. A rational root forces a **linear factor**, whereas an irreducibility sieve is trying to rule out every possible proper factor. The factorization-pattern list of 12 PCP-relevant cases is therefore not needed for this first obstruction.

## 2. Exact local computation

Write (A=a^2), (B=b^2), (C=u^2), and (Y=T^2). Since the polynomial is even,

[
P_{a,b,u}(T)=f_{A,B,C}(T^2),
]

where

[
egin{aligned}
f_{A,B,C}(Y)={}&Y^6+(6C-2A-2B)Y^5\
&+(C^2+B^2+A^2+4AC+4BC-12AB)Y^4\
&+(6A^2C+6CB^2-8ABC-2C^2A-2C^2B-2A^2B-2B^2A)Y^3\
&+(4CB^2A+4A^2CB-12C^2AB+C^2A^2+C^2B^2+A^2B^2)Y^2\
&+(6A^2CB^2-2C^2A^2B-2C^2AB^2)Y+C^2A^2B^2.
end{aligned}
]

For each prime (p), I enumerated the square classes (A,B,Cinmathbb F_p), and tested whether (f_{A,B,C}(x^2)=0) for some (xinmathbb F_p). A square class (A) is weighted by the exact number of (ainmathbb F_p) satisfying (a^2=A), so the resulting count is over the original (p^3) ordered triples ((a,b,u)), not merely over square classes.

The computation uses only integer arithmetic modulo (p), exhaustive finite loops, and the standard library. The complete reproducible script is [`THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py`](THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py).

### Local counts

Each row gives the number of parameter triples modulo (p) for which the polynomial has at least one root, out of all (p^3) triples.

| (p) | Root-allowing triples | (p^3) | Local fraction |
|---:|---:|---:|---:|
| 2 | 8 | 8 | 1 |
| 3 | 27 | 27 | 1 |
| 5 | 125 | 125 | 1 |
| 7 | 295 | 343 | 295/343 |
| 11 | 1,011 | 1,331 | 1,011/1,331 |
| 13 | 1,525 | 2,197 | 1,525/2,197 |
| 17 | 2,993 | 4,913 | 2,993/4,913 |
| 19 | 3,259 | 6,859 | 3,259/6,859 |
| 23 | 7,415 | 12,167 | 7,415/12,167 |
| 29 | 10,949 | 24,389 | 10,949/24,389 |
| 31 | 15,871 | 29,791 | 15,871/29,791 |
| 37 | 17,533 | 50,653 | 17,533/50,653 |
| 41 | 33,401 | 68,921 | 33,401/68,921 |
| 43 | 36,499 | 79,507 | 36,499/79,507 |
| 47 | 48,991 | 103,823 | 48,991/103,823 |
| 53 | 71,917 | 148,877 | 71,917/148,877 |
| 59 | 85,667 | 205,379 | 85,667/205,379 |
| 61 | 91,621 | 226,981 | 91,621/226,981 |
| 67 | 132,331 | 300,763 | 132,331/300,763 |
| 71 | 163,031 | 357,911 | 163,031/357,911 |
| 73 | 149,977 | 389,017 | 149,977/389,017 |
| 79 | 215,359 | 493,039 | 215,359/493,039 |
| 83 | 254,939 | 571,787 | 254,939/571,787 |
| 89 | 312,841 | 704,969 | 312,841/704,969 |
| 97 | 378,913 | 912,673 | 378,913/912,673 |
| 101 | 403,101 | 1,030,301 | 403,101/1,030,301 |
| 103 | 480,727 | 1,092,727 | 480,727/1,092,727 |
| 107 | 499,155 | 1,225,043 | 4,665/11,449 |
| 109 | 500,149 | 1,295,029 | 500,149/1,295,029 |
| 113 | 609,617 | 1,442,897 | 609,617/1,442,897 |
| 127 | 892,207 | 2,048,383 | 892,207/2,048,383 |

For (13le ple79), the counts agree prime-by-prime with the condition that the certified factor-degree subset-sum set from the existing `yachi/lean-playground` table contains degree (1). The direct polynomial evaluation is an independent cross-check of that extraction. The existing Lean tables certify their factorization data; the aggregate root-count computation in this memo has not yet been formalized in Lean. The extra primes (7,11,83,89,97,101,103,107,109,113,127) were exhaustively checked by the supplied script and likewise have not yet been added as kernel-checked certificates.

## 3. CRT consequence

The primes are pairwise coprime, so the Chinese remainder theorem makes the local residue conditions independent. The fraction of triples modulo the product of all primes (ple127) that survive every local root test is exactly

[
prod_{ple127, p mathrm{prime}}
rac{#{(a,b,u)inmathbb F_p^3:exists x, P_{a,b,u}(x)=0}}{p^3}
=
rac{
249363848231057807818302960922816129435827070560709028268171008792869695887107962896293214079028125
}{
319146931220379356409311612904875455466584771988968236005754779580884490194584013578152376734515840932067389
}.
]

Numerically this is

[
7.81344966337356	imes10^{-10}
]

of all parameter residue triples, i.e. about (0.0000000781345%) survive. Equivalently, these finite local tests eliminate about (99.9999999218655%) of parameter residue triples.

For just the 17 primes (13le ple79), the surviving density is (2.92109090416057	imes10^{-6}), or about (0.000292109%).

**Interpretation:** this is a strong necessary congruence condition on the Sharipov parameter triple of any hypothetical cuboid. It is not a nonexistence proof. Every local allowed set is nonempty, so the CRT product is positive and there are residue triples satisfying all of these finite congruence tests. More primes make the surviving set thinner, but no finite list of such tests can yield a contradiction while each local set remains nonempty.

## 4. A concrete surviving parameter triple for the 17-prime sieve

The triple

[
(a,b,u)=(7,280,285)
]

is positive, pairwise distinct, and coprime as a triple. It is non-exceptional for the third-conjecture conditions (bu
e a^2) and (au
e b^2). It passes the linear-root-possible test at every prime (13le ple79). It also has admissible (t)-values (286le tle293) for Sharipov's inequalities; at the endpoint (t=293),

[
(a+t)(b+t)-2t^2=202>0.
]

Nevertheless, direct exact evaluation gives

[
P_{7,280,285}(293)=5550847490743433547886314534800
e0,
]

and the eight possible integer (t)-values (286,ldots,293) were all checked and none is a root. This is a useful warning: surviving every modular root test does not manufacture an actual rational root or a cuboid.

This example is only asserted to survive the 17-prime (13le ple79) filter, not the extended prime set through 127.

## 5. The formal proof route

The existing Lean file `LeanPlayground/PerfectCuboid/ThirdConjectureMulti.lean` already has the key general lemma:

`natDegree_mem_lookupSums`: if a monic integer polynomial divisor (v) divides the third cuboid polynomial, then its degree belongs to the table-derived subset-sum list modulo each selected prime.

For an integer root (t), take (v=X-C(t)). It is monic of degree one and divides (P_{a,b,u}). Therefore

[
1in	exttt{lookupSums}(p,	exttt{table}_p,a,b,u,	exttt{normKey}(p,a,b,u))
]

for every prime table (p). This yields an immediate Lean theorem: if any one of the 17 table lookups omits (1), then the polynomial has no integer root. A rational root is an integer by the rational-root theorem, so the same result excludes rational roots.

The next formalization should:

1. Prove the linear-factor divisibility from an integer root, using the appropriate Mathlib polynomial root-factor lemma.
2. Package the 17 conditions into a root-specific Boolean check (much cheaper conceptually than proving full irreducibility).
3. Prove the table-derived no-linear-factor exclusions with the existing kernel-certified entries.
4. Add the direct finite certificates for (p=7,11) and selected larger primes, preferably with a small generated table and `decide +kernel`.
5. Combine the root obstruction with Sharipov's inequalities and other arithmetic restrictions on ((a,b,u)). The positive CRT density shows that the congruence sieve alone cannot finish the problem.

## 6. Bottom line

The initial planned intersection with Asiryan's 12 rational-root-compatible factorization patterns is unnecessary for the first pass. A rational root is already a degree-one factor, and the local root test targets exactly that condition. This turns the 94.77% irreducibility computation into a substantially sharper necessary sieve for a perfect cuboid's Sharipov parameters.

The useful new theorem to pursue is not “the third polynomial is irreducible for almost all parameters”; it is:

> If the third cuboid polynomial has a rational root, then its parameter triple lies in the explicit root-allowing residue set at every prime in the chosen sieve.

The remaining task is to exploit the extremely thin but nonempty CRT survivor set together with the inequalities and Diophantine structure of a cuboid.


### 5.1. Lean proof skeleton from the actual APIs

The current yachi source exposes natDegree_mem_lookupSums with hypotheses tbl.all (entryOK p) = true, a monic divisor v, and v ∣ cuboidThreePoly a b c. Mathlib supplies Polynomial.dvd_iff_isRoot, Polynomial.monic_X_sub_C, and the integral-root theorem Polynomial.exists_integer_of_is_root_of_monic.

The integer-root step is therefore not an obstacle. For a rational root of a monic integer polynomial, use exists_integer_of_is_root_of_monic to obtain an integer root. Then the central local lemma should have this shape (names/namespace qualifiers may need adjustment when inserted into the target project; this sketch has not yet been compiled):

```lean
theorem one_mem_lookupSums_of_int_root
    {p : ℕ} [Fact p.Prime] {tbl : List Entry}
    (htbl : tbl.all (entryOK p) = true)
    {a b c t : ℤ}
    (hroot : (cuboidThreePoly a b c).eval t = 0) :
    1 ∈ lookupSums p tbl a b c (normKey p a b c) := by
  have hdiv : X - C t ∣ cuboidThreePoly a b c :=
    Polynomial.dvd_iff_isRoot.mpr hroot
  have hmem := natDegree_mem_lookupSums htbl a b c (X - C t)
    (Polynomial.monic_X_sub_C t) hdiv (normKey p a b c)
  simpa using hmem
```

The proof is conceptually one line after the factor theorem: the divisor X-C(t) is monic and has natural degree one. Applying the existing degree-subset-sum lemma forces 1 into the lookup list.

For the 17-prime list, package the property as a Boolean conjunction over certTables: every table's lookupSums must contain 1. A rational root forces this conjunction to be true. The contrapositive is the useful exclusion theorem: if any one prime table omits 1, then the third polynomial has no rational root. The existing certTables_ok theorem supplies all table-validity hypotheses. This is a substantially smaller formal target than the existing full irreducibility theorem.


## Cross-program links (second-generation)

FINITE_PRIME_ROOT_SIEVE_LIMITATION_2026-12-09.md proves the fixed-finite-prime root criterion cannot alone yield a contradiction; ALL_ODD_KUMMER_O_BRANCH_ELIMINATION_2026-12-09.md is a different polynomial/elliptic rank-zero route; LITERATURE_SWEEP_MASTER_TUPLE_E1_BRIDGE_2026-12-09.md gives global arithmetic data that a stronger polynomial argument might need.
