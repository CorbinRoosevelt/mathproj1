# Four-prime equality rigidity for a hypothetical perfect cuboid

**Date:** 2026-12-10  
**Claim:** M-109  
**Status:** conditional global necessary condition. The implication is a hand proof from M-80 (the externally source-inspected edge-prime theorem), primitive gcd-atom support, and the integral cuboid equation. It is not a nonexistence theorem and does not improve M-108's unconditional-in-scope lower bound without its imported hypothesis.

## 1. Main statement

Let (A,B,C) be the three edges of a hypothetical primitive perfect cuboid, with (A) the odd edge and (B,C) even, and let (D) be its integral space diagonal. Put
[
N_{m odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2)).
]

Assume M-80: (A) has at least three distinct odd prime divisors and each of (B,C) has at least two. Then M-108 gives (\omega(N_{\rm odd})\ge4). M-109 sharpens the equality case:

**Four-prime rigidity theorem.** If
[
\boxed{\omega(N_{\rm odd})=4,}
]
then all of the following hold.

1. The four primes of (N_{\rm odd}) are exactly the four distinct odd primes dividing (ABC); there are no additional primes dividing (D).
2. Exactly one of the four primes divides only one of (A,B,C), and that prime also divides (D). Call it (p_D). The other three primes each divide exactly two of (A,B,C).
3. Consequently (D=p_D^d) for some (d\ge1), and (p_D) divides exactly one edge (X\in\{A,B,C\}) as well as (D). In gcd-atom notation, exactly one diagonal atom (q_X=\gcd(X,D)) is nontrivial; the other two diagonal atoms are 1.
4. The diagonal prime is forced to split in (\mathbb Q(i)):
[
\boxed{p_D\equiv1\pmod4.}
]
5. Up to the interchange (B\leftrightarrow C), the support multiset of the three remaining primes on the edge set ({A,B,C}) is exactly one of
[
\{AB,AC,BC\},\qquad
\{AB,AC,AC\},\qquad
\{AB,AB,AC\}.
]
Here a repeated pair means two distinct primes with the same two-edge support. These are the complete equality patterns, not merely examples.

Equivalently, the four-prime case forces the space diagonal to be a pure power of a single prime, and that prime must be carried by one and only one of the three diagonal gcd atoms. This is a substantial rigidity statement: the abstract four-prime incidence sharpness witness in M-108 cannot be realized with a vertex-singleton prime alone; the singleton among (A,B,C) must be the diagonal-spoke prime that accounts for every prime divisor of (D).

## 2. Proof

Let (S\) be the set of distinct odd primes dividing (ABC). For (p\in S), let (m(p)\) be the number of edges among (A,B,C) divisible by (p). Since the three edge gcd atoms are pairwise coprime and (\gcd(A,B,C)=1), we have
[
1\le m(p)\le2.
]
M-80 supplies at least seven incidences:
[
\sum_{p\in S}m(p)
=\omega_{\rm inc}(A)+\omega_{\rm inc}(B)+\omega_{\rm inc}(C)
\ge3+2+2=7.
]
Thus (2|S|\ge7), so (|S|\ge4). Since (S\subseteq\{p:p\mid N_{\rm odd}\}) and the equality hypothesis gives (\omega(N_{\rm odd})=4), we get (|S|=4) and every prime of (N_{\rm odd}) divides (ABC).

Now (D>1), and (D) is odd for a primitive cuboid with one odd and two even edges. Every prime divisor of (D) therefore belongs to (N_{\rm odd}), hence to (S). A prime dividing (D) cannot divide two of (A,B,C): that would make it divide three of (A,B,C,D), contradicting pairwise coprimality of the six physical gcd atoms. Therefore every prime divisor of (D) is a singleton-support prime in the three-edge incidence pattern.

There must be at least one such singleton because (D>1). There can be at most one: with four primes total, two singleton supports would give at most (2+2+1+1=6) incidences, contradicting the lower bound seven. Hence there is exactly one singleton-support prime (p_D), it is the only prime dividing (D), and (D=p_D^d). It divides exactly one edge (X\in\{A,B,C\}). Thus (q_X=\gcd(X,D)>1) and the other two diagonal gcd atoms are 1.

The incidence total is now exactly seven: the singleton contributes one and each of the other three primes contributes two. The three edge degrees must therefore be exactly ((3,2,2)), with the degree-three vertex being the odd edge (A). Enumerating the three pair-support labels among (AB,AC,BC), with one singleton at (A), (B), or (C), gives precisely the three displayed multisets (up to swapping (B,C)). This is a six-case finite combinatorial classification; the companion audit enumerates all ordered support assignments.

Finally, (p_D\mid X,D), while (p_D) divides neither of the other two edges (Y,Z). Reducing
[
D^2=X^2+Y^2+Z^2
]
modulo (p_D) gives (Y^2+Z^2\equiv0\pmod{p_D}). Since (p_D\nmid YZ), the ratio (Y/Z) is a square root of (-1) modulo (p_D). For odd prime (p_D), this is equivalent to
[
p_D\equiv1\pmod4.
]
All claims follow. \(\square\)

## 3. Atom-level forms of the three equality patterns

Use (u=\gcd(A,C)), (v=\gcd(A,B)), (e=\gcd(B,C)), and (q_A,q_B,q_C) for the three diagonal gcd atoms.

- **Diagonal spoke at A:** (q_A=p_D^{\alpha}>1), (q_B=q_C=1); the three pair-prime supports are (AB,AC,BC), one distinct prime in each of (v,u,e).
- **Diagonal spoke at B:** (q_B=p_D^{\alpha}>1), (q_A=q_C=1); the pair-prime supports are (AB,AC,AC). Thus (v) has one distinct prime divisor, (u) has two, and (e=1).
- **Diagonal spoke at C:** (q_C=p_D^{\alpha}>1), (q_A=q_B=1); the pair-prime supports are (AB,AB,AC). Thus (v) has two distinct prime divisors, (u) has one, and (e=1).

In each line, “one/two distinct prime divisors” means exactly that many distinct prime labels; their exponents are unrestricted by this theorem. The pairwise coprimality of the six atoms is preserved. The atom (q_X) is a power of (p_D), and (D) is a power of (p_D).

## 4. Crosslink to the weighted-star and matching-triangle constraints

M-83/M-107 apply prime by prime to all four primes in this equality case. The three ordinary-pair primes have support on an ordinary edge of the physical (K_4); the diagonal prime (p_D) has support on the single diagonal atom (q_X). The weighted-star decoder therefore gives three occupied normalized-leg coordinates for each of these four primes, with the sum/gap profile identifying its supporting atom and leader.

M-109 adds information not contained in M-107's scalar product parity: it restricts the *global prime support architecture* when the lower bound is attained. It also gives a sharp next target: prove that the three atom configurations in §3 are incompatible with the simultaneous E1 square split, the six-Gaussian shared-side equations, or the genus-five local image. No such incompatibility is claimed here.

The (p_D\equiv1\pmod4) conclusion is consistent with the existing Gaussian split-prime framework and with the diagonal-atom support restrictions; it does not determine a Gaussian orientation sign or a Kummer half-angle sign.

## 5. Scope and limitations

- Conditional on M-80's externally formalized edge-prime lower bounds. The external Lean project was source-inspected but not rebuilt here.
- Applies only to the equality case (\omega(N_{\rm odd})=4); M-108 already gives the conditional lower bound (\omega(N_{\rm odd})\ge4).
- Does not prove that any of the three patterns is realized by a cuboid.
- Does not prove (\omega(N_{\rm odd})\ge5); the four-prime case is reduced to the rigid prime-power-diagonal configurations above.
- Does not contradict the cuboid equations, E1, or the genus-five Kummer conditions.
- The finite script checks the combinatorial classification only; the proof of the arithmetic implications is the argument above.
- External priority for this exact equality-case classification has not been separately established.

## 6. Reproducibility

Run `four_prime_equality_rigidity_audit.py`. It enumerates every ordered assignment of four distinct prime labels to the six allowed nonempty supports of size at most two on (A,B,C), imposes the M-80 degree lower bounds and the existence of a singleton needed to support (D>1), and verifies that the three listed patterns (with (B,C) interchange) are exhaustive.

## Crosslinks

- `FOUR_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md` — M-108 lower bound and incidence-count sharpness.
- `VALUATION_LEADER_STAR_THEOREM_2026-12-10.md` and `WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md` — M-83 prime-local star and weighted atom decoder.
- `GLOBAL_STAR_DIVISOR_CONSTRAINT_2026-12-10.md` and `ODD_SIX_LEG_PRODUCT_PARITY_CONSTRAINT_2026-12-10.md` — M-83/M-107 global normalized-leg consequences.
- `CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md` — six pairwise-coprime physical gcd atoms.
- `THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md` and `COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md` — matching triangles and Gaussian shared-side constraints.
- `BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md` — E1 square split to test against the three rigid atom cases.


## Corollary via Korec (M-110)

The prime-power diagonal forced by the equality case is impossible by Korec 1992, Theorem 5.1. Consequently M-109's three formal equality patterns are all eliminated for a perfect cuboid, once M-80 is assumed; see FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md for the resulting conditional lower bound omega(N_odd)>=5.
