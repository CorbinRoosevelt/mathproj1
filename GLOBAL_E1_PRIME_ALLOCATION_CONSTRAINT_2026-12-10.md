# Global prime-allocation constraint for the E1 square condition

**Date:** 2026-12-10  
**Claim:** M-106 (component corollary inside M-75/M-78/M-79; not a new overarching theorem family)  
**Status:** exact synthesis of hand-proved identities, with a clearly separated rank-two T-branch refinement. It is a necessary condition for a hypothetical perfect cuboid, not a nonexistence proof.

## 1. Statement

Let \((A,B,C,D,E,F,G)\) be a hypothetical primitive perfect cuboid, and use its standard primitive opposite-parity master tuple. In the notation of the master-tuple E1 factorization, put
\[
R=(am+bn)^2+(an+bm)^2,\qquad
L=(am-bn)^2+(an-bm)^2,
\]
and let
\[
H=q_Bq_C,\qquad
q_B=\gcd(B,F)=\gcd(B,D),\quad
q_C=\gcd(C,E)=\gcd(C,D).
\]
Then the following **global prime-allocation constraint** is necessary and, at the level of the E1 norm factorization, equivalent to E1:
\[
\boxed{\gcd(R,L)=H,\qquad R=H X^2,\quad L=H Y^2,\quad \gcd(X,Y)=1.}
\tag{GPA}
\]
In particular, for every prime \(p\):
- if \(p\mid H\), the two residual exponents \(v_p(R/H)\) and \(v_p(L/H)\) are both even; more precisely, on the \(q_i\)-support stratum (\(q_i=q_B\) or \(q_C\)),
  \[
  \{v_p(R/H),v_p(L/H)\}
  =\{0,\,2(v_p(D)-v_p(q_i))\};
  \]
- if \(p\nmid H\), then \(p\) cannot divide both \(R\) and \(L\), and every nonzero exponent in either factor must be even.

Thus **no prime dividing the E1 common content \(q_Bq_C\) can be an odd-exponent obstruction**. Any failure of E1 must occur outside that common content, as an odd valuation in exactly one of the two coprime factors.

## 2. Signed allocation of the \(q_A\) channel

In the all-odd rank-two Kummer-\(T\) branch, the constraint sharpens on \(q_A\). For every odd \(p\mid q_A\), the torsion/Gaussian sign \(\rho_1(p)\) chooses exactly one signed master gcd channel:
\[
\rho_1(p)=-1\iff p\mid G_+,\qquad
\rho_1(p)=+1\iff p\mid G_-,
\]
where
\[
G_+=\gcd(am+bn,an+bm),\quad
G_-=\gcd(am-bn,an-bm),
\]
and the refined divisibilities are \(G_+^2\mid R\), \(G_-^2\mid L\). Since the physical atoms are pairwise coprime, \(p\nmid H\); since \(\gcd(R,L)=H\), the prime occurs on only the selected side. Therefore:
\[
\boxed{
\begin{array}{ll}
\rho_1(p)=-1 &: p\text{ is allocated to the }R\text{-side, with }p^2\mid R,\\
\rho_1(p)=+1 &: p\text{ is allocated to the }L\text{-side, with }p^2\mid L.
\end{array}}
\]
Under E1, the full exponent on that selected side must be even, not merely at least two. The sign tells us which side receives the Gaussian square contribution; it does not prove that the remaining exponent on that side is even.

This signed statement is branch-specific. It must not be used to claim a torsion-sign theorem for O-targets or generated rank-three configurations.

## 3. The exceptional-prime overlay

The physical six atoms \((u,v,e,q_A,q_B,q_C)\) are pairwise coprime. The repository's one-atom 5-divisibility theorem says that exactly one of these atoms contains 5 for a primitive Euler brick. Separately, if 5 divides either fifth-factor weighted sum \(VE+UG\) or \(VE-UG\), the weighted-sum support theorem forces \(5\mid B\), hence the unique 5-atom lies in the B-star \(\{v,e,q_B\}\). Intersecting with the modular \(X(8)\) matching windows gives:
- \(e\): the \(d_1\) channel;
- \(q_B\): the \(d_2\) channel;
- \(v\): the \(d_3\) channel.

For the E1 normalizers, the corresponding 5-support signatures are \(000/111\) for \(e\) or \(v\), and \(010\) for \(q_B\). This is a useful conditional refinement, but the premise that 5 divides a fifth-factor weighted sum is not automatic.

## 4. Proof architecture and dependencies

1. The Brahmagupta identity gives \(f_1=RL\).
2. The exact cross-gcd calculation gives \(\gcd(R,L)=q_Bq_C=H\), including prime-power exponents.
3. Since \(R/H\) and \(L/H\) are coprime positive integers, \(RL\) is a square exactly when both are squares. This proves (GPA).
4. The product-diagonal identity \((EF)^2=(BC)^2+(AD)^2\), together with the exact common-content valuation calculation, gives the displayed even residual-exponent pair on \(q_B/q_C\).
5. In the all-odd rank-two \(T\) branch, the signed Gaussian-channel theorem allocates \(q_A\)-primes to \(G_+\) or \(G_-\), and the known divisibilities put their square contribution on the corresponding \(R\) or \(L\) side.

Principal source notes:
- BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md (exact \(\gcd(R,L)=H\) and two-square equivalence).
- QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md (exact \(q_B/q_C\) residual valuation pair).
- GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md and GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md (\(q_A\) signed channel).
- FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md and E1_CROSS_GCDS_EQUAL_PHYSICAL_K4_BODY_ATOMS_2026-12-10.md (physical atom identification).
- WEIGHTED_SUM_EXCEPTIONAL_PRIME_SUPPORT_BSTAR_2026-12-10.md, LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md, and LEGACY_X8_E1_EXCEPTIONAL_PRIME_SIGNATURES_2026-12-10.md (conditional 3/5 support overlay).

## 5. What this rules out—and what it does not

It rules out a tempting but incorrect search strategy: looking for an odd E1 residual exponent at a \(q_B\)- or \(q_C\)-prime. Those residual exponents are already even by the product-diagonal identity and common-content theorem. It also says that, in the rank-two \(T\) branch, a \(q_A\)-prime cannot be treated as an unsigned common-content prime: its Gaussian sign selects one factor.

It does **not** show that \(R/H\) or \(L/H\) fails to be a square. It does not determine the residual side at \(q_B/q_C\) primes outside \(N\), the full exponent of a \(q_A\)-prime after its selected square contribution, or the parity of prime exponents outside all three diagonal atoms. The simultaneous master-hit quartic and six-Gaussian shared-side equations remain the global coupling needed to force a contradiction.

Accordingly M-106 is a global necessary-condition/prime-allocation theorem for a hypothetical perfect cuboid, not a proof of E1 and not a proof of nonexistence. No absolute literature-priority claim is made.
