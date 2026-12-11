# Odd total valuation of the six matching-triangle legs

**Date:** 2026-12-10  
**Claim:** M-107  
**Status:** exact global necessary condition for every hypothetical primitive perfect cuboid with integral body diagonal. It is a scalar consequence of the branch-independent weighted valuation-leader star theorem (M-83), but is not merely its binary support statement. It gives a parity constraint on the *total multiplicity* of every prime dividing the odd squarefree area class.

## 1. Definitions

Let
\[
K_A=uvq_Bq_C,\quad K_B=veq_Aq_C,\quad K_C=ueq_Aq_B
\]
and let the six normalized legs of the three primitive matching triangles be
\[
L_{AD}=AD/K_A,\quad L_{BC}=BC/K_A,\quad
L_{BD}=BD/K_B,\quad L_{AC}=AC/K_B,\quad
L_{CD}=CD/K_C,\quad L_{AB}=AB/K_C.
\]
Put
\[
\mathcal P=L_{AD}L_{BC}L_{BD}L_{AC}L_{CD}L_{AB},
\qquad N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2)).
\]

## 2. Theorem: odd total valuation

For every odd prime \(p\mid N_{\rm odd}\),
\[
\boxed{v_p(\mathcal P)\equiv1\pmod2.}
\tag{1}
\]
Consequently,
\[
\boxed{\gcd(N_{\rm odd},\mathcal P)=N_{\rm odd}.}
\tag{2}
\]
More precisely, for every such p, \(\mathcal P/N_{\rm odd}\) has even p-adic valuation. Thus the six-leg product carries each odd prime of the cuboid's squarefree area class to an odd total multiplicity, not merely to positive support.

This is a global integer constraint, not a claim that \(\mathcal P/N_{\rm odd}\) is a square: primes outside \(N_{\rm odd}\) are not controlled.

## 3. Proof

Fix odd \(p\mid N_{\rm odd}\), and write
\[
(a,b,c,d)=(v_p(A),v_p(B),v_p(C),v_p(D)).
\]
Pairwise coprimality of the six physical gcd atoms implies that the support among the four vertices is either a singleton or one physical edge. Since \(p\mid\operatorname{sf}(ABCD/2)\),
\[
a+b+c+d\equiv1\pmod2.
\]
The exact matching-normalizer formulas give
\[
\begin{aligned}
v_p(L_{AD})&=\max(a+d-b-c,0),&
v_p(L_{BC})&=\max(b+c-a-d,0),\\
v_p(L_{BD})&=\max(b+d-a-c,0),&
v_p(L_{AC})&=\max(a+c-b-d,0),\\
v_p(L_{CD})&=\max(c+d-a-b,0),&
v_p(L_{AB})&=\max(a+b-c-d,0).
\end{aligned}
\]

If the support is a singleton with positive valuation \(r\), exactly three incident legs have valuation \(r\), and the other three are units. Hence
\[
v_p(\mathcal P)=3r\equiv r\equiv1\pmod2.
\]

If the support is an edge with endpoint valuations \(r,s>0\), then \(r+s\) is odd, so \(r\ne s\). Assume \(r>s\). The weighted-star theorem gives three positive leg valuations
\[
r+s,\quad r-s,\quad r-s,
\]
and the other three are zero. Therefore
\[
v_p(\mathcal P)=(r+s)+2(r-s)=3r-s
\equiv r+s\equiv1\pmod2.
\]
The case \(s>r\) is symmetric. This proves (1). Since \(N_{\rm odd}\) is squarefree and every one of its primes divides \(\mathcal P\), (2) follows. The same calculation shows that \(v_p(\mathcal P/N_{\rm odd})\) is even for each \(p\mid N_{\rm odd}\). \(\square\)

## 4. Equivalent weighted-star interpretation

For each p|N_odd, the three positive entries in the six-leg valuation vector have one of two forms:
- singleton vertex support: \((r,r,r)\), with r odd;
- two-vertex atom support: \((r+s,|r-s|,|r-s|)\), with r+s odd.

Their sum is always odd. The conclusion is invariant under all permutations of the four physical vertices and does not depend on the all-odd rank-two Kummer-T branch.

The result can also be read as a parity check on the weighted K4 star: the star has three occupied edges, and its total edge-weight is odd. The binary star theorem alone only counts occupied edges; the weighted profile is what forces the odd total multiplicity.

## 5. Composition with the all-odd T-branch Euclid-factor law

Under the additional all-odd rank-two Kummer-T hypotheses, M-86 identifies the p-divisible half-leg factor in each of the three matching triangles. Thus the odd valuation in (1) is the sum of the three exact Euclid-factor valuations selected by the weighted star. M-85 separately says that the distinguished factors \(C_i=m_i(m_i+n_i)\) have an even number of odd p-valuations (zero or two). These are complementary parity checks: (1) concerns the product of the six *normalized legs*, while M-85 concerns one distinguished factor in each Euclid pair. They must not be conflated.

This creates a useful global audit target: any proposed simultaneous Euclid-parameter realization must satisfy both the odd six-leg total (1) and the even-weight cross-triangle \(C_i\)-code at every odd p|N.

## 6. Scope and limitations

- Applies to every odd p dividing \(N=\operatorname{sf}(ABCD/2)\) for every hypothetical primitive perfect cuboid with integral body diagonal.
- Does not constrain p=2 or primes outside N.
- Does not assert \(\mathcal P/N_{\rm odd}\) is globally a square.
- Does not prove that the prime-by-prime local patterns can be simultaneously realized by integer Euclid pairs.
- It is a necessary global constraint, not a contradiction or a nonexistence theorem.
- It is a direct weighted corollary of M-83; external priority for this scalar packaging has not been separately established.

## 7. Reproducibility

Run \`odd_six_leg_product_parity_audit.py\`. It enumerates singleton supports and all six two-vertex supports with positive endpoint valuations up to a fixed bound, retaining exactly the odd-total-valuation cases. It checks the six exact normalized-leg formulas, the three-edge star, the weighted sum/gap profile, and the odd total valuation. The script is a finite regression audit; the proof above is universal.

## Crosslinks

- \`VALUATION_LEADER_STAR_THEOREM_2026-12-10.md\` — M-83 unweighted star support.
- \`WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md\` — M-83 exact sum/gap profiles.
- \`GLOBAL_STAR_DIVISOR_CONSTRAINT_2026-12-10.md\` — simultaneous endpoint-factor gcd identities.
- \`WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md\` — M-86 local Euclid-factor placement.
- \`CROSS_TRIANGLE_EUCLID_FACTOR_COMPENSATION_2026-12-10.md\` — M-85 even-weight distinguished-factor code.

\n\n## M-112 exponent refinement

The exact weighted valuation profile proves more than oddness: primes supported on a singleton vertex occur in the six-leg product to exponent \(3r\ge3\), while primes supported on a two-vertex physical gcd atom occur to exponent \(3r-s\ge5\). With \(N_1,N_2\) the corresponding squarefree support products, this gives \(N_1^3N_2^5\mid\mathcal P\). See [CUBIC_SIX_LEG_DIVISIBILITY_CONSTRAINT_2026-12-10.md](CUBIC_SIX_LEG_DIVISIBILITY_CONSTRAINT_2026-12-10.md). M-107 is therefore the parity shadow of M-112.
