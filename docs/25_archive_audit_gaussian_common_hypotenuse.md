# 25. Archive audit: Gaussian sources, common hypotenuses, and squareclass geometry

Date: 2026-12-08. Purpose: prevent rediscovery in the three-body-triangle / Gaussian-integer branch.

## High-confidence overlap warnings

### 1. Common-hypotenuse / Gaussian-source programme (AMRAL)

The AMRAL perfect-cuboid hub lists a substantial archive, including:

- **PC–GSC GSC-00 to GSC-10** (Nov 23, 2026): shared hypotenuse and square relations; common-hypotenuse source systems; (g=p^2q) and (p^3q) orbit classifications; Gaussian exponent/valuation arguments; square-relation elimination attempts. The hub explicitly says these are not a proof of nonexistence and that the site has not reviewed packages one by one.
- **Perfect Cuboid × PITC R23** (Nov 21): Gaussian source completeness, exact gcd profiles, zero-index valuation exceptions, and the three-even-leg bridge; scope (g=p^2q^2).
- **R24**: finite Gaussian source-index formalization and common-hypotenuse transfer.
- **R25**: dual Gaussian–Euclid source certificates and gcd-stratified coverage.
- **R26**: parity normalization and two-adic separation.
- Earlier R03–R20 include Gaussian valuation stratification, source transfers, p-adic orbit classifications, (p^2q) and (p^2q^2) orbit work.

Entry points:
- https://amral.evemisslab.com/en/perfect-cuboid/
- https://amral.evemisslab.com/en/research-packages/pc-gsc/
- https://amral.evemisslab.com/en/research-packages/perfect-cuboid-pitc/
- https://amral.evemisslab.com/en/links/

**Impact:** our docs/21–24 line (Gaussian products of three primitive body-diagonal triangles, gcd of real/imaginary parts, pairwise Gaussian cross-products, shared hypotenuse valuations, scale gcd/lcm structure) lies in a heavily occupied neighbouring area. In particular, “Gaussian source completeness” and “exact gcd profiles” are explicit titles in R23; common-hypotenuse transfer and Gaussian source-index formalization are explicit in R24; dual Gaussian–Euclid source certificates and gcd-stratified coverage are explicit in R25. We must treat our recent formulas as potentially rediscovered until those packages are compared line by line. No further novelty claim or expansion of this branch without that comparison.

The AMRAL index's replay levels are explicitly draft metadata, not independent review. The hub states the site has not rerun packages or reviewed them package by package. Treat their claims as archive leads and competing work, not as verified theorems.

### 2. Classical primitive Pythagorean triples over Gaussian integers

Attawut Wongpradit and Ekkasit Sangwisut, “The group of primitive Pythagorean triples over Gaussian integers,” *Heliyon* 9 (2023), e16747, studies the group structure and enumeration of primitive triples with fixed hypotenuse. This directly overlaps the basic Gaussian parametrization used in docs/21 and docs/23.
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/
- https://doi.org/10.1016/j.heliyon.2023.e16747

### 3. Rational distances to square corners

Yuan Si's work is a close adjacent framework:
- “Arithmetic constraints and covering curves for rational distances in a square,” Zenodo v1 (Oct 25, 2026): opposite-corner squareclasses, Gaussian models, covering curves of genera 5, 9, 17; global four-distance problem remains open.
- “Gaussian-Field Reduction, Exact p-Adic Logarithms, and Unconditional Kernel Exclusions for the Rational-Distance Square Problem,” Zenodo v2 (Nov 20, 2026): Gaussian-field norm-square reduction to congruent-number curves, trace classes, reciprocity and p-adic restrictions, finite kernel exclusions.
- https://zenodo.org/records/23638745
- https://zenodo.org/records/24410304

Our cuboid reformulation (sinmathbb Q(i)), (|s|inmathbb Q), (|s^2pm1|inmathbb Q) gives rational products of opposite distances from (s) to the four vertices ({pm1,pm i}):
[
|s-1||s+1|=|s^2-1|,qquad |s-i||s+i|=|s^2+1|.
]
This is weaker than requiring all four individual distances to be rational. The square-corner literature is therefore not automatically a solution of our problem, but its squareclass/Gaussian-field machinery is directly adjacent and must be compared before pursuing this route.

## Audit of our last results

- The prime-divisor restriction (pmid gRightarrow pequiv1pmod4) is classical (Roberts 2010, Theorem 3; Korec 1992 gives stronger factorization restrictions).
- The formulas (gcd(h_i,h_j)=g/(r_ir_j)) and (operatorname{lcm}(h_i,h_j)=g) are elementary consequences of pairwise-coprime scales. No substantive novelty claim.
- The Gaussian product identity (gcd(Remathcal Z,Immathcal Z)=R d^2), the bound (dmid g), and pairwise cross-product valuations are mathematically useful internal lemmas, but their novelty is **unassessed** in light of AMRAL R23–R25 and GSC. Do not label them new.

## Research rule

For each candidate identity, search not only its exact formula but its underlying construction:
- primitive Gaussian Pythagorean triple / fixed hypotenuse;
- Gaussian source / source completeness;
- common-hypotenuse transfer;
- exact gcd profile / zero-index valuation;
- Gaussian–Euclid certificate;
- squareclass assigned to opposite corners;
- norm-square equation over (mathbb Q(i)).

Read the primary package/paper before extending the calculation. Archive metadata alone is not proof validation. If the source is not accessible, explicitly leave novelty unresolved and move to a genuinely different branch rather than assume originality.
