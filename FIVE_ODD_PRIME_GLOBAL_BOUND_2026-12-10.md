# Five-prime lower bound from four-prime rigidity and Korec's diagonal theorem

**Date:** 2026-12-10  
**Claim:** M-110  
**Status:** conditional global necessary condition for every hypothetical primitive perfect cuboid with integral body diagonal. The proof composes the M-80 edge-prime input, the internal M-109 equality-rigidity theorem, and Korec's published Theorem 5.1. It is not a nonexistence theorem.

## 1. Theorem

Let
[
N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2)),
]
where (A,B,C) are the edges of a hypothetical primitive perfect cuboid, (A) is odd, (B,C) are even, and (D) is its integral space diagonal.

**Five-prime bound (M-110).** Assuming M-80's edge-prime lower bounds and Korec's theorem that the space diagonal of a perfect rational cuboid is not a prime power,
[
\boxed{\omega(N_{\rm odd})\ge5.}
]

Here M-80 supplies at least three distinct odd prime divisors of the odd edge and at least two distinct odd prime divisors of each even edge. Korec's result is Theorem 5.1 of *Lower bounds for perfect rational cuboids*, Mathematica Slovaca 42 (1992), 565–582.

## 2. Proof

M-108, by the seven-incidence count across (A,B,C), gives
[
\omega(N_{\rm odd})\ge4.
]
Suppose equality held. M-109 then forces the space diagonal to be a pure power of one prime:
[
D=p_D^d,\qquad d\ge1.
]
But Korec's Theorem 5.1 states that the body diagonal of any perfect rational cuboid is neither a prime power nor a product of two primes. A perfect cuboid is a perfect rational cuboid in Korec's terminology. Thus (D=p_D^d) is impossible. Equality (omega(N_{\rm odd})=4) is excluded, and the M-108 lower bound yields
[
\omega(N_{\rm odd})\ge5.
]
\(\square\)

## 3. Dependency and provenance boundary

The dependency chain is
[
\text{M-80 edge-prime lower bounds}
\Longrightarrow \text{M-108: }\omega(N_{\rm odd})\ge4
\Longrightarrow \text{M-109: equality forces }D\text{ prime-power}
\Longrightarrow \text{Korec Theorem 5.1 excludes equality}
\Longrightarrow \omega(N_{\rm odd})\ge5.
]

- **M-80:** the yachi Lean project reports the needed edge-prime lower bounds. The source was inspected, but the external Lean project has not been rebuilt in this repository. M-110 therefore retains this explicit dependency.
- **M-109:** the equality-rigidity implication is proved in this repository from M-80, the six pairwise-coprime physical gcd atoms, and the cuboid equation.
- **Korec:** the prime-power exclusion is prior art, not a new result of this repository. The primary paper's Theorem 5.1 states that the body diagonal is neither a prime power nor a product of two primes; its proof of the prime-power case is given directly there. The theorem is on p. 579. The paper's separate numerical lower bounds use computations, but those numerical bounds are not used in this deduction.

The new synthesis is the translation of the M-80 edge-prime incidence constraints through the physical six-atom support system to Korec's diagonal theorem. Neither M-80 nor Korec alone gives the displayed lower bound on the odd squarefree area class (N_{\rm odd}).

## 4. Consequences for the M-109 equality frontier

The three formal atom configurations listed in M-109 cannot occur in a perfect cuboid, because each forces (D) to be a prime power. Thus all three are eliminated by Korec. This closes the four-prime equality case without needing to test the E1 square split, Gaussian shared-side equations, or genus-five local image.

This does **not** settle the remaining five-prime-and-higher cases. The next meaningful target is to use M-83/M-107's weighted star constraints to restrict the distribution of at least five primes among the four leader factors (N_A,N_B,N_C,N_D) and the six physical atoms, then combine those distributions with the E1/Gaussian/Kummer conditions.

## 5. Scope and limitations

- Conditional on M-80's external edge-prime lower bounds as recorded in the repository.
- Uses Korec 1992, Theorem 5.1, for the prime-power exclusion; this is established prior art.
- Does not use Korec's computational lower bounds for the size of the diagonal or maximal edge.
- Does not prove that five primes are sufficient or that any five-prime pattern is realizable.
- Does not prove nonexistence of perfect cuboids.
- External priority for this exact cross-source synthesis has not been separately surveyed.

## Crosslinks

- `FOUR_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md` — M-108, conditional incidence lower bound.
- `FOUR_PRIME_EQUALITY_RIGIDITY_2026-12-10.md` — M-109, four-prime equality forces a prime-power diagonal.
- `KOREC_1992_THREE_BODY_TRIANGLE_E1_CROSSWALK_2026-12-10.md` — primary-source review of Korec 1992, including Theorem 5.1.
- `LITERATURE_SUPPLEMENT_KOREC_MACLEOD_LAGRANGE_2026-12-10.md` — prior-art review and theorem scope.
- `VALUATION_LEADER_STAR_THEOREM_2026-12-10.md`, `GLOBAL_STAR_DIVISOR_CONSTRAINT_2026-12-10.md`, and `ODD_SIX_LEG_PRODUCT_PARITY_CONSTRAINT_2026-12-10.md` — prime-local and global normalized-leg constraints that remain available for the five-prime case.


## M-113 star-concentration consequence

Since the four pairwise-coprime leader factors multiply to \(N_{\rm odd}\), the M-110 bound \(\omega(N_{\rm odd})\ge5\) forces \(\omega(N_X)\ge2\) for at least one of the four vertices. The exact global star-divisor theorem then says that any two normalized legs incident to this vertex have common \(N_{\rm odd}\)-part exactly \(N_X\), while the complementary triangle legs are coprime to \(N_X\). This is M-113; see [FIVE_PRIME_STAR_CONCENTRATION_2026-12-10.md](FIVE_PRIME_STAR_CONCENTRATION_2026-12-10.md). It is a conditional structural corollary, not a further lower bound on \(\omega(N_{\rm odd})\).


## M-115 common-core consequence

Combining this conditional bound \(\omega(N_{\rm odd})\ge5\) with M-114's branch-independent divisibility \(N_{\rm odd}\mid\gcd(Q_A,Q_B,Q_C,Q_D)\) shows that at least five distinct odd primes divide all four vertex-star products simultaneously. See [FIVE_PRIME_COMMON_CORE_FOUR_STAR_CONSTRAINT_2026-12-10.md](FIVE_PRIME_COMMON_CORE_FOUR_STAR_CONSTRAINT_2026-12-10.md). This is a transport of the existing five-prime bound, not a stronger lower bound on \(\omega(N_{\rm odd})\).
