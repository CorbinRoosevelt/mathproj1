# Literature review: Spohn–Chein–Lagrange derived-cuboid exclusion chain

**Date:** 2026-12-10  
**Scope:** primary-source review of the classical derived-Eulerian-cuboid lineage and its exact family restrictions.

## 1. W. G. Spohn (1974), “On the Derived Cuboid”

*Canadian Mathematical Bulletin* 17(4) (1974), 575–577, DOI [10.4153/CMB-1974-102-6](https://doi.org/10.4153/CMB-1974-102-6). Full primary PDF read.

Spohn starts from the Eulerian family
\[
x=a(4b^2-c^2),\quad y=b(4a^2-c^2),\quad z=4abc,
\qquad a^2+b^2=c^2,
\]
where ((a,b,c)) is a primitive Pythagorean triple. The derived cuboid is obtained from the pairwise products of the three edges and reduction by their common factor. The reduced derived Eulerian triple is
\[
x=(4b^2-c^2)(4a^2-c^2),\quad
y=4ac(4b^2-c^2),\quad
z=4bc(4a^2-c^2).
\]

The key arithmetic is the factorization of its body-diagonal square:
\[
x^2+y^2+z^2=F_1F_2F_3F_4,
\]
where the (F_i) are explicit quartic forms in the Euclid parameters (m,n) for ((a,b,c)). Spohn proves several pairwise gcd statements. In particular, the four factors are pairwise coprime except for controlled common factors of 5:
- (gcd(F_1,F_3)=5) when (5\mid m+n);
- (gcd(F_2,F_4)=5) when (5\mid m-n);
- (gcd(F_2,F_3)=5) when (5\mid m);
- (gcd(F_1,F_4)=5) when (5\mid n).

If (5\nmid mn(m^2-n^2)), the (F_i) would all have to be squares, contradicted by their mod-8 residues. The remaining exceptional cases are analyzed by congruences; Spohn derives that (705180\mid m) or (705180\mid n) in the corresponding cases. He reports computer congruence checks over all primes below 1000. His conclusion is therefore conditional: the derived Eulerian family is excluded except for a highly restricted exceptional generator case.

This paper is important prior art for:
- pairwise-product derived cuboids;
- explicit factorization of the derived body-diagonal square into four quartics;
- exact gcd patterns with exceptional 5-content;
- mod-8 square obstructions and large generator divisibility.

It is not a global perfect-cuboid theorem. The 705180 divisibility condition is not itself an impossibility proof.

## 2. E. Z. Chein (1977), “On the Derived Cuboid of an Eulerian Triple”

*Canadian Mathematical Bulletin* 20(4) (1977), 509–510, DOI [10.4153/CMB-1977-076-8](https://doi.org/10.4153/CMB-1977-076-8). Full primary PDF read.

Chein explicitly addresses the exceptional case left by Spohn and proves:

> For every primitive Pythagorean triple ((a,b,c)), the derived Eulerian triple is not perfect.

The proof rewrites the candidate square condition as
\[
\frac{k}{a^2b^2}
=(4ab)^4-6(4ab)^2c^4+25c^8
=((4ab)^2-3c^4)^2+(4c^4)^2.
\]
The two summands are shown coprime. The primitive Pythagorean parametrization then forces fourth-power structure and reduces to the impossibility of
\[
s^4+18s^2t^2+t^4=r^2
\]
for nonzero (st), attributed to Pocklington (1914). Chein's argument thus closes the derived-Eulerian exceptional case, rather than proving that every derived Euler brick is non-perfect.

## 3. Jean Lagrange (1979), “Sur le dérivé du cuboïde eulérien”

*Canadian Mathematical Bulletin* 22(2) (1979), 239–241, DOI [10.4153/CMB-1979-031-7](https://doi.org/10.4153/CMB-1979-031-7). Full primary PDF read (French).

Lagrange identifies the gap in Spohn's exceptional case and proves a more general descent theorem. If (p\equiv5\pmod8) and (p-1) has no prime divisor congruent to (1\pmod4), then
\[
(x^2-py^2)^2+4x^2y^2=z^2
\]
has only the trivial solutions (xy=0). The proof assumes a primitive nontrivial solution, factors the product (xy=uv) with coprime factors, uses the absence of prime divisors (1\pmod4) in (p-1) to obtain two coprime square-sum equations, and constructs a strictly smaller nontrivial solution. This is an infinite descent.

For the derived Eulerian application, (p=5) satisfies the theorem's hypothesis. This yields a clean proof that the derived Eulerian cuboid cannot be perfect. Lagrange's theorem is a family-specific Diophantine descent and should not be generalized beyond its stated coefficient hypothesis.

## 4. Pocklington (1914): exact role and caution

Pocklington's “Some Diophantine Impossibilities,” *Proceedings of the Cambridge Philosophical Society* 17 (1914), 110–118, is cited by both Chein and Lagrange for the quartic equation above. Korec (1992) also uses the special case (x^4+18x^2y^2+y^4=z^2), but explicitly notes an error in Pocklington's broader tabulation and supplies a separate reduction for the required case. Therefore the relevant special quartic impossibility is the supported antecedent; the entire Pocklington coefficient list should not be treated as error-free.

## 5. Exact consequences for current repository claims

- **M-75:** derived-cuboid pairwise products and family-specific gcd/factor arguments are old. The 5-content in Spohn's four-factor split is a clear antecedent for 5-adic exceptional-case analysis. Chein/Lagrange close the derived-Eulerian exceptional case. None proves the repository's universal one-of-six physical gcd-atom 5-support statement for arbitrary primitive Euler bricks; do not conflate those different statements.
- **M-77:** pairwise-product transformations are classical, so the decoder's novelty cannot be framed as discovering the derived-cuboid operation. The six-observation F2 inverse remains a separate physical-atom encoding.
- **M-79:** the old papers use integer factor gcds and descent, not the modern Peschmann E1 Gaussian factorization. They nevertheless preclude broad novelty claims about common-factor extraction and local square obstructions.
- **M-78/M-81:** no direct genus-five Kummer or Picard result appears in this lineage.

The narrow candidate-new content remains the exact map from six physical gcd atoms to the repository's master/E1 coordinates and torsion-sign selectors—not pairwise-product cuboids, 5-content gcd casework, Gaussian factorization in general, or family-specific Eulerian exclusions.

## 6. Primary sources

- Spohn 1974: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F3C252A85B1A99C8998E7B6981183BF1/S0008439500069939a.pdf/on_the_derived_cuboid.pdf
- Chein 1977: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D2F05B7647E7D5E5025C37488FAE6928/S0008439500066959a.pdf/on_the_derived_cuboid_of_an_eulerian_triple.pdf
- Lagrange 1979: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/16E7BE7CFA19DE351416DF4814A46535/S0008439500057209a.pdf/sur-le-derive-du-cuboide-eulerien.pdf

All three primary PDFs were read. This review does not independently re-run Spohn's historical congruence computation, and it does not extend the family-specific theorems to arbitrary primitive Euler bricks.
