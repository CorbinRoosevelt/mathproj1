# Sparse local Kummer image removes the common-twist ambiguity

**Date:** 2026-12-10  
**Claim:** M-46  
**Status:** exact finite-dimensional theorem combining M-28 and M-29. Scope: odd primes p|N in the all-odd rank-two Kummer-T branch. No global perfect-cuboid obstruction is claimed.

## 1. The apparent information loss

Let s=(s_BE,s_BG,s_BD,s_EG,s_ED,s_GD) in F_2^6 be the six sum-edge valuation parities on the second K4 with vertices {B,E,G,D}. The four elliptic quotient halves produce twelve Kummer observations: for each triangular face, the three pairwise sums of its edge classes. Write the stacked map as K:F_2^6 -> F_2^12.

M-29 proves rank(K)=5 and ker(K)=span{(1,1,1,1,1,1)}. Thus on the unrestricted six-bit space, Kummer data cannot distinguish s from s+1.

## 2. The M-28 sparsity theorem changes the conclusion

M-28 proves that for every odd p|N in the specified all-odd rank-two T-branch, the local vector s_p has Hamming weight at most one. Its admissible set is
S={0,e_BE,e_BG,e_BD,e_EG,e_ED,e_GD},
where e_j is the standard basis vector at the indicated sum edge. The parity bit may vanish, so zero is retained.

**Theorem M-46 (injectivity on the admissible sparse image).** The restriction K|S is injective. Consequently the four-quotient Kummer observations uniquely determine all six sum-edge valuation parities for every prime in the M-28 scope.

**Proof.** If s,s' in S and K(s)=K(s'), then s+s' lies in ker(K)={0,1}. But the sum of two vectors of Hamming weight at most one has Hamming weight at most two. It cannot equal 1, which has weight six. Hence s+s'=0 and s=s'. QED.

The global linear map has a one-dimensional kernel, but the arithmetic local image is sparse enough that the kernel never identifies two admissible states. The common twist is a genuine ambiguity on the full vector space, but not on the M-28 local subset.

## 3. The six nonzero states have a direct quotient-face signature

The four quotient faces are ordered (Q_UV,Q_UW,Q_VW,Q_Sigma). For any nonzero one-edge state e_j, exactly two quotient faces have nonzero Kummer vectors, and each of those two vectors has Hamming weight two. The two faces are precisely the endpoints of the dual K4 edge corresponding to j (M-30/M-31).

Thus the zero Kummer output identifies s_p=0, while each of the six nonzero Kummer outputs identifies exactly one of the six sum edges. No two distinct one-edge states produce the same output.

## 4. Consequence for the physical support dictionary

M-34 identifies the six support strata capable of producing a nonzero sum-parity bit with the six sum edges:
- v=(A,B) maps to BE;
- e=(B,C) maps to BG;
- q_B=(B,D) maps to BD;
- singleton B maps to EG;
- q_C=(C,D) maps to ED;
- q_A=(A,D) maps to GD.

Therefore, when the four-quotient Kummer output is nonzero, it determines the sum edge and hence identifies the corresponding physical support stratum among these six possibilities. M-23–M-25/M-32 then supply the unique torsion index and exact valuation magnitude from the physical support and endpoint valuations.

If the Kummer output is zero, it does not identify the physical support: this can occur for u=(A,C), singleton A, singleton C, or when the relevant epsilon or eta_B parity vanishes in another support stratum. M-46 does not remove this zero-state ambiguity.

## 5. Relation to M-22: two different reconstruction problems

M-22 is a six-observation, rank-six decoder for the six physical gcd-atom parities. M-46 is different:
- it starts with six sum-factor parities, not six physical atom parities;
- the four elliptic halves provide twelve observations with rank five;
- M-28 restricts the local sum-factor vector to seven sparse states, on which those observations are injective.

The two results illustrate a common design principle: the rank/kernel of an observation matrix on the full ambient vector space can overstate the information loss on the arithmetic subset actually realized. One must first prove the local image restriction, then test the kernel against its difference set. This is the finite-field mechanism behind M-46; it does not imply a general theorem that arbitrary arithmetic sparsity always resolves a gauge kernel.

## 6. Exhaustive audit

The companion script local_kummer_sparse_image_audit.py:
1. constructs the twelve Kummer rows from the four triangular faces;
2. computes the matrix rank and kernel over F_2;
3. verifies all 64 ambient inputs against the stated common-twist kernel;
4. checks that the seven admissible sparse states have seven distinct images;
5. checks that each of the six nonzero states lights exactly two quotient faces, with two nonzero coordinates on each such face.

The script audits the finite-field statements. It does not prove M-28's p-adic valuation theorem, the physical support dictionary, or the existence of any cuboid realizing a formal vector.

## 7. New questions

1. Can the sparse-image principle be extended to other local branches, especially rank-three or the Kummer-O target? The required first step is a proved bound on the Hamming support of the six sum valuations.
2. Can the signed residue character M-35/M-42 be appended to this sparse decoder to distinguish the two signed Gaussian channels without losing injectivity?
3. Can the zero Kummer output be refined using a single local valuation magnitude or one E1 gcd observation to distinguish u, singleton A/C, and the vanishing-epsilon cases?
4. Can the same kernel-versus-difference-set method be applied to the genus-three delta_i descent classes, after an explicit atom-to-divisor pullback is found?

## 8. Crosslinks

- M-22: MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md
- M-27–M-31: genus-five elliptic halves, sum-K4, quotient-face incidence, and local sparsity
- M-34: UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md
- M-35/M-41/M-42: signed torsion residue and Gaussian channel bit
- Audit: local_kummer_sparse_image_audit.py

**Novelty boundary:** M-46 is a new synthesis inside this repository's current claim system. No claim is made that the abstract sparse-image lemma is new in mathematics, or that an external literature priority search has established novelty.
