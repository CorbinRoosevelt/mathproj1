# Weighted valuation-leader star theorem: exact local reconstruction from the three matching triangles

**Date:** 2026-12-10  
**Status:** hand theorem for every hypothetical primitive perfect cuboid at every odd prime \(p\mid N=\operatorname{sf}(ABCD/2)\), composed with M-32 only when its all-odd rank-two Kummer-\(T\) hypotheses are imposed. This refines the unweighted valuation-leader star theorem; it is not a global obstruction or an external novelty claim.

## 1. Setup

Use the three primitive matching-derived triangles
\[
T_A=(AD/K_A,BC/K_A,EF/K_A),\quad
T_B=(BD/K_B,AC/K_B,EG/K_B),\quad
T_C=(CD/K_C,AB/K_C,FG/K_C),
\]
with
\[
K_A=uvq_Bq_C,\quad K_B=veq_Aq_C,\quad K_C=ueq_Aq_B.
\]
Order their six normalized legs as
\[
L=(AD/K_A,\ BC/K_A,\ BD/K_B,\ AC/K_B,\ CD/K_C,\ AB/K_C).
\]
For an odd prime \(p\mid N\), write
\[
(a,b,c,d)=(v_p(A),v_p(B),v_p(C),v_p(D)).
\]
The valuation-leader star theorem says there is a unique largest coordinate, say at vertex \(X\), and exactly the three \(L\)-coordinates corresponding to edges incident to \(X\) have positive valuation.

## 2. Exact weighted statement

The six normalized-leg valuations are
\[
\begin{aligned}
\ell_{AD}&=\max(a+d-b-c,0),&
\ell_{BC}&=\max(b+c-a-d,0),\\
\ell_{BD}&=\max(b+d-a-c,0),&
\ell_{AC}&=\max(a+c-b-d,0),\\
\ell_{CD}&=\max(c+d-a-b,0),&
\ell_{AB}&=\max(a+b-c-d,0).
\end{aligned}
\]
Let \(S_X\) denote the three coordinates incident to the unique largest vertex \(X\). Their positive values have the following exact profiles.

| Prime support | Center | Three positive star-leg valuations |
|---|---|---|
| singleton \(X\) | \(X\) | \((r,r,r)\), where \(r=v_p(X)\) |
| ordinary atom \(AB\), leader \(A\) or \(B\) | leader | one value \(a+b\), two values \(|a-b|\); the sum occurs on \(AB/K_C\) |
| ordinary atom \(AC\), leader \(A\) or \(C\) | leader | one value \(a+c\), two values \(|a-c|\); the sum occurs on \(AC/K_B\) |
| ordinary atom \(BC\), leader \(B\) or \(C\) | leader | one value \(b+c\), two values \(|b-c|\); the sum occurs on \(BC/K_A\) |
| diagonal atom \(AD\), either leader | leader | one value \(a+d\) on \(AD/K_A\), two values \(|a-d|\) on the other two star edges |
| diagonal atom \(BD\), either leader | leader | one value \(b+d\) on \(BD/K_B\), two values \(|b-d|\) on the other two star edges |
| diagonal atom \(CD\), either leader | leader | one value \(c+d\) on \(CD/K_C\), two values \(|c-d|\) on the other two star edges |

Here an ordinary-atom row lists the values on the three star edges; the two repeated gap values occupy the other two edges incident to the leader. The order of those three values is geometrically determined, not an arbitrary multiset.

### Proof

Pairwise coprimality of the six physical gcd atoms implies that the support of \(p\) among \(A,B,C,D\) is either a singleton or one pair. Since \(p\mid N\), the sum \(a+b+c+d\) is odd. In a two-vertex support, the two positive endpoint valuations therefore have opposite parity and cannot be equal; the larger is the unique leader.

The displayed six formulas follow by subtracting the relevant normalizer minimum from the two unnormalized legs in each matching triangle. If the support is a singleton \(X\), substitution gives valuation \(r\) on each edge incident to \(X\) and zero elsewhere. If the support is an ordinary edge, for example \(AB\), with \(a>b>0\), substitution gives
\[
v_p(AD/K_A)=a-b,\quad
v_p(AC/K_B)=a-b,\quad
v_p(AB/K_C)=a+b.
\]
The case \(b>a\) is the same with center \(B\). The \(AC\) and \(BC\) cases follow by the corresponding explicit vertex permutations. If the support is a diagonal edge, for example \(AD\), with \(a>d>0\), substitution gives
\[
v_p(AD/K_A)=a+d,\quad v_p(AC/K_B)=v_p(AB/K_C)=a-d.
\]
The reverse leader and the other two diagonal edges are symmetric. This proves every row.

## 3. Composition with exact torsion magnitudes

Under the additional all-odd rank-two Kummer-\(T\) hypotheses, M-32 gives the magnitude of the unique nonunit half-angle parameter:

- ordinary atom \(AB,AC,BC\): \(|v_p(t_i)|\) is the endpoint gap;
- diagonal atom \(AD,BD,CD\): \(|v_p(t_i)|\) is the endpoint sum;
- singleton \(A,B,C\): \(|v_p(t_i)|\) is the lone vertex valuation.

Thus the weighted star alone reconstructs the support atom and the two positive endpoint valuations, unordered, in every two-vertex case: the unique sum-leg identifies the supporting physical edge, while the repeated gap and sum recover the endpoints. M-32 then supplies an independent torsion-magnitude cross-check in the T branch:

- **ordinary atom:** the unique sum-leg value \(s=r_1+r_2\), together with the repeated gap \(g=|r_1-r_2|\), gives \(\{r_1,r_2\}=\{(s+g)/2,(s-g)/2\}\);
- **diagonal atom:** the sum-leg value \(s=r_X+r_D\) and repeated gap \(g=|r_X-r_D|\) recover \(\{r_X,r_D\}=\{(s+g)/2,(s-g)/2\}\). M-32 predicts \(|v_p(t_i)|=s\) on a diagonal atom;
- **singleton:** the common star value is \(r_X\), already the M-32 torsion magnitude.

The center identifies the larger endpoint in the two-vertex cases. In the ordinary case the sum-leg coordinate also identifies which physical ordinary atom is supporting \(p\). In the diagonal case the star center and the fact that the second endpoint is \(D\) identify the diagonal atom.

This is a local reconstruction theorem: in the T branch, the three normalized-triangle valuations plus the torsion magnitude recover the complete nonzero vertex-valuation data at \(p\), up to the harmless ordering of the two endpoints before the leader is applied. It does not recover the sign of \(v_p(t_i)\), which remains the Gaussian orientation character of M-35/M-42.

## 4. Why this adds information beyond the unweighted star

The unweighted star vector only says which three normalized legs are divisible by \(p\). The weighted profile distinguishes singleton support from every two-vertex atom support. For every atom edge—ordinary or diagonal—one incident normalized leg, exactly the leg corresponding to the supporting physical edge, carries the endpoint **sum**; the other two carry the **gap**. M-32 then distinguishes the two edge types by whether the torsion magnitude is the gap (ordinary edge) or the sum (diagonal edge).

This provides a second, valuation-level decoder complementary to M-22's parity decoder of the six physical gcd atoms. M-22 identifies atom parity from six binary observations; the weighted star reads the endpoint valuation geometry after the three matching normalizations. Their coordinates are not the same and should not be conflated.

## 5. Cross-system implications and research questions

1. **Kummer/E1 augmentation.** Combine the weighted star with the M-34/M-46 sparse sum-Kummer edge and the M-49 E1 support class. Does the recovered pair \((r_X,r_Y)\), together with the Gaussian sign, determine the local half-coordinate valuation on the four genus-five elliptic quotients?
2. **Exceptional prime 5.** The unique-atom theorem makes the physical atom one-hot at \(p=5\). The weighted star would then distinguish its endpoint valuation profile, while M-43 says every diagonal-atom prime splits in \(\mathbb Z[i]\). This is a sharper local fingerprint, but no incompatibility has been proved.
3. **Prime 3.** In the T branch diagonal atoms are excluded for \(p=3\). The weighted profile therefore restricts a 3-prime to an ordinary atom or singleton support; compare its recovered endpoint gap with the unequal defect orders of the two unit torsion coordinates. No signed allocation theorem follows yet.
4. **Global divisor pullback.** The weighted profiles suggest a valuation-incidence matrix from physical vertex divisors to the six normalized-leg divisors. Computing this matrix on a suitable integral model of the genus-five curve may connect the physical \(K_4\) cut code to the four correlated elliptic halves.

## 6. Scope and non-results

- The weighted geometric profile holds for odd \(p\mid N\) in any hypothetical primitive perfect cuboid with integral body diagonal.
- The reconstruction using \(|v_p(t_i)|\) requires M-32's all-odd rank-two Kummer-\(T\) hypotheses.
- The sign of \(v_p(t_i)\), the E1 side allocation, and the local half-Kummer classes are not recovered.
- No local state is asserted globally realizable; no Selmer obstruction, height bound, or nonexistence theorem follows.
- The result is a repository-level synthesis. External priority has not been exhaustively searched.

## 7. Reproducibility and crosslinks

Run weighted_valuation_star_audit.py. It exhausts singleton supports and all six two-vertex supports with positive endpoint valuations up to the stated bound, retaining the odd-sum condition for two-vertex supports. It checks the exact six normalized-leg formulas, unique leader, star support, weighted profiles, and the endpoint reconstruction identities. The finite audit corroborates the formulas; the universal proof is the support-by-support calculation above.

Related:
- VALUATION_LEADER_STAR_THEOREM_2026-12-10.md — unweighted geometric theorem and K4 cut-code interpretation.
- THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md — T-branch torsion-index label of the star.
- EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md — M-32 exact torsion magnitudes.
- THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md — three perfect matchings and complementary four-cycle normalizers.
- UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md — torsion, genus-five sum-Kummer, and E1 fingerprint.
- CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md — physical atom/master/E1/Kummer crosswalk.
- MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md — binary atom reconstruction.
- K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md — physical atom cut/cycle spaces.

## External 2-adic comparison and boundary

The AMRAL (g=p^2q) common-hypotenuse analysis gives a separate 2-adic valuation profile for seven Gaussian even-leg states, with exceptional cancellation when the two Gaussian parameter products have matching 2-adic order. This is a useful model for a possible 2-adic companion to M-83, but it is not the same object: M-83 concerns odd (p\mid N), physical gcd-atom support, and six matching-normalized legs; the AMRAL states concern representations of a fixed body-diagonal square and use Gaussian angle labels. The exact translation to (q_A,q_B,q_C) primitive body triangles remains open.

## Geometric S4 context (M-84)

The K4 vertex-star in M-83 is the same edge-incidence geometry underlying the S4 action on the cuboid surface's four square-coordinate labels. M-84 identifies the six gcd atoms with the six K4 pair-sum edge labels and transports S4 into the M-22 observation basis. The weighted star adds endpoint sum/gap data to this incidence representation; the geometric S4 action itself does not guarantee preservation of the positive integral locus. See S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md.


## M-85 crosslink: star legs and Euclid compensation factors

M-83 identifies the unique p-divisible leg in each matching-triangle star from the weighted K4 valuation profile. M-85 adds the complementary Euclid-factor orientation: C_i=m_i(m_i+n_i) has odd p-valuation exactly when the selected t_i is negative, while for unit triangles C_j has odd valuation exactly when t_j=-1 mod p. The remaining task is to identify, in each star row, whether the p-divisible leg contributes the m_j, m_j+n_j, n_j, or m_j-n_j factor. See CROSS_TRIANGLE_EUCLID_FACTOR_COMPENSATION_2026-12-10.md.


## M-86: exact Euclid factor on each weighted-star leg

M-86 completes the local factor identification: for every odd p|N in the all-odd rank-two T branch, each matching triangle has one p-divisible leg from the M-83 star; M-25 selects the unique nonunit t_i triangle; and the sign/residue of t_j identifies which of m_j,n_j,m_j-n_j,m_j+n_j contains p. See WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md. The remaining task is global simultaneous compatibility across all primes.


## M-92 scalar product-parity corollary

Summing the three positive weighted-star leg valuations gives an odd integer at every odd p|N: 3r for singleton support, or 3r-s when the leader valuation is r and the other endpoint valuation is s. Therefore the product of all six normalized matching-triangle legs has odd p-adic valuation at every p|N, and its gcd with N_odd is exactly N_odd. This is a scalar consequence of the weighted profile, not a stronger local classification. See ODD_SIX_LEG_PRODUCT_PARITY_CONSTRAINT_2026-12-10.md and odd_six_leg_product_parity_audit.py.
