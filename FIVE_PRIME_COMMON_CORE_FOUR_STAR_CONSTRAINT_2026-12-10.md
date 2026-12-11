# Five-prime common-core constraint for the four vertex-star products

**Date:** 2026-12-10  
**Claim:** M-115  
**Status:** conditional global necessary condition for every hypothetical primitive perfect cuboid with integral body diagonal. The only non-internal dependency is M-80's externally reported edge-prime theorem and Korec 1992, Theorem 5.1, already isolated in M-110. The new step is the exact cross-composition of M-110 with M-114. This is not a nonexistence theorem.

## 1. Definitions

Let \(A,B,C,D\) be the three edges and space diagonal of a hypothetical primitive perfect cuboid. Let
\[
N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2)).
\]
Let \(L_{XY}=L_{YX}\) be the six normalized legs in the three matching-derived primitive Pythagorean triangles, as defined in M-83/M-114. For each vertex \(X\in\{A,B,C,D\}\), put
\[
Q_X=\prod_{Y\ne X}L_{XY}.
\]
Thus \(Q_X\) is the product of the three normalized legs incident to \(X\) in the physical \(K_4\).

## 2. Theorem (M-115): five-prime common core

Assume M-80's edge-prime lower bounds and Korec 1992, Theorem 5.1, as in M-110. Then every hypothetical primitive perfect cuboid satisfies
\[
\boxed{\omega\!\left(\operatorname{oddpart}\bigl(\gcd(Q_A,Q_B,Q_C,Q_D)\bigr)\right)\ge5.}
\]
In fact, the stronger divisibility statement holds:
\[
\boxed{N_{\rm odd}\mid\gcd(Q_A,Q_B,Q_C,Q_D),\qquad
\omega(N_{\rm odd})\ge5.}
\]
Consequently each of the four separate integers \(Q_A,Q_B,Q_C,Q_D\) has at least five distinct odd prime divisors, and at least five odd primes divide all four simultaneously.

This is a common-core constraint: the same five-or-more prime labels must occur in every vertex-star product, not merely somewhere among the six normalized legs.

## 3. Proof

M-110 proves, under the stated external hypotheses, that
\[
\omega(N_{\rm odd})\ge5.
\]
M-114 proves unconditionally within the primitive integral cuboid setup that for every odd prime \(p\mid N_{\rm odd}\), all four star-product valuations \(v_p(Q_X)\) are positive odd integers. In particular \(p\mid Q_A,Q_B,Q_C,Q_D\). Since \(N_{\rm odd}\) is squarefree,
\[
N_{\rm odd}\mid\gcd(Q_A,Q_B,Q_C,Q_D).
\]
Taking odd prime support and using M-110 gives the boxed inequality. \(\square\)

## 4. Exact local refinement inherited from M-114

The common-core statement does not discard the valuation information. For each \(p\mid N_{\rm odd}\), the four valuations still have one of the two exact profiles:

- singleton support at \(X\), valuation \(r\): \((3r,r,r,r)\), with \(r\) odd;
- atom support \(\{X,Y\}\), leader valuation \(r>s>0\): \((3r-s,r+s,r-s,r-s)\), in the order \(X,Y,Z,W\), with \(r+s\) odd.

Thus the five-or-more common prime labels are individually decodable: the unique largest coordinate identifies the valuation-leading vertex, and the remaining levels identify the other endpoint and recover both endpoint valuations. The common-core lower bound and the four-star decoder are therefore simultaneous, not competing descriptions.

## 5. Why this is a useful global constraint

M-110's prime count is stated on the squarefree area class \(N_{\rm odd}\), while M-114's divisibility statement transports every prime of that class into all four aggregate star products. Their composition moves the lower bound from the original cuboid coordinates to four explicit products of normalized triangle legs.

This supplies four simultaneous arithmetic targets for any proposed construction or descent:
\[
\omega_{\rm odd}(Q_A),\ \omega_{\rm odd}(Q_B),\
\omega_{\rm odd}(Q_C),\ \omega_{\rm odd}(Q_D)\ge5,
\]
with a common set of at least five odd prime divisors. It also means any attempt to make one vertex-star product have fewer than five odd prime factors would exclude a perfect cuboid, provided the M-110 external input is accepted.

## 6. Dependencies and limitations

- **Conditional input:** M-80's reported external Lean edge-prime theorem and Korec 1992, Theorem 5.1, exactly as recorded in M-110. The proof does not independently rebuild the external Lean project.
- **Internal input:** M-114's exact divisibility \(N_{\rm odd}\mid\gcd(Q_A,Q_B,Q_C,Q_D)\), whose proof is branch-independent and applies to every hypothetical primitive perfect cuboid with integral body diagonal.
- This does not improve the lower bound \(\omega(N_{\rm odd})\ge5\); it transports that bound to four concrete star products.
- It does not bound the sizes or valuations of the \(Q_X\), nor their prime factors outside \(N_{\rm odd}\).
- It does not prove nonexistence, and no abstract prime-support pattern is claimed realizable.
- No absolute literature-priority claim is made. M-115 is a repository-level synthesis of M-110 and M-114, not a claim that either input theorem is new.

## 7. Crosslinks

- FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md — M-110, conditional lower bound on \(\omega(N_{\rm odd})\).
- FOUR_STAR_PRODUCT_VALUATION_CONSTRAINT_2026-12-10.md — M-114, exact four-star valuation profiles and common divisibility.
- VALUATION_LEADER_STAR_THEOREM_2026-12-10.md — M-83, underlying weighted \(K_4\)-star theorem.
- FIVE_PRIME_STAR_CONCENTRATION_2026-12-10.md — M-113, a complementary conditional concentration statement for at least one valuation-leader factor.
- research/CLAIM_LEDGER.md and research/claims.json — canonical claim records.
