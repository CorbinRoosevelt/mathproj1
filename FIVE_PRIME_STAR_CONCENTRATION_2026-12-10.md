# Five-prime concentration in a normalized-leg vertex star

**Date:** 2026-12-10  
**Claim:** M-113  
**Status:** conditional global necessary condition for every hypothetical primitive perfect cuboid with integral body diagonal. It combines the M-110 five-prime lower bound with the branch-independent M-83/global star-divisor theorem. It is a new repository-level synthesis, not an absolute literature-priority claim and not a nonexistence theorem.

## 1. Definitions

Let \(A,B,C\) be the three edges and \(D\) the integral space diagonal of a hypothetical primitive perfect cuboid. Put
\[
N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2)).
\]
For each odd prime \(p\mid N_{\rm odd}\), the six-atom support theorem and the odd total valuation imply that the four valuations \(v_p(A),v_p(B),v_p(C),v_p(D)\) have a unique largest entry. Denote its vertex by \(X(p)\in\{A,B,C,D\}\), and define the four pairwise-coprime squarefree leader factors
\[
N_X=\prod_{\substack{p\mid N_{\rm odd}\\X(p)=X}}p.
\]
Thus \(N_{\rm odd}=N_A N_B N_C N_D\).

For each physical edge \(XY\) of \(K_4\), let \(L_{XY}\) be its normalized matching-triangle leg:
\[
L_{AD}=AD/K_A,\quad L_{BC}=BC/K_A,\quad
L_{BD}=BD/K_B,\quad L_{AC}=AC/K_B,\quad
L_{CD}=CD/K_C,\quad L_{AB}=AB/K_C,
\]
where
\[
K_A=uvq_Bq_C,\quad K_B=veq_Aq_C,\quad K_C=ueq_Aq_B.
\]

## 2. Theorem (M-113: two-prime star concentration)

Assume the external edge-prime theorem M-80 and Korec 1992, Theorem 5.1, so that M-110 gives
\[
\omega(N_{\rm odd})\ge5.
\]
Then **at least one vertex \(X\in\{A,B,C,D\}\) satisfies**
\[
\boxed{\omega(N_X)\ge2.}
\]
For every such vertex \(X\), and for every two distinct other vertices \(Y,Z\), the exact global star-divisor identity gives
\[
\boxed{\gcd(N_{\rm odd},L_{XY},L_{XZ})=N_X.}
\]
In particular,
\[
\boxed{\omega\bigl(\gcd(N_{\rm odd},L_{XY},L_{XZ})\bigr)\ge2.}
\]
Moreover, for every edge \(VW\) whose endpoints both differ from \(X\),
\[
\boxed{\gcd(N_X,L_{VW})=1.}
\]
Thus one and the same squarefree product of at least two distinct odd primes divides all three normalized legs incident to \(X\), is recovered exactly by intersecting \(N_{\rm odd}\) with any two of those legs, and is absent from each of the three legs on the complementary triangle.

## 3. Proof

The four \(N_X\) are pairwise coprime and their product is \(N_{\rm odd}\). Hence
\[
\sum_{X\in\{A,B,C,D\}}\omega(N_X)=\omega(N_{\rm odd})\ge5.
\]
If every \(\omega(N_X)\le1\), the sum would be at most four. Therefore some vertex \(X\) has \(\omega(N_X)\ge2\).

The global star-divisor theorem states, prime by prime, that
\[
\gcd(N_{\rm odd},L_{XY})=N_XN_Y.
\]
For distinct \(Y,Z\ne X\), intersecting the two identities and using pairwise coprimality of the four leader factors gives
\[
\gcd(N_{\rm odd},L_{XY},L_{XZ})
=\gcd(N_XN_Y,N_XN_Z)=N_X.
\]
If \(V,W\ne X\), then
\[
\gcd(N_{\rm odd},L_{VW})=N_VN_W,
\]
which is coprime to \(N_X\). This proves all assertions. \(\square\)

## 4. What is genuinely added

M-110 only gives a lower bound on the total number of distinct odd primes in \(N_{\rm odd}\). The global star-divisor theorem only says how an already-defined leader factor appears on the six normalized legs. M-113 composes them to force a **nontrivial two-prime common core on at least one physical vertex star**.

The conclusion is stronger than saying that some \(N_X\) is nontrivial: at least two distinct prime labels must travel together through all three incident matching legs, and no one of those primes can appear on any leg in the opposite three-edge triangle. It is a useful target for the three simultaneous primitive Pythagorean/Gaussian representations and their shared-side constraints.

This is a short pigeonhole synthesis of existing theorems. It is not advertised as a deep new local lemma or as an independently novel theorem in the literature.

## 5. Dependencies and scope

- **M-110:** \(\omega(N_{\rm odd})\ge5\), conditional on M-80 and Korec 1992, Theorem 5.1. M-80 is external and source-inspected but not rebuilt locally.
- **M-83 / global star-divisor theorem:** the unique valuation leader and the exact identities \(\gcd(N_{\rm odd},L_{XY})=N_XN_Y\), proved in the repository for every hypothetical primitive perfect cuboid with integral body diagonal.
- The M-113 conclusion is therefore conditional on M-110's external inputs, but the concentration and gcd deductions from those inputs are unconditional hand proofs.
- No claim is made that a particular vertex \(X\) is predetermined, that two-prime star patterns are realizable, or that any such pattern contradicts the remaining cuboid equations.
- This does not prove nonexistence.

## 6. Crosslinks and next arithmetic question

- \`FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md\` — M-110, the five-prime input.
- \`GLOBAL_STAR_DIVISOR_CONSTRAINT_2026-12-10.md\` — exact endpoint-factor gcd identities.
- \`VALUATION_LEADER_STAR_THEOREM_2026-12-10.md\` and \`WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md\` — prime-local support and valuation weights.
- \`THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md\` and \`SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md\` — the three matching triangles and their shared Gaussian sides.
- \`CUBIC_SIX_LEG_DIVISIBILITY_CONSTRAINT_2026-12-10.md\` — the complementary global product divisibility.

**Next question:** can the forced two-prime common core \(N_X\) be shown incompatible with the simultaneous shared-side Gaussian-square identities, or can it force a sharper lower bound on one of the three matching-triangle hypotenuse/Euclid factors? The current repository does not yet establish either implication.
