# Main-branch scan: the two nine-object gcd spectra are not symmetric

**Date:** 2026-12-11  
**Scope:** cross-era audit of the numbered main-branch results from M-75 through M-176, with the early physical-support/K4 and half-angle layer, the middle Kummer/Gaussian/E1 and face/body matching layer, and the later nine-/eighteen-triangle product and gcd-energy layer. This is a scan finding, not a new M-claim.

## 1. The question raised by the scan

The repository now has two parallel nine-object families:

- the nine primitive hypotenuses, whose complete subset-gcd spectrum is M-140;
- the nine primitive triangle areas, whose complete local-profile spectrum is recorded in `NINE_TRIANGLE_AREA_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md`, synthesizing M-142, M-167, and M-171.

The early M-75 physical support theorem supplies the same six pairwise-coprime physical atoms to both families. This suggests a natural symmetry question:

> **Question.** Since both networks consist of nine primitive triangles built from the same six physical gcd atoms, do their all-level subset-gcd energies admit parallel compression by a small number of global common-content invariants—specifically, does the area network have an analogue of M-140's two-invariant \\(R,\\Delta\\) spectrum?

## 2. Answer: the symmetry is false, and the asymmetry is structural

For the hypotenuse family \\(\\mathcal H_9\\), M-140 gives the compact spectrum
\\[
\\mathfrak G_1=(DZ)^3,\\quad
\\mathfrak G_2=(DZ)^3R^4\\Delta,\\quad
\\mathfrak G_3=DZ R^8\\Delta^2,\\quad
\\mathfrak G_4=R^5\\Delta,\\quad
\\mathfrak G_5=R,\\quad
\\mathfrak G_k=1\\ (k\\ge6),
\\]
where \\(R=\\gcd(h_A,h_B,h_C)\\) and \\(\\Delta=\\gcd(Q,T)\\). Thus every level is compressed by two coprime global content invariants, in addition to the base factors \\(D,Z\\).

For the area family \\(\\mathcal A_9\\), the exact general formula is instead the primewise threshold-count identity
\\[
v_p(\\mathfrak E_k)=
\\sum_{t\\ge1}\\binom{N_p(t)}k,
\\qquad
N_p(t)=\\#\\{i:v_p(\\mathcal A_i)\\ge t\\}.
\\]
The physical-support classification makes this an explicit finite list of local profiles, including singleton-edge, singleton-D, unequal ordinary-atom, matching-root, balanced ordinary-atom, diagonal-atom, and the separate 2-adic cases. But the common area content \\(\\Gamma\\) does not determine even the pairwise energy.

A concrete local witness already appears in the area-spectrum theorem: unequal ordinary-atom profiles with endpoint valuations
\\[
(r,s)=(2,1)\\qquad\\hbox{and}\\qquad(r,s)=(4,1)
\\]
have the same prime valuation \\(v_p(\\Gamma)=1\\), but their pairwise area-energy exponents are respectively \\(39\\) and \\(69\\). Therefore no formula for the area pair-energy depending only on \\(\\Gamma\\) can be correct. The missing information is the endpoint-valuation profile, not a sign convention or a normalization issue.

**Disposition.** The apparent parallel is a **false positive as a claim of symmetric two-invariant compression**. The underlying structural distinction is real: the hypotenuse support profiles collapse to the two contents \\(R,\\Delta\\), while the area profiles retain more local valuation data. This is not a proof that no larger finite global invariant package for the area network exists.

## 3. How this fits the full M-range scan

The cross-era audit checked the principal bridges rather than reading the M-labels as isolated statements:

- **Early physical and character layer (M-75–M-104):** six pairwise-coprime atoms, weighted K4 valuation stars, quarter-characters, Gaussian twists, and the genus-five/Kummer incidence maps.
- **E1 and matching/body layer (M-105–M-138):** physical identification of the E1 gcd channels, matching-hypotenuse products, body Gaussian activation, face/body and matching/face gcd matrices, Smith/resonance data, and the 2-adic orientation ledger.
- **Nine-/eighteen-object layer (M-139–M-176):** hypotenuse subset-gcd energies, area products and profiles, cross-gcd energies, six-leg/eighteen-network quotients, balanced-prime corrections, and E1-root visibility.

The scan found several real cross-family identities already recorded elsewhere—among them the M-125/M-140 identity \\(\\mathfrak G_2=\\mathfrak G_9\\), the M-159/M-172 exact-square redundancy, and the M-173/M-175 valuation-leader quotients. It also found that the area-versus-hypotenuse all-level comparison above is already substantially answered in the existing area-spectrum theorem's Sections 2, 5, and 7. This note records the cross-era question and its disposition; it does **not** duplicate that theorem or assign a new M-number.

## 4. Literature check

The targeted search asked for a cuboid-specific all-subset gcd-energy spectrum for the nine primitive triangle areas, and for a parallel compression theorem matching the nine-hypotenuse spectrum. The literature found supplies adjacent ingredients, not this comparison:

- General gcd-matrix work, including Altınışık–Sagan–Tuğlu and Li's determinant results, studies gcd matrices, determinants, and related algebraic structure; it does not provide this cuboid-specific indexed subset-gcd valuation spectrum.
- Plick's *A New Constraint on Perfect Cuboids* (2017) gives divisibility restrictions on the seven segment lengths, not subset-gcd energies of normalized triangle areas.
- Roberts' *Some Constraints on the Existence of a Perfect Cuboid* (2010) gives modular edge and body-diagonal prime restrictions, not the two nine-object gcd spectra.
- Colman's *A Perfect Cuboid in Gaussian Integers* (1992) supplies Gaussian-integer cuboid parametrization background, not this area/hypotenuse energy comparison.

The answer is therefore internal and exact: the threshold-count formula proves the full area spectrum from its local profiles, and the two endpoint profiles above disprove compression by \\(\\Gamma\\) alone. The targeted search did not locate an external theorem resolving the comparison. This is not an exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority search, and no absolute priority claim is made.

Sources inspected or located:
- Altınışık–Sagan–Tuğlu, *GCD matrices, posets, and nonintersecting paths*: https://users.math.msu.edu/users/bsagan/Papers/Old/gcd.pdf
- Li, *The determinants of GCD matrices* (1990): https://doi.org/10.1016/0024-3795(90)90012-2
- Plick (2017): https://math.colgate.edu/~integers/r3/r3.pdf
- Roberts (2010): https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- Colman (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf

## 5. Proof boundary and repository disposition

- **Proved:** M-140's hypotenuse spectrum; the area threshold-count formula and its listed local profiles; the two ordinary-atom profiles have equal \\(v_p(\\Gamma)\\) and unequal pair-energy exponents.
- **Not proved:** impossibility of every possible finite global compression of the area spectrum; any new E1 consequence; existence or nonexistence of a perfect cuboid.
- **Repository action:** scan note only. No new M-number, no alteration of theorem statements, and no claim of a new Diophantine obstruction.

Primary internal records:
- [M-140: complete hypotenuse higher gcd-energy spectrum](NINE_TRIANGLE_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md)
- [Nine-area higher gcd-energy spectrum](NINE_TRIANGLE_AREA_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md)
- [M-125: 36-pair hypotenuse gcd energy](NINE_TRIANGLE_36_PAIR_GCD_ENERGY_THEOREM_2026-12-11.md)
- [Full main-branch cross-theorem pattern scan](FULL_MAIN_BRANCH_CROSS_THEOREM_PATTERN_SCAN_2026-12-11.md)
