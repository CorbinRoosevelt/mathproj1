# Prior-art audit: global star-divisor constraint

**Date:** 2026-12-10  
**Question:** Was the global identity
[
\gcd(N_{\mathrm{odd}},L_{XY})=N_XN_Y
\qquad(XY\in E(K_4))
]
already in the perfect-cuboid literature?

**Conclusion:** The literature reviewed contains closely related prime-divisibility, modular, and derived-triangle restrictions. I did not locate the exact four-factor partition by unique p-adic leader, nor the simultaneous six normalized-leg endpoint-product identities. This is a bounded literature finding, not a proof of novelty. The star-divisor result itself remains a corollary of repository theorem M-83, not a nonexistence theorem.

## 1. Exact statement under review

For a hypothetical primitive perfect cuboid with integral body diagonal, put
\[
N=\operatorname{sf}(ABCD/2)
\]
and let (N_{\rm odd}) be its odd part. The three matching-derived primitive Pythagorean triangles have normalized legs
\[
\begin{array}{lll}
L_{AD}=AD/K_A,&L_{BC}=BC/K_A,&K_A=uvq_Bq_C,\\
L_{BD}=BD/K_B,&L_{AC}=AC/K_B,&K_B=veq_Aq_C,\\
L_{CD}=CD/K_C,&L_{AB}=AB/K_C,&K_C=ueq_Aq_B.
\end{array}
\]
For every odd (p\mid N), M-83 says the three normalized legs divisible by (p) are exactly the star at the unique largest-valuation vertex (X(p)\) of the physical (K_4). Grouping all primes by this vertex gives pairwise-coprime squarefree factors
\[
N_{\rm odd}=N_A N_B N_C N_D,
\]
and hence, simultaneously for all six physical edges,
\[
\gcd(N_{\rm odd},L_{XY})=N_XN_Y.
\]
Two legs incident to (X) recover (N_X), and opposite legs have coprime (N)-supported parts.

The point of comparison is this exact six-coordinate divisor identity, not the general fact that some prime divides some cuboid segment.

## 2. Tim S. Roberts (2010), full article read

Tim S. Roberts, “Some constraints on the existence of a perfect cuboid,” *Australian Mathematical Society Gazette* 37 (2010), 29–31. [Primary PDF](https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf).

The article proves:
- at least one edge is divisible by 7;
- at least one edge is divisible by 19;
- every prime factor of the primitive cuboid's space diagonal is congruent to 1 modulo 4.

The first two results enumerate admissible square-residue patterns modulo 7 and 19 in the four cuboid equations. The third uses the derived right triangles
\[
a^2+d_{bc}^2=d_s^2,\quad
b^2+d_{ac}^2=d_s^2,\quad
c^2+d_{ab}^2=d_s^2
\]
and primitive-edge gcd considerations.

**Comparison:** Roberts is clear prior art for prime-forced edge divisibility and for exploiting all three derived right triangles together. It does not identify a unique largest p-adic vertex, partition the odd part of (N) into four leader factors, or state the six normalized-leg gcd identities. His three displayed derived triangles share a hypotenuse; our three matching-derived triangles are organized by the four-vertex physical (K_4) and six normalized legs. These structures should not be conflated.

## 3. Thomas A. Plick (2017), full article read

Thomas A. Plick, “A New Constraint on Perfect Cuboids,” *INTEGERS* 17 (2017), Article A3. [Primary PDF](https://math.colgate.edu/~integers/r3/r3.pdf).

Plick proves that one of the seven segment lengths (three edges, three face diagonals, space diagonal) must be divisible by 25, and among the other six either another is divisible by 25 or two are divisible by 5. Thus the product of the seven segment lengths is divisible by (5^4). The proof begins with the modulo-125 lemma: if (x^2+y^2\equiv z^2\pmod{125}), then one of the three squares is congruent to 0, 25, or 100 modulo 125. A six-case analysis across the four cuboid equations propagates this local restriction.

Plick explicitly cautions that the result does not force two lengths to be divisible by 25; he gives a residue pattern where only one segment is divisible by 25.

**Comparison:** Plick is strong prior art for a global 5-adic divisibility budget across all seven ordinary cuboid segments. It does not localize the 5-adic contribution to exactly one of the six pairwise-coprime physical gcd atoms, nor does it produce a four-vertex partition or endpoint-product identities for normalized legs. The objects differ: Plick's seven segment lengths are the standard edges/face diagonals/body diagonal; (L_{XY}) are legs in three gcd-normalized matching-derived triangles.

This distinction does not mean the results are independent. They should be composed when analyzing (p=5): the repository's one-of-six-atom theorem identifies the physical atom containing 5 for a primitive Euler brick, while Plick supplies additional 5-adic constraints in the perfect-cuboid case. A rigorous translation of Plick's seven-segment (5^4) budget into the atom and normalized-leg coordinates is a useful follow-up, not something claimed here.

## 4. van Luijk (2000), thesis already reviewed in repository

Ronald van Luijk, *On perfect cuboids* (2000). The repository's existing source record documents review of the full thesis and its geometry of the full perfect-cuboid surface, including its singularities, general type, and distinction from a face-cuboid K3 quotient.

**Comparison:** This is foundational global arithmetic geometry and literature context, but no exact six-leg star-divisor statement is identified in the reviewed thesis notes. The geometric surface approach and the current local valuation partition operate at different levels.

## 5. Paulsen–West (2022), abstract checked; full text not accessible

William Paulsen and Graham West, “On perfect cuboids and CN-elliptic curves,” *Houston Journal of Mathematics* 48(2) (2022), 227–240. The journal abstract states that a perfect cuboid would yield a congruent number shared by the three Heron angles of the derived cuboid; the authors exclude rank-one congruent numbers and report bounded computations for higher ranks through 7500.

The primary article PDF was not accessible through the current literature retrieval. Accordingly, this is only an abstract-level scope comparison, not a full paper review. It is relevant to the three-triangle side of the construction but does not, from the available abstract, state the star-divisor identity.

## 6. Sharipov and symmetry literature

Ruslan Sharipov, “Perfect Cuboids and Multisymmetric Polynomials” (arXiv:1205.3135), studies the natural (S_3) symmetry of the three edge variables and derives multisymmetric polynomial equations. The primary text was opened and its setup/intro inspected, but this pass did not complete a line-by-line review of the full paper. It is relevant to symmetry-adapted equations, not evidence that the exact (K_4) valuation-star divisor theorem is known.

## 7. Novelty boundary and research consequences

The following are established prior-art ingredients:
1. prime divisibility constraints on cuboid edges and other segment lengths (Roberts, Plick, classical sources);
2. modular propagation of divisibility through the four Pythagorean equations (Roberts, Plick);
3. derived-right-triangle methods (Roberts and the broader congruent-number literature);
4. geometric and elliptic-curve models of the full cuboid problem (van Luijk and later work).

The specific statement not located in this review is:
- for each odd (p\mid N), a unique maximum-valuation vertex in the physical (K_4) determines the exact three-leg support star;
- grouping all such primes gives four pairwise-coprime squarefree (N_X);
- all six normalized matching-triangle legs simultaneously satisfy (\gcd(N_{\rm odd},L_{XY})=N_XN_Y), with incident-vertex reconstruction and disjoint-edge coprimality.

The appropriate repository status is therefore **“exact corollary of M-83; no exact match located in the surveyed literature; novelty not certified.”** Do not promote it to a new independent obstruction or claim that no paper anywhere contains an equivalent reformulation.

## 8. Next literature/math comparison

1. Translate Plick's modulo-125 cases into the six physical gcd atoms and the three normalized triangle pairs. Determine exactly which cases are already implied by the atom support theorem and which supply new exponent information.
2. Compare Roberts' three shared-hypotenuse triangles with the repository's three matching-derived triangles via explicit rational maps, not visual analogy.
3. Obtain the Paulsen–West primary PDF and test whether their common congruent-number invariant is exactly (N), a twist, or a different squareclass.
4. Search Leech/Kraitchik/Korec for equivalent prime-local valuation statements in their Euclid-parameter coordinates.

## Sources

- Roberts (2010): https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- Plick (2017): https://math.colgate.edu/~integers/r3/r3.pdf
- van Luijk (2000): https://pub.math.leidenuniv.nl/~luijkrmvan/papers.html
- Paulsen–West (2022): https://www.math.uh.edu/~hjm/restricted/pdf48%282%29/01paulsen.pdf
- Sharipov (2012): https://arxiv.org/abs/1205.3135
