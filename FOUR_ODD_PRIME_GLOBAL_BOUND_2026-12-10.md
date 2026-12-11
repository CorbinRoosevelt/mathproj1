# Four-prime lower bound for the odd squarefree area class

**Date:** 2026-12-10  
**Claim:** M-108  
**Status:** conditional global necessary condition for every hypothetical primitive perfect cuboid. The combinatorial deduction is proved here; its only non-internal input is the externally formalized edge-prime theorem recorded as M-80. It is not a nonexistence theorem.

## 1. Statement

Let \(A,B,C\) be the three edges and \(D\) the space diagonal of a hypothetical primitive perfect cuboid. Put
\[
N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2)).
\]

**Theorem (four-prime area-class bound).** Assuming the M-80 edge-prime theorem,
\[
\boxed{\omega(N_{\rm odd})\ge 4.}
\]
In words, at least four distinct odd primes divide the squarefree part of \(ABCD/2\).

There is a useful simultaneous strengthening using M-83. For each of the three primitive matching-derived Pythagorean triangles
\[
(AD/K_A,BC/K_A,EF/K_A),\quad
(BD/K_B,AC/K_B,EG/K_B),\quad
(CD/K_C,AB/K_C,FG/K_C),
\]
at least four distinct primes dividing \(N_{\rm odd}\) divide one of its two legs. Each such prime divides **exactly one** of the two legs and divides neither the normalized hypotenuse nor the other leg. Thus the same four-or-more prime labels are present in all three triangles, redistributed according to the valuation-leader stars.

## 2. Proof of the four-prime bound

A primitive perfect cuboid has one odd edge and two even edges. By M-80 (the external Lean theorem described below):

- the odd edge has at least three distinct odd prime divisors;
- each of the two even edges has at least two distinct odd prime divisors.

Count incidences \((p,X)\), where \(X\in\{A,B,C\}\), \(p\) is an odd prime, and \(p\mid X\). There are at least
\[
3+2+2=7
\]
such incidences.

Primitivity gives \(\gcd(A,B,C)=1\), so no odd prime divides all three edges. Therefore each distinct odd prime accounts for at most two of the seven-or-more incidences. If \(S\) is the set of distinct odd primes dividing \(ABC\), then
\[
2|S|\ge \sum_{p\in S}\#\{X\in\{A,B,C\}:p\mid X\}\ge7.
\]
Hence \(|S|\ge4\).

Every odd prime dividing \(ABC\) divides \(ABCD/2\), and therefore divides \(N_{\rm odd}\). Thus
\[
\omega(N_{\rm odd})\ge |S|\ge4.
\]
This proves the theorem.

## 3. Composition with the global star theorem

For every odd \(p\mid N_{\rm odd}\), M-83 says that the six normalized matching-triangle legs have positive valuation exactly on the three edges incident to the unique largest-valuation vertex of the physical \(K_4\). In particular, each matching contains exactly one of those three edges. Since the matching triangles are primitive, their hypotenuses are coprime to their legs.

The four-prime bound therefore gives, in **each** of the three matching triangles, at least four distinct \(N_{\rm odd}\)-primes on the union of its two legs, with exactly one leg selected for each prime. This is a global cross-triangle coverage condition, not three independent lower bounds: the same prime set is being transported through all three perfect matchings by the valuation-leader star code.

Equivalently, if \(L_{XY}\) denotes the six normalized legs and \(H_A=EF/K_A\), \(H_B=EG/K_B\), \(H_C=FG/K_C\), then
\[
\omega\!\left(\operatorname{rad}(L_{AD}L_{BC})\right)\ge4,
\quad
\omega\!\left(\operatorname{rad}(L_{BD}L_{AC})\right)\ge4,
\quad
\omega\!\left(\operatorname{rad}(L_{CD}L_{AB})\right)\ge4,
\]
and
\[
\gcd(N_{\rm odd},H_AH_BH_C)=1.
\]
The latter coprimality follows prime-by-prime from the primitive Pythagorean triples and M-83.

## 4. Sharpness of the counting step

The incidence bound alone cannot be improved from four to five. On the three edge labels \(A,B,C\), the formal support pattern
\[
AB,\quad AC,\quad BC,\quad A
\]
has seven incidences and covers the three vertices with degrees \(3,2,2\). It uses four distinct primes, each supported on at most two edges. This is only a combinatorial sharpness witness; it is **not** claimed to arise from a cuboid or to satisfy the remaining cuboid equations.

Thus any improvement to \(\omega(N_{\rm odd})\ge5\) must use arithmetic beyond the M-80 incidence counts—for example, the exact star weights, the exceptional-prime restrictions, or the master/E1 square conditions.

## 5. Dependency and evidence boundary

The imported input is M-80, whose source is the public Lean 4 repository [yachi/lean-playground](https://github.com/yachi/lean-playground), file \`LeanPlayground/PerfectCuboid/EdgeTwoPrimes.lean\`. Its README reports the kernel-checked results \`IsPerfectCuboid.two_le_oddPrimeFactors_card\` and \`IsPerfectCuboid.three_le_oddPrimeFactors_card_of_odd\`, as well as the stronger statement that every edge has at least three distinct prime factors. The repository's M-80 record explicitly says that this external project was source-inspected, not rebuilt here.

The incidence argument in §2 is elementary and fully written out. The companion script checks the finite combinatorial optimization only; it does not prove M-80 or any cuboid equation. Accordingly M-108 is marked **conditional**, not as an independently established unconditional theorem of this repository.

## 6. What it does not prove

- It does not exclude a perfect cuboid.
- It does not prove \(\omega(N_{\rm odd})\ge5\).
- It does not show that every abstract support pattern is realizable.
- It does not independently verify the external Lean theorem M-80.
- It does not impose a new restriction on the prime 2.

## 7. Crosslinks

- \`VALUATION_LEADER_STAR_THEOREM_2026-12-10.md\` and \`GLOBAL_STAR_DIVISOR_CONSTRAINT_2026-12-10.md\` — M-83 star support and simultaneous normalized-leg divisor identities.
- \`ODD_SIX_LEG_PRODUCT_PARITY_CONSTRAINT_2026-12-10.md\` — M-107 odd total valuation of the six normalized legs.
- \`CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md\` — primitive six-atom support and pairwise coprimality.
- \`LITERATURE_SWEEP_2026-12-09.md\` — M-80 source provenance and scope.
- \`four_odd_prime_global_bound_audit.py\` — finite audit of the incidence-counting lemma.


## Equality case closed by Korec (M-110)

The incidence count alone is sharp at four, but the four-prime equality case is not compatible with the diagonal theorem: M-109 forces D to be a prime power, and Korec 1992, Theorem 5.1 excludes prime-power body diagonals. Thus the combined conditional result is omega(N_odd)>=5; see FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md. The four-prime sharpness witness remains only a sharpness witness for the incidence-counting step, not a cuboid-realizable configuration.
