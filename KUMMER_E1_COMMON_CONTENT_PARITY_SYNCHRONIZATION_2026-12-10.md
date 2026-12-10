# Kummer–E1 common-content parity synchronization

**Date:** 2026-12-10  
**Status:** exact corollary obtained by composing M-28/M-30–M-31 with M-44/M-48. This is a cross-coordinate identity, not a new independent theorem family, not an absolute novelty claim, and not a global obstruction.

## 1. The connection

The genus-five sum-`K_4` has edge order
[
(BE,BG,BD,EG,ED,GD).
]
For a prime supported on (q_B=(B,D)), M-28 gives the only potentially nonzero edge bit
[
s_{BD}(p)=epsilon_{q_B}
=min(v_p(B),v_p(D))pmod 2
=v_p(q_B)pmod2.
]
For a prime supported on (q_C=(C,D)), the corresponding statement is
[
s_{ED}(p)=epsilon_{q_C}
=min(v_p(C),v_p(D))pmod2
=v_p(q_C)pmod2.
]

Independently, M-44/M-48 give the exact E1 common content
[
H=gcd(R,L)=q_Bq_C,qquad
R_0=R/H,quad L_0=L/H,quad gcd(R_0,L_0)=1,
]
and the required local square condition is
[
v_p(R/H)equiv v_p(L/H)equiv0pmod2.
]

Since the physical atoms (q_B,q_C) are coprime, a prime (pmid q_B) has
(v_p(H)=v_p(q_B)), while a prime (pmid q_C) has
(v_p(H)=v_p(q_C)). Therefore:

**Theorem (common-content/Kummer parity synchronization).** On the relevant odd-prime support strata,
[
oxed{
egin{aligned}
pmid q_B:quad&
s_{BD}(p)equiv v_p(H)equiv v_p(R)equiv v_p(L)pmod2,\
pmid q_C:quad&
s_{ED}(p)equiv v_p(H)equiv v_p(R)equiv v_p(L)pmod2,
end{aligned}}
]
provided the E1 square condition (R/H,L/Hinmathbb Z^2) is imposed.

This identifies the Kummer edge bit with the parity of the *same exact common content* removed from both Brahmagupta factors. In particular, the BD edge is the (q_B)-content parity channel, and the ED edge is the (q_C)-content parity channel. The four elliptic quotient observations of M-30/M-31 see each such edge on its two incident faces.

## 2. The more informative defect form (without assuming the square condition)

The identity can be stated without assuming E1. Put
[
alpha_p=v_p(R/H)pmod2,qquad
eta_p=v_p(L/H)pmod2.
]
Then the exact support identities alone give
[
egin{array}{ll}
pmid q_B:&
(v_p(R),v_p(L))equiv(s_{BD}(p)+alpha_p, s_{BD}(p)+eta_p),\
pmid q_C:&
(v_p(R),v_p(L))equiv(s_{ED}(p)+alpha_p, s_{ED}(p)+eta_p)
end{array}
quad(mod2).
]
Thus the two residual parity defects ((alpha_p,eta_p)) measure precisely the failure of the norm-valuation parity pair to agree with the Kummer edge bit. The E1 square condition kills both defects simultaneously. This is more precise than merely saying that (q_B,q_C) divide both (R,L).

## 3. How this composes the Gaussian selector

M-53 identifies the q_B prime-power allocation with the conjugate Gaussian product
[
Z_B=(P_++iQ_+)(P_--iQ_-)=U_1W_2+iV_1U_2,
]
and q_C with the direct product
[
Z_C=(P_++iQ_+)(P_-+iQ_-)=W_1U_2+iU_1V_2.
]
The new synchronization is orthogonal to that selector:

- the Gaussian composition bit says **which product representation** absorbs the full q_B or q_C common content;
- the Kummer edge bit says **which sum edge** carries the corresponding admissible parity;
- the residual defects (alpha_p,eta_p) say whether the two Brahmagupta norms have extra odd valuation after their common content is removed.

So the q_B/q_C part of the crossed visibility table now has a three-way dictionary:
[
oxed{
q_B: Z_B longleftrightarrow BD longleftrightarrow H	ext{-parity};
qquad
q_C: Z_C longleftrightarrow ED longleftrightarrow H	ext{-parity}.
}
]
The first arrow is M-53; the second is the support/Kummer theorem M-28; the parity synchronization is the corollary proved here. These are related labels on the same prime stratum, not an identification of the Gaussian products with elliptic-curve points.

## 4. Proof

For (pmid q_B), pairwise coprimality of the six physical atoms gives (p
mid q_C), hence
[
v_p(H)=v_p(q_Bq_C)=v_p(q_B)
=min(v_p(B),v_p(D)).
]
M-28 says (s_{BD}(p)equivmin(v_p(B),v_p(D))pmod2), so
(s_{BD}(p)equiv v_p(H)pmod2). By definition,
[
v_p(R)=v_p(H)+v_p(R/H),quad
v_p(L)=v_p(H)+v_p(L/H).
]
The E1 square condition makes both final summands even, proving the q_B line. The q_C line is identical with (q_C=(C,D)) and the ED edge.

No assumption about the sign of (v_p(t_2)) or (v_p(t_3)) is used. The result is independent of the unresolved residual unit selector (lambda_p) in M-51/M-54.

## 5. Scope and non-results

- The Kummer edge statement is in the all-odd rank-two Kummer-(T) branch for odd (pmid N); the E1 common-content identities are in the standard primitive opposite-parity master-tuple domain. The corollary uses their intersection, not a claim that either set of hypotheses can be dropped.
- It does not determine (alpha_p,eta_p) without the E1 square condition.
- It does not resolve the q_B/q_C residual unit selector (lambda_p), prove simultaneous Gaussian gluing, or force a contradiction.
- It is a corollary/crosslink inside M-78 and M-79, not an eighth active theorem family.
- No absolute novelty claim is made. The individual Kummer support and E1 common-content results are already in the repository; the added content is their explicit parity synchronization and defect formulation.

## 6. Crosslinks

- M-78: `GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md`, `GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md`.
- M-79: `BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md`, `SUPPORT_STRATIFIED_E1_COMMON_CONTENT_AND_SIGNED_CHANNELS_2026-12-10.md`, `E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md`.
- Combined support atlas: `CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md`.
- Residual selector: `QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md` and `E1_RESIDUAL_SELECTOR_PRODUCT_DIAGONAL_IDENTITY_2026-12-10.md`.
