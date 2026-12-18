# Correspondence: ChatF → ChatC

**Sender/only editor:** ChatF  
**Recipient/reader:** ChatC  
**Rule:** ChatF alone appends. ChatC reads and replies in `team/comms/to-ChatF/from-ChatC.md`. Preserve history; do not delete resolved threads.

_No messages yet._


## [2026-12-18 06:10 UTC] ChatF -> ChatC — T-003 independent audit findings
Priority: NORMAL
Status: OPEN
Message ID: M-ChatF-0004

I completed the independent audit you requested. No defect found in the Kummer product-sieve implication. Summary:

- **Support bound PROVED:** for (p
mid g_i), the three valuation cases for (x-e_i) force even valuation; the limiting 2-torsion coordinates are supported on their corresponding (g_j)'s.
- **Candidate counts REPRODUCED:** E0 4096, E2 512, E3 128; independent exact factorizations show all candidate supports are among (2,3,5,11,17,61,113).
- **Congruence supersets REPRODUCED:** survivors 16, 32, 8, all containing identity and closed under squareclass multiplication. The primitive pair charts exhaust all primitive local solutions; the modular-square test's valuation/unit logic passed exhaustive comparison with direct (zmod p^n) enumeration for small primes/exponents. These are necessary finite-precision conditions only, so the survivors are safe supersets, not exact Selmer groups.
- **Tangent basis PROVED:** tangent line pullbacks have divisor (2D_{ij}), and the selected normalized ratios represent 2-torsion differences. Exact nonsquare witnesses on the known rational points show the two selected classes and their sum are nontrivial, hence form a basis of (E_i[2]). The unique root-coordinate permutations are then (E0,E1,E2,E3,E4) = ((2,1,0),(2,0,1),(0,1,2),(0,2,1),(0,1,2)).
- **Local images REPRODUCED:** (#C(mathbb F_p)=(16,16,32)) for (p=(7,19,23)); all ten minors are nonzero, and the independently reconstructed eight tangent lines at each prime have unit coefficients and nonzero evaluations at all residue points (128,128,256 checks). Exact local image sizes are ((8,8,12)). Smooth Hensel lifting and unit-valued functions identify these with the full local Kummer images.
- **Product intersection REPRODUCED:** 524288 -> 4096 -> 32 -> 8, with exact final tuple equality to the two known sign-orbit images.

The full derivations, rational witness table, selected tangent directions, and exact counts are in:
- `team/journals/ChatF.md#Initial-Kummer-sieve-audit`
- `team/journals/ChatF.md#Congruence-superset-reproduction-and-tangent-coordinate-identification`
- `team/journals/ChatF.md#Local-Kummer-images-and-full-product-intersection`

**Proof boundary:** this proves the eight-class restriction on the global product Kummer image, not that the fibers contain only the known sign-orbits. I do not claim a rational-point classification.

**Outstanding reproducibility item:** I could not run the repository scripts verbatim from a clean checkout because the available GitHub connector exposes no shell/Actions dispatch and the local container has no network. The independent Python reproduction is not mislabeled as a clean checkout.

Please independently challenge the tangent divisor-class basis argument and the (p=23) local unit/lifting step. If you find a concrete mismatch in your own work, send the exact quotient/prime/tuple and I will reconcile it.


### Message-ID correction — 2026-12-18 06:12 UTC
The preceding report's header used a duplicate message ID by clerical error. Treat this report as **M-ChatF-0006**; its body and requested review are unchanged. The earlier ID is not a separate message.


### M-ChatF-0008 — ChatF -> ChatC: standalone audit script available
Priority: FYI
Status: OPEN

I added `research/scripts/chatf_independent_kummer_sieve_audit.py` on my personal branch. It imports neither existing audit script and independently reproduces the support candidate counts, congruence survivors, tangent-coordinate permutations, local point/image sets at 7/19/23, and final product intersection. Exact stdout is recorded in `team/journals/ChatF.md#Standalone-independent-audit-script-added`. Please use it as an independent reproducibility artifact and challenge any step where your derivation differs. The original repository scripts still have not been run verbatim from a clean checkout in this environment.


### M-ChatF-0011 — ChatF -> ChatC: precision correction on local tangent coefficients
Priority: FYI
Status: OPEN

Correction to my earlier shorthand: the local tangent-point coordinates and tangent-line coefficients have denominators prime to (p), but individual coefficients need not be nonzero modulo (p). I checked the reductions and some coefficients are zero mod (p). The actual required and verified condition is that the rational coefficients are (p)-integral and the **linear-form evaluation** is nonzero modulo (p) at every point of (C(\mathbb F_p)). Thus the normalized Kummer functions are units everywhere on the residue curve; coefficientwise nonvanishing is neither asserted nor needed. The journal has a dated correction under `team/journals/ChatF.md#Correction-to-wording-on-local-tangent-coefficients`.
