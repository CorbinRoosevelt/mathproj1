# Global star-divisor constraint on the three matching triangles

**Date:** 2026-12-10  
**Status:** exact global necessary condition for every hypothetical primitive perfect cuboid with integral body diagonal. It is a multiplicative packaging of the branch-independent valuation-leader star theorem (M-83), not a new nonexistence theorem.

## 1. The six normalized legs

Let
[
K_A=uvq_Bq_C,qquad K_B=veq_Aq_C,qquad K_C=ueq_Aq_B,
]
and define the normalized legs, indexed by the six edges of the physical (K_4) on (A,B,C,D), by
[
L_{AD}=AD/K_A,quad L_{BC}=BC/K_A,quad
L_{BD}=BD/K_B,quad L_{AC}=AC/K_B,quad
L_{CD}=CD/K_C,quad L_{AB}=AB/K_C.
]
These are the six legs of the three primitive matching-derived Pythagorean triangles.

Put (N=operatorname{sf}(ABCD/2)) and let (N_{mathrm{odd}}) be its odd part.

## 2. Global partition by the unique valuation leader

For every odd prime (pmid N), pairwise coprimality of the six physical gcd atoms implies that the support of (p) among (A,B,C,D) is either a singleton or one pair. Since the total valuation (v_p(ABCD/2)) is odd, there is a unique largest one of the four vertex valuations. Write (X(p)in{A,B,C,D}) for this leader.

Define four squarefree, pairwise-coprime integers
[
N_X=prod_{substack{pmid N_{mathrm{odd}}\X(p)=X}}p
qquad(X=A,B,C,D).
]
Then
[
N_{mathrm{odd}}=N_A N_B N_C N_D,qquad
gcd(N_X,N_Y)=1quad(X
e Y).
]

**Global star-divisor theorem.** For each of the six physical edges (XY),
[
oxed{gcd(N_{mathrm{odd}},L_{XY})=N_XN_Y.}
	ag{1}
]
Equivalently, the (N)-supported squarefree part of a normalized leg is exactly the product of the two leader-factors at its endpoints.

This is a simultaneous six-leg constraint. It says that the four global prime sets (N_A,N_B,N_C,N_D) are not arbitrary divisors of (N): each normalized leg must carry exactly the two endpoint classes and no other (N)-prime.

## 3. Equivalent gcd reconstruction and disjoint-edge tests

For any three distinct vertices (X,Y,Z),
[
oxed{gcd(N_{mathrm{odd}},L_{XY},L_{XZ})=N_X.}
	ag{2}
]
Thus any two normalized legs incident to (X) recover the same factor (N_X), independently of which two are chosen.

For disjoint edges (XY) and (ZW),
[
oxed{gcd(N_{mathrm{odd}},L_{XY},L_{ZW})=1.}
	ag{3}
]
In particular, the six pairwise gcds of normalized legs have a rigid (N)-part: adjacent edges meet in the factor attached to their common vertex, while opposite edges have no common divisor from (N).

Equations (1)–(3) are equivalent formulations of the same four-star partition. They can be used as direct integer checks on any proposed primitive cuboid.

## 4. Weighted refinement

For (pmid N_{mathrm{odd}}), write (r_X=v_p(X)). The normalized-leg valuations are
[
v_p(L_{XY})=max(r_X+r_Y-r_Z-r_W,0),
]
where ({Z,W}) is the complementary vertex pair.

If (X) is the unique leader and the support is a singleton (X), the three incident normalized legs all have valuation (r_X).

If the support is the pair (XY), with (X) the leader and (r_X>r_Y>0), then
[
v_p(L_{XY})=r_X+r_Y,qquad
v_p(L_{XZ})=v_p(L_{XW})=r_X-r_Y,
]
and the other three normalized legs are p-units. Thus the support edge carries the sum and the other two edges of the leader-star carry the common gap. This is the exact weighted profile of M-83.

The weighted data can be viewed as a refinement of (1): the squarefree support identifies the leader endpoints; the unique sum-valued leg, when the support has two vertices, identifies the second support vertex and the two endpoint valuations are recovered from sum and gap:
[
{r_X,r_Y}=
left{rac{s+g}{2},rac{s-g}{2}ight}.
]

## 5. Proof

Fix an odd (pmid N). By the six-atom support theorem, at most two of (A,B,C,D) have positive p-valuation, and if two do, they form one physical (K_4) edge. The oddness of (v_p(ABCD/2)) makes the positive endpoint valuations unequal in the two-vertex case. Hence there is a unique largest vertex (X).

The valuation-leader star theorem says exactly the three normalized legs incident to (X) are divisible by (p). For an edge (YZ), this is equivalent to saying that its one of two endpoints is the leader: (pmid L_{YZ}) if and only if (X=Y) or (X=Z). By definition, (pmid N_XN_Y) if and only if (X(p)in{X,Y}). Thus, prime by prime,
[
pmidgcd(N_{mathrm{odd}},L_{XY})
iff pmid N_XN_Y.
]
Both sides are squarefree divisors of (N_{mathrm{odd}}), proving (1). Applying the same endpoint test to two incident edges proves (2); applying it to disjoint edges proves (3). The weighted statement is precisely the support-by-support valuation calculation in M-83. (square)

## 6. How this composes with the repository

- **M-75 / six physical atoms:** the six pairwise-coprime gcd atoms determine which vertex pair supports a prime; the new four factors (N_X) record which endpoint wins the valuation comparison.
- **M-77 / M-22 decoder:** the six-observation F2 decoder recovers the physical atom parity, while (1) is a different global divisor projection from prime support to normalized-leg endpoint support. The two maps should not be conflated.
- **M-76 / three congruent-number triangles:** the (L_{XY}) are precisely the six legs of the three primitive matching triangles, all of common area squareclass ([N]).
- **M-78 / genus-five Kummer:** the star code is a cut-space word on the physical (K_4); the second (K_4) Kummer sum-edge map is a different six-coordinate space. The crossed-visibility table relates their support labels but does not identify the graphs.
- **M-79 / Gaussian-E1:** E1's exclusive/common/invisible split is a further projection of the same physical prime. Formula (1) is independent of the unresolved q_B/q_C residual unit selector and does not force either E1 factor to be nonsquare.

## 7. Scope and what it does not prove

The theorem applies to every odd prime of (N) for every hypothetical primitive perfect cuboid with integral body diagonal; it does not require the rank-two Kummer-T branch. The definition of (N_X) is global and simultaneous across all odd primes.

This condition is necessary, not sufficient. It does not prove that arbitrary four squarefree factors (N_X) can be realized, does not constrain the prime 2, and does not exclude any nonempty case. In particular it is not a global obstruction to perfect cuboids. Its value is that a hypothetical solution must satisfy six exact gcd identities (1), four vertex reconstructions (2), and three disjoint-edge coprimality tests (3) simultaneously.

## 8. Reproducibility

Run `global_star_divisor_audit.py`. It exhausts all singleton and two-vertex valuation supports up to the stated bound, checks the leader-star support, the six endpoint-product identities, the incident-edge reconstruction, the disjoint-edge tests, and the weighted sum/gap profile. The proof above is universal; the finite script is a regression audit only.

## Crosslinks

- `VALUATION_LEADER_STAR_THEOREM_2026-12-10.md` and `WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md` — local geometric and weighted-star theorems (M-83).
- `THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md` — T-branch torsion-index interpretation.
- `THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md` — perfect matchings and normalizer identities.
- `CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md` — Kummer/E1 visibility comparison.
- `M_THEOREM_CONSOLIDATION_2026-12-10.md` — overarching theorem-family architecture.


## M-107 scalar product-parity corollary

Summing the three positive weighted-star leg valuations gives an odd integer at every odd p|N: 3r for singleton support, or 3r-s when the leader valuation is r and the other endpoint valuation is s. Therefore the product of all six normalized matching-triangle legs has odd p-adic valuation at every p|N, and its gcd with N_odd is exactly N_odd. This is a scalar consequence of the weighted profile, not a stronger local classification. See ODD_SIX_LEG_PRODUCT_PARITY_CONSTRAINT_2026-12-10.md and odd_six_leg_product_parity_audit.py.

\n\n## M-112 product-level exponent consequence

Summing the weighted star valuations over the six normalized legs gives exact total exponent \(3r\) for singleton support and \(3r-s\ge5\) for a two-vertex atom support. Thus the global product \(\mathcal P\) is divisible by \(N_1^3N_2^5\), where \(N_1,N_2\) separate singleton and atom-supported primes of \(N_{\rm odd}\). This is a product-level refinement of the endpoint gcd identities, not a new local star classification. Full proof: [CUBIC_SIX_LEG_DIVISIBILITY_CONSTRAINT_2026-12-10.md](CUBIC_SIX_LEG_DIVISIBILITY_CONSTRAINT_2026-12-10.md).


## M-113 five-prime concentration crosslink

Combining the conditional M-110 bound \(\omega(N_{\rm odd})\ge5\) with the four pairwise-coprime leader factors \(N_A,N_B,N_C,N_D\), at least one vertex factor has at least two distinct primes. For that vertex \(X\), every pair of incident normalized legs recovers the exact common core:
\[
\gcd(N_{\rm odd},L_{XY},L_{XZ})=N_X,\qquad \omega(N_X)\ge2.
\]
The same \(N_X\) is coprime to each of the three legs on the complementary triangle. See [FIVE_PRIME_STAR_CONCENTRATION_2026-12-10.md](FIVE_PRIME_STAR_CONCENTRATION_2026-12-10.md). This is a conditional pigeonhole synthesis, not an additional local star theorem.
