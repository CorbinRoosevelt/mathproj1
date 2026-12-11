# Primary-source audit: E1 blockers, Gaussian valuation cancellation, and the physical atom matrix

**Date:** 2026-12-10  
**Branch:** `research/internet-update-2026-12-09`  
**Purpose:** record a focused primary-source re-read of Peschmann's master-hit paper using the repository's new K4 atom, signed-gcd, torsion-valuation, and nested-Gaussian vocabulary. No new cuboid obstruction is claimed.

## 1. Primary-source status correction

The arXiv HTML text for arXiv:2605.00573 is titled **“Odd-exponent blockers and a Mordell–Weil construction of Euler bricks”** (HTML header, lines 46–60), while some abstract mirrors and the current source-registry entry use “Exponent-one blockers…”. More importantly, the paper explicitly labels the universal exponent-one assertion **Conjecture 4.1** and says it is not proved (lines 225–248). It is verified on the finite set of 151,575 completely factorised Master-Hits. Its stronger reduction, Conjecture E1 / Conjecture 4.14, says that the coprime normalized pair ((\xi,\eta)) never has square sum; this too is conjectural (lines 320–343, 368).

The paper rigorously certifies that its 1,284,670 generated Master-Hits are not perfect cuboids by exact integer square checks (lines 281–286). This finite output is not a universal theorem. The 411 Mordell–Weil fibres are a construction/search output, not a proof that all fibres or all rational points have been exhausted.

**Parametrization-scope caution.** The 2605.00573 paper explicitly says it does *not* claim that every primitive body cuboid arises from a Master-Hit (Remark 2.3, lines 129–131). The companion 2604.28072 fiber paper is described as proving a structural classification of every primitive Euler-brick in standard master-tuple form. These statements may use different conventions or versions of “primitive Euler-brick” / “body cuboid”; they should not be silently merged. The repository's completeness statement should continue to cite the 2604.28072 theorem with its exact hypotheses and coordinate conventions, while the 2605.00573 construction should be described as a forward construction unless the two papers' definitions are reconciled directly.

## 2. Exact Gaussian facts from the primary text

Write
[
X=W_1U_2,qquad Y=U_1V_2,qquad f_1=X^2+Y^2,
]
and
[
g_0=\gcd(X,Y),quad \xi=X/g_0,quad\eta=Y/g_0.
]
Peschmann's Lemma 4.13 gives (f_1=g_0^2(\xi^2+\eta^2)) with (gcd(\xi,\eta)=1) (lines 320–335).

The repository's M-04 factorization is the exact refinement
[
g_0=\delta c,qquad
\delta=\gcd(U_1,U_2),quad c=\gcd(W_1,V_2),quad \gcd(\delta,c)=1.
]
Thus the literature's primitive pair ((\xi,\eta)) is already expressed in repository Euclid factors:
[
\xi=(W_1/c)(U_2/\delta),qquad
\eta=(U_1/\delta)(V_2/c).
]
This is an exact formula correspondence, not merely a thematic similarity.

For an odd prime (p), set
[
\alpha_p=v_p(W_1U_2),qquad \beta_p=v_p(U_1V_2).
]
Peschmann's Proposition 4.10 (lines 293–311) gives:
- if (\alpha_p\ne\beta_p), then (v_p(f_1)=2\min(\alpha_p,\beta_p)), hence the valuation is even;
- if (\alpha_p=\beta_p), then only (v_p(f_1)\ge 2\alpha_p) is forced, because cancellation can raise the valuation.

Therefore **every odd-exponent blocker must occur in the equal-coordinate-valuation/cancellation regime** (\alpha_p=\beta_p). For split primes (p\equiv1\pmod4), the blocker condition is equivalently parity-asymmetry between the two conjugate Gaussian valuations of (X+iY) (Remark 4.11, lines 312–314). This gives a useful two-stage local filter:
1. unequal valuations of the two rational coordinates automatically rule out a blocker;
2. equal valuations are necessary but not sufficient; one must inspect the Gaussian conjugate factors or the higher-order cancellation.

The paper also records that no fully factored database example has (v_5(f_1)=1) (Remark 4.12, lines 315–319). This is an empirical observation, not a theorem. It is compatible with the repository's exact result that the prime 5, when it occurs in a primitive Euler brick, occupies exactly one physical gcd atom: atom support and the valuation of the separate E1 norm are different data.

## 3. Crosswalk to repository structures

| Primary-source object | Repository object | Exact relationship / limitation |
|---|---|---|
| (g_0=\gcd(W_1U_2,U_1V_2)) | M-04 master-tuple gcd split | Exact identity (g_0=\delta c), with coprime factors; already proved internally. |
| Primitive E1 pair ((\xi,\eta)) | M-39/M-40 nested Gaussian normalizations | Same normalized E1 coordinates; M-39 adds the simultaneous master-square relation and M-40 glues the three primitive triangles. |
| ((\alpha_p,\beta_p)) equality/cancellation test | M-32 atom valuation magnitudes and M-34 unified local fingerprint | The literature supplies a necessary local filter for odd blockers; repository data records atom/endpoint valuations. No general formula yet equates ((\alpha_p,\beta_p)) with the M-32 support coordinates in every branch. |
| Gaussian conjugate parity imbalance | M-38 signed-gcd torsion residue character | Both distinguish signed factor channels. M-41 now proves the exact map: gcd(am+bn,an+bm)=d_{+-}d_{-+} and gcd(am-bn,an-bm)=d_{++}d_{--}; for p|q_A this is exactly the M-38 rho_1 sign split. See GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md. |
| 29-parameter-coprime blocker | M-25 physical (N_i) prime allocation; M-32 atom-supported primes | Distinct prime populations: a blocker is required to avoid every canonical master expression; a physical (N_i)-prime is deliberately supported on a physical edge. Never identify them. |
| (v_5(f_1)\ne1) on the finite data | M-22/M-32/M-36–M-38 five-adic results | Compatible but logically independent. The unique physical 5-atom theorem does not imply an E1 valuation statement. |

## 4. A useful new local question

The next sharp calculation is not “does a blocker prime lie in an atom?” but:

> For each physical atom support type and each signed gcd channel, can one characterize the locus where (v_p(W_1U_2)=v_p(U_1V_2)), and then compute the Gaussian conjugate valuation difference?

This separates three stages that were previously easy to conflate:
- **physical support:** which of the six K4 gcd atoms contains (p);
- **coordinate balance:** whether the two E1 summands have equal (p)-adic valuation;
- **Gaussian orientation:** whether the two primes above (p\equiv1\pmod4) have unequal valuation parity.

A divisor/incidence matrix should therefore be at least three-layered (atom support, E1 coordinate valuations, Gaussian conjugate signs), rather than trying to encode all three in one F2 support bit. M-22 reconstructs the first layer from six observations; M-32 addresses valuation magnitudes in the torsion map; the missing map is the second-to-third-layer Gaussian orientation.

A concrete first test is to pull back (X+iY=W_1U_2+iU_1V_2) through the signed master-tuple factors (am\pm bn), (an\pm bm), then compare its Gaussian prime divisors with the four signed gcd channels used in M-38. Peschmann's Proposition 4.21 proves that its two displayed Gaussian gcd channels have disjoint rational-prime support (lines 397–407); the repository's four-channel orientation is finer, so an explicit factorization is required before claiming equality.

## 5. Literature and verification record

Primary source read directly:
- René Peschmann, arXiv:2605.00573, HTML: <https://arxiv.org/html/2605.00573> (especially §§2, 4.1–4.5, 6–7).
- René Peschmann, arXiv:2604.09328: <https://arxiv.org/abs/2604.09328>.
- René Peschmann, arXiv:2604.28072: <https://arxiv.org/abs/2604.28072>.

Related repository files:
- `MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md`
- `QA_SIGNED_GCD_TORSION_CHARACTER_AND_E1_BLOCKERS_2026-12-10.md`
- `NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md`
- `THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md`
- `UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md`
- `LITERATURE_KEYWORD_SWEEP_KUMMER_ATOM_SURFACE_LFUNCTION_2026-12-10.md`

**Status:** literature crosswalk and primary-source correction only. No claim-ledger entry is added, and no global obstruction is proved.


## M-41 exact channel identification

The previous open item is resolved. Peschmann's 2604.28072 Theorem 2.1 already proves that the Gaussian gcd channels are disjoint and multiply to g; M-41 makes their exact signed-channel decomposition explicit as complementary two-channel bundles of the four signed master gcds. Their exact identities, proof, 543,169-tuple regression, and q_A blocker consequence are recorded in GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md. The residual symmetric Gaussian-prime part remains unclassified. This is a repository cross-coordinate refinement, not a claim that the g_+g_- structure itself is new.
