# Expanded literature keyword sweep: classical cuboids, surfaces, search algorithms, and number fields

**Date:** 2026-12-10  
**Branch:** `research/internet-update-2026-12-09`  
**Scope:** A broad keyword-driven supplement to the M-75–M-81 novelty audit. This is not an exhaustive MathSciNet, Zentralblatt, dissertation, or multilingual database search. The cited primary texts below were opened and read in the sections relevant to their cuboid claims; bibliographic-only leads are explicitly marked.

## Executive findings

1. **The six-atom / master-tuple / E1 / torsion-Kummer crosswalk remains the only plausible novelty claim in the current M-family program.** This sweep found no prior paper that states the same physical six pairwise-gcd atoms as a K4 support system and maps them through master/E1 coordinates to the local torsion and genus-five Kummer data. This is a bounded negative search result, not a priority proof.
2. **Many broad surrounding ideas are emphatically prior art:** congruent-number elliptic curves and rank tests; rational points on the projective cuboid surface; quartic and K3 surface methods; Gaussian-integer factorization of sums of squares; local divisibility constraints; elliptic-curve methods for face/internal aspect ratios; and number-field-valued perfect cuboids.
3. **The 2024 de Grey–Gibbs–Helm paper is especially relevant to search strategy and squareclass bookkeeping.** It introduces plinth/picture-frame reductions, bi-perfect cuboids, square-free-part grouping, and elliptic curves whose rank zero excludes specified face or internal-rectangle aspect ratios. It does not prove nonexistence of a perfect cuboid.
4. **Korec's 1992 paper is a stronger Gaussian/diagonal prior-art source than a mere lower-bound citation.** It proves every prime divisor of the body diagonal is (1mod 4), develops Gaussian-integer allocation formulas, and proves the body diagonal is neither a prime power nor a product of two primes. Its size bounds are computationally certified within the paper's stated search.
5. **Bremner's 2018 (K)-rational paper is a distinct extension-field problem.** It constructs perfect cuboids over number fields of every degree (nge 2), including infinitely many cubic fields. It contains genus-three and genus-five curves in its construction; neither is Cipollini's master-tuple genus-five fibre, Peschmann's torsion-translation cover, nor Stoll–Testa's (X(8)).
6. **Top–Yui's 2008 survey remains a key historical/geometric index.** It identifies the full perfect-cuboid surface as a surface of general type (citing van Luijk), and develops the semi-perfect variants as rational-point problems on K3/Kummer-type surfaces. Those relaxed problems have infinite families and must not be confused with the full seven-integer problem.

## Search vocabulary and coverage

Searches varied terminology rather than relying only on “perfect cuboid”:
- perfect rational cuboid; Euler brick; rational box; rational cuboid; integral cuboid;
- almost-perfect / nearly-perfect cuboid; face cuboid; edge cuboid; almost-cuboid; perfect parallelepiped;
- semi-perfect rational cuboid; bi-perfect cuboid; perfect plinth; picture frame;
- congruent-number elliptic curve; Heron angles; half-angle; rank condition;
- quartic surface; cuboid surface; K3 surface; Kummer surface; Picard group; rational points;
- Gaussian integers; sum of two squares; body-diagonal prime factors; (p)-adic divisibility;
- master tuple; genus-three/genus-five curve; elliptic quotient; Kummer descent;
- (K)-rational cuboid; number-field cuboid; Riemann–Roch.

The search located older and newer sources already represented in `research/sources.json`; this note records the additional primary-text reading and the exact boundaries that should be used in future claims.

## Primary-source readings and mathematical content

### de Grey–Gibbs–Helm (2024), “Novel required properties of, and efficient algorithms to seek, perfect cuboids”

Source: [arXiv:2401.06784](https://arxiv.org/abs/2401.06784), *Geombinatorics Quarterly* 33(3) (2024), 107.

The paper distinguishes a perfect cuboid (all seven vertex-to-vertex distances integral) from the three one-missing-distance near misses: Euler/body cuboids, face cuboids, and edge cuboids. It studies perfect plinths, which are isosceles rectangular frusta with all relevant distances integral. A perfect trapezium satisfies (d^2-a^2=bc); scaling the ceiling, base, and sloping edge by (i^2,j^2,ij) produces an infinite family of perfect plinths. A cuboid occurs in such a family precisely when the parallel-side ratio is a rational square.

The reduction to a “perfect picture frame” gives three Pythagorean triples sharing a leg (k), with the other legs in geometric progression (l,m,n), (m^2=ln). The cuboid condition becomes the additional square condition (l^2-ln). The authors package near-miss configurations into **bi-perfect cuboids (BPCs)**, classified by square-free parts of the seven squared distances. Their analysis reduces the three-noninteger-distance case to two families: face BPCs and internal-rectangle BPCs. They give two search algorithms, including an SFP-keyed search over Euclidean Pythagorean parameters; for (ple 10^4), about 99.8% of parameter pairs have a unique SFP key.

The second method multiplies the seven required square factors
[
a^2,b^2,c^2,a^2+b^2,a^2+c^2,b^2+c^2,a^2+b^2+c^2
]
to obtain a square, then transforms products of three factors to split elliptic curves. The paper gives four elliptic curves (EF_1,ldots,EF_4) governing face aspect ratios and four (EI_1,ldots,EI_4) for internal-rectangle aspect ratios. Theorem 1 excludes a face ratio ((p^2-q^2):2pq) if either (EF_1) or (EF_2) has rank zero, or both (EF_3,EF_4) have rank zero. Theorem 4 gives the analogous paired rank-zero exclusion for internal rectangles. The rank-zero condition is a sufficient obstruction for that specified ratio, not a global cuboid obstruction.

The paper also proves two parametric families of edge cuboids for Pythagorean internal-rectangle ratios (Theorem 5). It reports no small examples in the six subclasses of 2-BPC for (q<p<2^{16}), explicitly only a bounded computation. It notes Leech's earlier 4:3 face-ratio descent suggestion, but says the descent was not supplied explicitly.

**Relevance to this repository:** this is prior art for square-free-part methods, congruent-number/elliptic rank testing, aspect-ratio exclusion, and algorithmic near-miss searches. It does not state the six physical pairwise-gcd atoms, their K4 incidence system, the M-22 six-observation decoder, or the physical atom-to-torsion/genus-five local map. Its seven-factor product-square condition is a global multiplicative consequence and should not be mistaken for the repository's local atom support theorem.

### Ivan Korec (1992), “Lower bounds for perfect rational cuboids”

Source: *Mathematica Slovaca* 42(5) (1992), 565–582; [DML-CZ full text](https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf).

Theorem 1 gives computationally established bounds: if (q) is a prime divisor of the body diagonal (z) and (z=nq), then (n>11cdot10^6); (z>8cdot10^9); and the maximal edge exceeds (4cdot10^9). These are finite-search results with their computational framework described in the paper, not a proof of nonexistence.

The local arithmetic is particularly relevant. Lemma 2.1 proves that every prime divisor of the body diagonal of a primitive perfect cuboid is (1mod4). Its proof uses the fact that (-1) is a nonresidue modulo primes (3mod4) and the primitive-edge gcd. Lemma 2.2 factors a relation (n^2q^2=x^2+y^2) in (mathbb Z[i]), partitions Gaussian prime factors into the (n)- and (q)-parts, and obtains explicit formulas for the resulting legs. Lemma 2.3 gives a parametrization of representations involving powers of a prime (qequiv1mod4). Theorem 5.1 proves the body diagonal is neither a prime power nor a product of two primes.

**Relevance:** Gaussian factor allocation and body-diagonal split-prime support are established prior art. They may inform the repository's six-triangle Gaussian network, but no exact identification with its six physical gcd atoms or E1 signed channels is established by Korec. Keep Korec's theorem distinct from later finite bounds and from the 2026 master-tuple fibre exclusions.

### Thomas A. Plick (2017), “A New Constraint on Perfect Cuboids”

Source: *INTEGERS* 17 (2017), A3; [full text](https://math.colgate.edu/~integers/r3/r3.pdf).

Plick's proof is a modulo-125 argument. If (x^2+y^2equiv z^2pmod{125}), then one of the three squares is (0,25,) or (100mod125). Applying this repeatedly to the four cuboid equations yields: one of the seven segment lengths is divisible by 25, and among the other six either one more is divisible by 25 or two are divisible by 5. Thus (5^4) divides the product of all seven segment lengths. Plick explicitly notes that the argument does not force two lengths divisible by 25; he supplies a compatible residue pattern with only one such length.

**Relevance:** strong prior art for global 5-adic segment divisibility in M-75. It is not the same statement as “exactly one of the six physical pairwise-gcd atoms contains 5,” nor does it identify which atom carries the 5-adic support or map it to an E1 normalization gcd. Those differences should be stated explicitly whenever M-75 is described as potentially new.

### Jaap Top–Noriko Yui (2008), “Congruent number problems and their variants”

Source: MSRI Publications 44, *Algorithmic Number Theory*, pp. 613–640; [full PDF](https://library2.msri.org/books/Book44/files/19yui.pdf).

The survey explicitly models a perfect rational cuboid as a nontrivial rational point on the projective surface in (mathbb P^6) defined by the four Pythagorean equations. It reports Korec's 1984 small-cuboid exclusion and Butler's 2004 search improvement, and cites van Luijk's 2000 thesis for the fact that the full cuboid surface is of general type.

The survey then deliberately relaxes one of the seven rationality requirements. For the semi-perfect problem with three rational face diagonals it gives the affine system
(x^2+y^2=1, y^2+z^2=q^2, 1+z^2=w^2), and the birational model
[
u^2=(s^2t^2+1)(s^2+t^2).
]
It relates the resulting surfaces to K3/Kummer geometry and modularity. It records explicit examples and proves infinitely many solutions for both semi-perfect variants in its later sections, following Narumiya–Shiga, Beukers–van Geemen, and van Luijk.

**Relevance:** prior art for the global projective cuboid surface, the rational-point formulation, and adjacent K3/Kummer/elliptic surface methods. Semi-perfect families solve a relaxed problem and cannot be used as evidence for the full seven-distance problem. The full surface's general-type property does not by itself imply absence of rational points.

### Andrew Bremner (2018), “On perfect (K)-rational cuboids”

Source: *Bulletin of the Australian Mathematical Society* 97 (2018), 26–32; [DOI](https://doi.org/10.1017/S0004972717000697), [full PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/07722A7F85568D37E8A8AEC20E184B06/S0004972717000697a.pdf/on_perfect_k_rational_cuboids.pdf).

Here “perfect” means all seven lengths lie in an algebraic number field (K), not necessarily in (mathbb Q). Bremner proves existence over a number field of every degree (nge2), and infinitely many distinct cubic fields. The even-degree construction starts with a rational parametrization of the first three Pythagorean equations; the remaining condition is
[
t^8+68t^6-122t^4+68t^2+1=square.
]
The associated genus-three curve has only finitely many rational points, and adjoining a square root yields the required even-degree fields.

For odd degrees, the first three equations are parametrized by three Pythagorean parameter pairs. A discriminant calculation reduces the conditions to two quartic square conditions. Bremner exhibits a cubic example with (t^3-11t+12=0) and a quintic example. The quintic construction uses a genus-five curve, an effective degree-five divisor, Riemann–Roch, and an elliptic curve of rank one to produce infinitely many cubic fields.

**Relevance:** this is not a counterexample to the rational-(mathbb Q) perfect-cuboid problem. It is important field-of-definition prior art and demonstrates that the same polynomial Pythagorean system has solutions after number-field extension. Its genus-three curve is not Peschmann's master-tuple genus-three curve. Its genus-five curve is also distinct from (i) Cipollini's master-tuple fibre curve, (ii) Peschmann's genus-five torsion-translation cover, and (iii) the modular curve (X(8)) in Stoll–Testa.

### MacLeod (2013), “Computation of perfect ‘almost-cuboids’”

Source: *Glasnik Matematički* 48(1) (2013), 23–29; the full six-page PDF was read.

The paper concerns parallelepipeds with four rectangular faces and rational edges, face diagonals, and space diagonals. This is not a rectangular box: the parallelepiped geometry is different. The full paper derives a quartic model birational to the elliptic curve V^2=U(U+a^2)(U+q^2), uses rank/descent to generate ten rational almost-cuboid examples, and records two explicit conjectures about the special torsion subfamily. It is about a non-rectangular parallelepiped (four rectangular faces), not the rectangular cuboid. Its conclusions cannot be transferred to the full perfect-cuboid problem.

**Relevance:** adjacent geometry only. Do not import its conclusions as perfect-cuboid results.



### Tim S. Roberts (2010), “Some constraints on the existence of a perfect cuboid”

Source: *Australian Mathematical Society Gazette* 37 (2010), 29–31; [full issue PDF](https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf).

For primitive perfect cuboids, Roberts proves that at least one edge is divisible by 7 and at least one edge is divisible by 19, using direct enumeration of quadratic residues in the four cuboid equations. He also proves that every prime factor of the space diagonal is (1\bmod4): apply the three derived right-triangle equations (a^2+d_{bc}^2=d_s^2), etc.; a prime (3\bmod4) dividing the hypotenuse forces a common divisor of all three edges. This last result is also independently proved by Korec (1992), by a different local/Gaussian route.

**Relevance:** direct prior art for small-prime divisibility of edges and the split-prime support of the space diagonal. It does not prove the repository's atom-specific valuation assignments. Any M-family statement about prime divisors of the body diagonal or edge divisibility by 7/19 must cite Roberts/Korec.

### W. J. A. Colman (1988), “Some Observations on the Classical Cuboid and Its Parametric Solutions”

Source: *Fibonacci Quarterly* 26(4) (1988), 338–343; [full PDF](https://www.fq.math.ca/Scanned/26-4/colman.pdf).

Colman studies the classical Euler-brick system of three pairwise Pythagorean equations. A four-parameter construction reduces the final edge square condition to a quartic equation
(w^4+2Aw^3+2w^2-2Aw+1=t^2), where (A=D+D^{-1}). Starting from a known rational solution, a quadratic-square ansatz produces a rational transformation generating further solutions. Iterating gives infinitely many two-parameter families of increasing degree and complexity. The paper also constructs further families from an elliptic curve in a parameter (m), with rational points propagated by an involution.

**Relevance:** prior art for iterated Euler-brick parametrizations and the fact that distinct generated formulas need not be independent. This is relevant context for master-tuple and parameterization claims, but Colman does not give the complete primitive Euler-brick master tuple proved in the 2026 Peschmann/Cipollini papers, nor the six physical gcd-atom crosswalk.

### Spohn (1974) and Chein (1977), derived-cuboid families

Sources: Spohn, *Canadian Mathematical Bulletin* 17(4) (1974), 575–577, [DOI](https://doi.org/10.4153/CMB-1974-102-6); Chein, *Canadian Mathematical Bulletin* 20(4) (1977), 509–510, [DOI](https://doi.org/10.4153/CMB-1977-076-8).

Spohn studies the Eulerian family (x=a(4b^2-c^2), y=b(4a^2-c^2), z=4abc), with ((a,b,c)) a primitive Pythagorean triple, and its derived cuboid obtained by multiplying pairwise coordinates and reducing. He factors the derived body-diagonal square into four quartic factors (F_1F_2F_3F_4), proves several pairwise gcd relations, and leaves a possible exceptional generator-divisibility case involving 705180. Chein proves that the derived Eulerian triple is never perfect, closing that exceptional case for this particular family. Lagrange (1979) gives a broader French-language derived-cuboid treatment.

**Relevance:** these are family-specific nonexistence results and detailed gcd/factorization precedents. They are not a global nonexistence theorem. Their gcd arguments should be checked before asserting novelty for any generic derived-triangle or pairwise-factor gcd pattern.

### Sharipov (2015), “Asymptotic approach to the perfect cuboid problem”

Source: *Ufa Mathematical Journal* 7(3) (2015), 95–107; [MathNet record and PDF links](https://www.mathnet.ru/eng/ufa292).

The abstract states that the perfect-cuboid equations can be reduced to high-degree characteristic Diophantine equations with inequalities; the paper applies asymptotic methods to one such characteristic equation under the “second cuboid conjecture,” shrinking its integer parameter domain to improve a computer search. The record identifies the original paper language as Russian and provides an English-version PDF. The detailed PDF was not fully audited in this pass.

**Relevance:** a search-reduction method with a conditional/conjectural setup; do not treat it as a proof of unrestricted nonexistence or as a result on the repository's master-tuple fibers.

### Dragan (2014), “Notes on a Particular Class of Perfect Cuboids”

Source: *WSEAS Transactions on Mathematics* 13 (2014), 811–819; [journal record](https://wseas.com/journals/articles.php?id=4926).

The abstract concerns the subclass with exactly two even edges, using Euclidean parametrizations of the face Pythagorean triples and a computerized algebraic solver. It explicitly notes the generating parameter pairs are not assumed coprime, so the resulting triangles need not be primitive, and says further generalization is needed to cover a broader class. Only the abstract/metadata was inspected here; no theorem-level result is imported.

**Relevance:** weak, restricted-class lead only. It does not establish a general perfect-cuboid constraint and should not be used as a priority obstacle without a full proof audit.


## Bibliographic leads not fully read in this pass

- **Leech (1977), “The Rational Cuboid Revisited,”** *American Mathematical Monthly* 84, 518–533, DOI 10.1080/00029890.1977.11994405, and its 1978 erratum. Its role in the classical parameterization and 4:3 aspect-ratio descent is noted in later papers; the complete article and erratum were not available as readable primary text in this pass.
- **Bremner (1988), “The rational cuboid and a quartic surface,”** *Rocky Mountain Journal of Mathematics* 18(1), 105–121/122, DOI 10.1216/RMJ-1988-18-1-105. Bibliographic record and citations were verified, but the article text was not obtained here. Do not attribute detailed theorem statements without reading it.
- **van Luijk (2000), “On perfect cuboids,”** undergraduate thesis. Top–Yui reports the general-type result for the full cuboid surface; the thesis itself was not fetched in this pass.
- **Narumiya–Shiga (2001), Beukers–van Geemen (1995), Colman (1988):** identified through Top–Yui's survey and bibliographic records. They concern semi-perfect cuboid surfaces or relaxed variants; the Beukers–van Geemen item is an unpublished preprint not independently located.
- **Korec (1984), “Nonexistence of a small perfect rational cuboid”:** bibliographic record verified. The 1992 Korec paper was read; the 1984 proof was not independently re-read in this pass.

## Novelty consequences for M-75–M-81

- **M-75:** Plick's modulo-125 result, Roberts's 7- and 19-divisibility results, and Korec's Gaussian factor allocation/body-diagonal restrictions are explicit prior art. Colman's iterative Euler-brick parameterizations and Spohn–Chein's family-specific derived-cuboid gcd/factor arguments are also relevant antecedents. The candidate contribution remains the exact six-atom localization and its master/E1 coordinate crosswalk, not the general divisibility, parametrization, or Gaussian factorization facts.
- **M-76:** Top–Yui and Paulsen–West establish the congruent-number geometric context; Asiryan establishes the subgroup rank lower bound. de Grey–Gibbs–Helm adds independent elliptic-rank aspect-ratio exclusions, while Roberts/Korec supply classical split-prime constraints. No atom-resolved local Kummer/T-branch correspondence was found in these works.
- **M-77:** de Grey–Gibbs–Helm provide cuboid-specific algorithms and SFP bookkeeping, but not the repository's six-observation F2 decoder. The decoder's abstract linear algebra remains routine.
- **M-78:** None of these sources supplies the physical atom-to-Cipollini six-sum genus-five Kummer fingerprint. Bremner's separate genus-five number-field curve reinforces the need to identify curves by equations and moduli, not genus alone.
- **M-79:** Korec and Gaussian Pythagorean literature establish broad split-prime/Gaussian factorization methods; Peschmann and Wongpradit–Sangwisut establish the specific E1/Gaussian ingredients. The candidate remains the physical q_A/q_B/q_C atom and torsion-sign orientation map.
- **M-80:** no effect; external Lean formalization is not novel.
- **M-81:** Top–Yui's surface formulation is historical prior art; Stoll–Testa and Horie–Yamauchi are the stronger modern global-surface references. No physical atom/Picard character map is established.

## Search limitations and next coverage

This is a keyword-guided web/archive sweep, not an exhaustive priority search. It does not replace MathSciNet, zbMATH, ProQuest dissertation search, national-library catalogues, or systematic citation chasing in all languages. The next high-value sources to obtain in full are Leech (1977) plus erratum, Bremner (1988), van Luijk (2000), and the 1984 Korec paper. Then compare their exact parametrizations and local congruences against the repository's master tuple and six-atom definitions. Until that work is complete, all novelty language must remain provisional.


A further sweep and detailed review has now been completed in `LITERATURE_DEEP_REVIEW_SHARIPOV_DEGREY_AMRAL_2026-12-10.md`, covering Sharipov–Ramsden's S3 factor equations and inverse reconstruction, de Grey–Gibbs–Helm's BPC/SFP/elliptic-rank framework, and provisional AMRAL 2026 Gaussian-orbit and fixed-slice preprints. The newer report narrows M-77 and M-79 novelty boundaries and records all source-quality limitations.
