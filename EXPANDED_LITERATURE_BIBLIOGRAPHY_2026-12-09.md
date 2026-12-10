# Expanded literature bibliography and research map

**Snapshot:** 2026-12-09  
**Branch:** `research/internet-update-2026-12-09`  
**Registry:** `research/sources.json` (109 source records as of 2026-12-10)

This is a literature map, not a claim that every listed source is correct or that every lead has been fully read. The global rational/integer perfect-cuboid problem remains open. A finite search, a fixed-parameter theorem, a theorem over a number field other than Q, or a theorem for a semi-perfect variant must not be described as a solution of the unrestricted problem.

## 1. Core direct literature

### 1.1 Classical parameterizations and arithmetic restrictions

- **Johann Halcke (1719), Nicholas Saunderson (1740).** Early Euler-brick and rational-cuboid constructions. Tou's modern survey attributes the first rational-cuboid parameterization to Saunderson (1740). These are primary historical sources and should be checked for precise attribution and normalization.
- **Leonhard Euler (1772).** Classical one-parameter family for the *semi-perfect* rational cuboid problem (three integral face diagonals, body diagonal not required). Top–Yui reproduce the parameterization in §8. It is a nearby problem, not a perfect cuboid.
- **John Leech, “The Rational Cuboid Revisited,” American Mathematical Monthly 84 (1977), 518–533**, DOI [10.1080/00029890.1977.11994405](https://doi.org/10.1080/00029890.1977.11994405); erratum, *Amer. Math. Monthly* 85 (1978), 472. A foundational systematic treatment; check the erratum before relying on detailed formulae.
- **W. G. Spohn, “On the Integral Cuboid,” American Mathematical Monthly 79 (1972), 57–59**, and **“On the Derived Cuboid,” Canadian Mathematical Bulletin 17 (1974), 575–577**. Classical derived-cuboid constructions and constraints. The repository's source registry retains the citations as leads; retrieve original texts before using exact statements.
- **Ivan Korec, “Nonexistence of a small perfect rational cuboid, II,” Acta Mathematica Universitatis Comenianae 44/45 (1984), 39–48**, and **“Lower bounds for perfect rational cuboids,” Mathematica Slovaca 42 (1992), 565–582.** Small-size exclusions and strong arithmetic restrictions on the body diagonal. The 1992 result rules out a body diagonal that is a prime power or a product of two primes; it is not a general nonexistence theorem.
- **Tim S. Roberts, “Some constraints on the existence of a perfect cuboid,” Australian Mathematical Society Gazette 37 (2010), 29–31.** Elementary divisibility restrictions including forced factors 7 and 19 on edges and the condition that every prime divisor of the space diagonal is 1 mod 4.
- **Thomas A. Plick, “A New Constraint on Perfect Cuboids,” INTEGERS 17 (2017), A3.** A modulo-125 argument sharpens the forced 5-adic divisibility of the product of the seven lengths. It is especially relevant to the repository's exact 5-support allocation, but the exact theorem should be compared with the six-gcd atom model.
- **Robert D. Matson, “Results of computer search for a perfect cuboid” (2015).** Optimized search lower bounds recorded in the source registry: odd edge below (2.5cdot10^{13}), minimum edge below (5cdot10^{11}). This is a bounded computational exclusion.
- **Randall L. Rathbun, “The Integer Cuboid Table,” arXiv:1705.05929.** A Pythagorean-group search and a large database of integer cuboids. Useful for search architecture, data, and Euler-brick enumeration—not a global result.

### 1.2 Modern search and aspect-ratio constraints

- **Aubrey de Grey, Philip Gibbs, Louie Helm, “Novel required properties of, and efficient algorithms to seek, perfect cuboids,” arXiv:2401.06784 (2024),** published in *Geombinatorics Quarterly* 33(3), 107. [arXiv](https://arxiv.org/abs/2401.06784). Develops two search algorithms motivated by perfect plinths, new two-parameter edge-cuboid families, and restrictions on possible face/internal-rectangle aspect ratios. This is a source for more efficient enumeration and necessary conditions. It does not prove nonexistence.
- **Allan J. MacLeod, “Computation of perfect almost-cuboids,” Glasnik Matematički 48(68) (2013).** Studies a nearby geometry with four rectangular faces and elliptic/descent methods. Potentially useful for transferring techniques, but distinguish the target problem carefully.
- **Weilun Da, “Perfect parallelepipeds and the perfect cuboid: two conjectures, four special loci, and a Gaussian criterion,” Zenodo (2026-08-11),** [record](https://zenodo.org/records/21885730). Reports a Gaussian-rational criterion and several empirically cuboid-free loci. This is an unreviewed research lead; the PDF and scripts have not been independently audited in this sweep. The criterion is worth cross-walking with the master-tuple Gaussian norm and the three derived-triangle square classes.

## 2. Parameterization and field-of-definition literature

- **Erik R. Tou, “Parameterizations for Rational Cuboids and Pyramids,” Mathematics Magazine (2025),** DOI [10.1080/0025570X.2025.2540251](https://doi.org/10.1080/0025570X.2025.2540251). Modern synthesis of early parameterizations with an elliptic-curve framework; also extends the approach to Euler pyramids. High-priority source for identifying equivalences among old and new parameterizations.
- **Andrew Bremner, “On perfect K-rational cuboids,” Bulletin of the Australian Mathematical Society 97(1) (2018), 26–32**, DOI [10.1017/S0004972717000697](https://doi.org/10.1017/S0004972717000697). Proves existence over infinitely many cubic fields and, for each degree (nge2), over some number field of degree (n). It does not settle the (mathbb Q)-rational problem. Its Riemann–Roch construction may be useful for understanding which obstruction is specifically rational.
- **Saunderson/Halcke historical parameterizations** should be compared directly against the complete primitive Euler-brick master-tuple parameterization in Peschmann. The master-tuple theorem claims exhaustiveness up to its labeling/scaling conventions; do not assume every historical formula is a distinct family.

## 3. Congruent-number and elliptic-curve route

- **Jaap Top and Noriko Yui, “Congruent number problems and their variants,” MSRI Publications 44 (2008), 613–640.** [Open PDF](https://library2.msri.org/books/Book44/files/19yui.pdf). This is the central bibliography-mining survey. §6 treats the perfect rational cuboid surface; §§7–8 treat semi-perfect variants, K3 and Kummer surfaces, elliptic surfaces, and modular forms. It records the projective surface model, earlier small searches, and the general-type result attributed to van Luijk. The source registry's author field has been corrected to **Jaap Top** (not Florian Top).
- **William Paulsen and Graham West, “On perfect cuboids and CN-elliptic curves,” Houston Journal of Mathematics 48 (2022), 227–240.** [Journal page](https://math.uh.edu/~hjm/Vol48-2.html). Associates a hypothetical perfect cuboid with three compatible points on a congruent-number elliptic curve, proves a rank-one obstruction, and reports computations for congruent numbers up to 7500. The rank argument's gap is addressed by Asiryan below.
- **Valery Asiryan, “On the Rank Condition for Perfect Cuboids,” arXiv:2610.10643 (2026).** [arXiv](https://arxiv.org/abs/2610.10643). Corrects a gap in the Paulsen–West proof and proves that the three points of any positive cuboid configuration generate a subgroup of rank at least two. This is an unconditional necessary condition, not a nonexistence proof.
- **Valery Asiryan, “Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids,” arXiv:2609.38650 (2026).** [arXiv](https://arxiv.org/abs/2609.38650). Proves finiteness for each fixed squarefree invariant (N) and a weighted zero-density statement. It does not give a uniform height bound over all (N), total finiteness, or emptiness.
- **John Ramsden and Ruslan Sharipov, “Two and three descent for elliptic curves associated with perfect cuboids,” arXiv:1303.0765.** [arXiv](https://arxiv.org/abs/1303.0765). Earlier 2- and 3-descent on cuboid elliptic families; relevant prior art for any new descent construction.

**Repository implication.** The current three-derived-triangle identity ([t_1t_2t_3]=[N]) should be compared against the Kummer square-class bookkeeping in Paulsen–West/Asiryan and the Gaussian/quarter-triangle identities in yachi's formalization. The rank-at-least-two theorem does not control rank-three configurations, and the current rank-two table has unresolved one- and two-odd cases.

## 4. Cuboid surfaces, K3/Kummer geometry, and semi-perfect variants

- **Michael Stoll and Damiano Testa, “Curves on the surface of cuboids,” Mathematics of Computation (2026), DOI [10.1090/mcom/4238](https://doi.org/10.1090/mcom/4238).** [Warwick repository record](https://wrap.warwick.ac.uk/id/eprint/48790/). Peer-reviewed. Determines the Picard group and Galois-module structure of the minimal desingularization, computes the geometric automorphism action, and classifies integral curves of degree at most six. This is the strongest established modern geometric foundation in the registry.
- **Andrew Bremner, “The rational cuboid and a quartic surface,” Rocky Mountain Journal of Mathematics 18(1) (1988), 105–121.** Classical quartic-surface and elliptic-pencil approach to the semi-perfect cuboid problem; cited by Top–Yui.
- **Frits Beukers and Bert van Geemen, “Rational cuboids,” Utrecht preprint (1995).** Unpublished preprint cited by Top–Yui for semi-perfect rational cuboid/K3 methods. The standalone manuscript has not been independently retrieved in this sweep; treat as a bibliographic lead until obtained.
- **Ronald van Luijk, “On perfect cuboids,” Doctoraalscriptie, Universiteit Utrecht (2000).** Cited by Top–Yui for the general-type property of the perfect-cuboid surface and for semi-perfect geometry. The thesis should be retrieved and checked directly before importing detailed results.
- **Noboru Narumiya and Hiroshi Shiga, “On certain rational cuboid problems,” Nihonkai Mathematical Journal 12(1) (2001), 75–88.** Semi-perfect cuboids, elliptic fibrations and Kummer surfaces. Top–Yui describe the associated elliptic surface, its birational Kummer description over (mathbb Q(sqrt2)), and explicit parametric solutions. These are nearby variants, not the full perfect problem.
- **W. J. A. Colman, “On certain semiperfect cuboids,” Fibonacci Quarterly 26(1) (1988), 54–57.** Bibliographic details verified from Top–Yui's reference list; relevant semi-perfect prior art.
- **Shuma Sato, “Curves of Genus at Most One on the Perfect Cuboid Surface,” Hexagon manuscript, v1.** [PDF](https://hexagonmath.org/pdf/2612.00964v1). This item is future-dated relative to the 2026-12-09 snapshot and is not peer-reviewed; the number is not an arXiv identifier. Keep it on a watchlist only. The earlier partial audit did not verify its global surface/lattice classification.

**Important distinction.** The surface for the full perfect-cuboid problem, the K3 quotient used by Stoll–Testa, and the Kummer surfaces arising in semi-perfect variants are related but not interchangeable. A result about rational points on one quotient or a semi-perfect surface does not automatically settle the full seven-coordinate problem.

## 5. Master tuples, quartics, and fixed-fiber arithmetic geometry

- **René Peschmann, “Quartic reductions and elliptic obstructions for perfect Euler bricks,” arXiv:2604.09328 (2026).** [arXiv](https://arxiv.org/abs/2604.09328). Reduces the perfect-brick condition to a simultaneous quartic square problem, then to a genus-three curve (w^2=lambda^8+Alambda^4+1), with elliptic quotients, Kummer character and 2-descent. The paper explicitly leaves residual cases and does not claim global nonexistence.
- **René Peschmann, “A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers,” arXiv:2604.28072 (2026).** [arXiv](https://arxiv.org/abs/2604.28072). Gives a complete primitive Euler-brick master-tuple reduction and excludes 1,072 specified fibers with (max(m,n)le100). These are fiberwise unconditional results; not all parameter fibers.
- **René Peschmann, “Exponent-one blockers and a Mordell–Weil construction of Euler bricks,” arXiv:2605.00573 (2026).** [arXiv](https://arxiv.org/abs/2605.00573). Introduces the E1 square-norm obstruction and a Mordell–Weil generator for further Master-Hits. The universal blocker phenomenon is conjectural; the paper reports finite factorizations and generated examples, not a universal theorem.
- **Ricky Cipollini, “Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem,” arXiv:2609.14526 (2026).** [arXiv](https://arxiv.org/abs/2609.14526). Complements Peschmann's bounded fiber list. The p-adic height-tail argument remains independently unaudited in the current project notes.
- **Daiki Ando, “Chabauty–Coleman on fibres of the perfect cuboid surface,” code and manuscript repository.** [GitHub](https://github.com/nkc-daiki/perfect-cuboid-chabauty). A genus-five to genus-two Prym/Chabauty route with bounded integer-parameter claims. The current project audit records a contradiction in the manuscript's generic-rank argument and a flawed local divisibility inference; do not rely on its generic theorem statements without repairing those gaps. The finite range claim is logically separate and still requires certificate replay.
- **Sharipov–Asiryan polynomial program:** Ruslan Sharipov, [arXiv:1108.5348](https://arxiv.org/abs/1108.5348); Valery Asiryan, [arXiv:2510.11768](https://arxiv.org/abs/2510.11768), [arXiv:2610.25319](https://arxiv.org/abs/2610.25319), and [arXiv:2611.10012](https://arxiv.org/abs/2611.10012). These address the first, second and third Sharipov polynomial tracks, including elliptic rank, genus-two Chabauty, and a 2-adic factor-degree sieve. The third paper excludes 54 of 76 nontrivial factor-degree patterns but leaves 22; it does not prove full irreducibility or exclude all rational roots.

## 6. Formalization and computational repositories

- **yachi/lean-playground, PerfectCuboid modules.** [GitHub](https://github.com/yachi/lean-playground). Extensive Lean 4/Mathlib formalization of classical divisibility, master tuples and selected fibers, prime-support restrictions, congruent-number/Kummer reductions, quarter-triangle conditions, Gaussian identities and polynomial certificates. Source-level inspected in the project; not locally rebuilt. Distinguish kernel-checked theorems from data certificates, partial branches, and infrastructure according to the repository's own README.
- **Kantharr/PerfectCuboidResearch.** [GitHub](https://github.com/Kantharr/PerfectCuboidResearch). Lean work on product-only normal forms and converse conditions. Source inspected but not built locally; preserve the stated no-bad-prime condition in the converse.
- **Rfishmio/perfect-cuboid-p2q-p3q.** [GitHub](https://github.com/Rfishmio/perfect-cuboid-p2q-p3q). Partial body-diagonal factorization exclusions; compare the exact scope of each theorem.
- **umpolungfish/perfect_cuboid.** [GitHub](https://github.com/umpolungfish/perfect_cuboid). A Lean framework whose advertised nonexistence theorem assumes descent axioms that encode the missing step. Useful as a formalization example, not a proof of nonexistence.
- **AMRAL/EveMissLab packages.** These include bounded searches, fixed rational slices, (p^2q) orbit bookkeeping, gcd profiles and many Lean candidates. The project maintains individual source records and proof-status cautions. Do not elevate uncompiled Lean candidates, unreproduced scripts, or open orbit representatives to theorem status.

## 7. General methods that are relevant but not cuboid-specific

The following are method references, not direct perfect-cuboid results:

- **Chabauty (1941), Coleman (1985), Faltings (1983):** rational points on curves of genus greater than one and effective bounds under rank hypotheses.
- **Mordell–Weil and 2-isogeny descent:** standard rank/Selmer methods used in the Peschmann, Cipollini, Ando and polynomial approaches.
- **Kolyvagin (1988), Gross–Zagier (1986), modular symbols and modularity:** certification of rank-zero elliptic curves from nonzero central (L)-values under the relevant hypotheses.
- **Shioda (1990), Oguiso–Shioda (1991), Shioda–Inose (1977), Inose (1976/1978), Vinberg (1983), Keum–Kondō (2001):** elliptic surfaces, Mordell–Weil lattices, singular K3 surfaces and Kummer automorphisms.
- **Darmon–Granville (1995), Beukers (1998):** generalized Fermat equations and finiteness methods that may be useful after a genuine reduction to a superelliptic equation.
- **Top–Yui's bibliography** also cites Tunnell, Waldspurger, Long, Yoshida, Goto and others for congruent-number variants and modular forms. These are useful when a cuboid reduction genuinely lands on those elliptic or K3 families; they are not direct cuboid obstructions by themselves.

## 8. New cross-literature research targets for this repository

1. **Parameterization dictionary.** Compare Saunderson, Tou's modern elliptic synthesis, Peschmann's complete master tuple, and the product-only normal form. Prove explicit birational/integral maps and identify exactly which gcd/support conditions distinguish equivalent parametrizations.
2. **Gaussian norm unification.** Put Peschmann's (f_1=N_{mathbb Z[i]}(zeta)), Weilun Da's (N(t),N(t^2-1),N(t^2+1)), the three derived-triangle quarter-character identities, and the product-only Gaussian variables in one diagram. Seek a shared primitive factor whose valuation is forced to be odd.
3. **Surface-to-elliptic compatibility.** Cross-walk Stoll–Testa's Picard/Galois and Beauville structure with the congruent-number curve (E_N) and the Kummer character table. Do not conflate the quotient surface with the original cuboid surface.
4. **Rank-two plus rank-three.** Use Asiryan's rank-at-least-two theorem as a necessary condition; finish the remaining rank-two parity patterns and develop an independent argument for generated rank three.
5. **Local-to-global support.** Combine Korec's body-diagonal factorization, Roberts' forced edge primes, Plick's mod-125 allocation, the six gcd atoms, and the E1 normalization gcds. This is a concrete route to sharpen prime support without pretending finite congruence sieves are global proofs.
6. **Uniformity.** Asiryan gives finite fibers at fixed (N); Peschmann/Cipollini/Ando give fixed fibers or bounded parameter ranges. The missing global ingredient is a uniform height/(N) bound or an exceptional-locus argument. Under the project's working abc/Vojta hypotheses, write down the exact variety, divisor, height and radical inequalities before claiming any consequence.

## 9. Search coverage and limitations

The sweep queried arXiv, journal and institutional repositories, historical bibliography citations, and GitHub formalization/search projects. It followed the references in Top–Yui's 2008 survey and cross-checked current arXiv identifiers for the major 2026 preprints. The structured source registry now has 53 records and labels peer-reviewed articles, preprints, theses, formalization repositories, computational packages, and unverified leads separately.

This is deliberately a **living bibliography**, not a claim of exhaustive coverage of every paper ever mentioning Euler bricks. Several older primary texts and unpublished items (especially Beukers–van Geemen and van Luijk's thesis) remain to be obtained and read directly. The next literature pass should mine the full reference lists of Leech, Tou, Stoll–Testa, and the Peschmann/Cipollini papers, and search MathSciNet/ zbMATH citation chains for uncatalogued papers. Every imported theorem must be checked against its original statement and hypotheses.


## Second-wave source supplement

The primary-source and method-reference expansion is in [SECOND_WAVE_LITERATURE_SWEEP_2026-12-09.md](SECOND_WAVE_LITERATURE_SWEEP_2026-12-09.md). It recovers the Spohn–Chein–Lagrange derived-cuboid chain, Colman's iterative and Gaussian-integer papers, Luca's square-triangle equivalence, Freitag–Salvati Manni's theta-function model of the full box variety, Hartshorne–van Luijk's related K3 surface, and further K3/Kummer/elliptic-surface method references. The historical section counts above describe earlier snapshots. The canonical registry now contains 101 distinct source records as of 2026-12-10.


## 8. Deep modular, Picard-lattice, and low-genus curve literature (new)

- **Michael Stoll and Damiano Testa, “Curves on the surface of cuboids,” Math. Comp. (2026), DOI 10.1090/mcom/4238.** Full Picard group of rank 64 and discriminant −2^28, Galois/automorphism saturation, algebraic Brauer group, 11 genus-5 fibrations and their genus-1/2/3 quotients, 15 elliptic fibrations on the Euler-brick K3 quotient, and complete classification of integral curves of degree at most 6. [Open manuscript](https://wrap.warwick.ac.uk/id/eprint/48790/2/WRAP-Curves-surface-cuboids-26.pdf).
- **Nils Bruin, Jordan Thomas, Anthony Várilly-Alvarado, “Explicit computation of symmetric differentials and its application to quasi-hyperbolicity,” Algebra & Number Theory 16 (2022), 1377–1405, DOI 10.2140/ant.2022.16.1377; arXiv:1912.08908.** On the full cuboid surface, nonexceptional rational curves must pass through at least seven nodes; genus-one curves at least two.
- **Natalia García-Fritz and Giancarlo Urzúa, “Families of explicit quasi-hyperbolic and hyperbolic surfaces,” Math. Z. 296 (2020), 573–593, DOI 10.1007/s00209-019-02439-x; arXiv:1804.07671.** Explicit Vojta/symmetric-differential method for the singular cuboid surface and related general-type surfaces.
- **Andrew Bremner, “The rational cuboid and a quartic surface,” Rocky Mountain J. Math. 18 (1988), 105–122, DOI 10.1216/RMJ-1988-18-1-105.** Elliptic pencils on a quartic surface arising from a relaxed cuboid system.
- **W. J. A. Colman, “Some Observations on the Classical Cuboid and Its Parametric Solutions,” Fibonacci Quarterly 26 (1988), 338–343.** Iterated two-parameter Euler-brick parametrizations and a residual quartic square condition; parameter families may overlap.
- **W. J. A. Colman, “On Certain Semi-Perfect Cuboids,” Fibonacci Quarterly 26 (1988), 54–57.** Family-specific exclusion for a semi-perfect category.
- **Narumiya–Shiga (2001), “On certain rational cuboid problems,” Nihonkai Math. J. 12, 75–88; Beukers–van Geemen (1995), unpublished “Rational cuboids”; Ronald van Luijk (2000), *On perfect cuboids*, thesis.** Important antecedents for semi-perfect K3/Kummer constructions and the full-surface geometry. Read the primary texts before relying on detailed statements.

**Crosswalk note.** These references now connect the repository's curve-lift/branch-count work to the full box surface's exceptional-divisor intersection bounds, and connect torsion-intersection to the level-8 modular interpretation. See `DEEP_LITERATURE_CONNECTIONS_MODULAR_PICARD_K3_2026-12-09.md`. Do not conflate the Stoll–Testa K3 quotients, the six-line auxiliary K3, the product-only K3, and semi-perfect Kummer surfaces without explicit maps.


## 9. Congruent-character and rational-cuboid parameterization literature (new)

- **William Paulsen and Graham West, “On perfect cuboids and CN-elliptic curves,” Houston J. Math. 48(2) (2022), 227–240.** Necessary condition: all three Heron angles of the derived cuboid share a corresponding congruent number; rank-one case excluded; higher ranks tested through 7500. Formula-level crosswalk to our N and Beauville characters remains open. [Journal issue](https://www.math.uh.edu/~hjm/Vol48-2.html).
- **Erik R. Tou, “Parameterizations for Rational Cuboids and Pyramids,” Mathematics Magazine (2025), DOI 10.1080/0025570X.2025.2540251.** Elliptic-curve synthesis of rational-cuboid parameterizations and generalization to Euler pyramids. Rational cuboid means edges and face diagonals rational; it does not require a rational body diagonal. [Publisher](https://doi.org/10.1080/0025570X.2025.2540251).
- **Allan J. MacLeod, “Computation of Perfect ‘Almost-Cuboids’,” Glasnik Matematicki 48(1) (2013), 23–29, DOI 10.3336/gm.48.1.02.** Elliptic curves/descent for a neighboring parallelepiped geometry with four rectangular faces.
- **Jorge F. Sawyer and Clifford A. Reiter, “Perfect parallelepipeds exist,” Math. Comp. 80 (2011), 1037–1040, DOI 10.1090/S0025-5718-2010-02400-7.** Explicit perfect parallelepipeds, generally non-rectangular; not perfect cuboids.
- **Benjamin D. Sokolowsky, Amy G. VanHooft, Rachel M. Volkert, and Clifford A. Reiter, “An infinite family of perfect parallelepipeds,” Math. Comp. 83 (2014), 2441–2454, DOI 10.1090/S0025-5718-2013-02791-3.** Infinite family with two nonparallel rectangular faces; the paper develops conjectures whose truth would imply no perfect cuboid.

See `LITERATURE_SUPPLEMENT_CN_RATIONAL_CUBOIDS_2026-12-09.md` for the exact proposed crosswalks and scope cautions.


## 10. Beauville, level-8 modular curves, and Gaussian character literature (2026-12-10)

- **Arnaud Beauville, “A tale of two surfaces,” arXiv:1303.1910 (2013).** The cuboid surface is the canonical quotient of a product of two genus-five curves by a free diagonal \((\mathbb Z/2)^2\)-action; the genus-five curves are étale covers of genus-two curves determined by Lagrangian 2-torsion. It also connects this surface to a double étale cover of the Schoen surface. [arXiv](https://arxiv.org/abs/1303.1910).
- **Stoll–Testa, “Curves on the surface of cuboids,” Math. Comp. (2026), DOI 10.1090/mcom/4238, §4.** The explicit genus-five curve is the modular curve \(X(8)\), and the full cuboid surface is \((X(8)\times X(8))/G_0\) over \(\mathbb Q(i)\), with \(G_0\cong(\mathbb Z/2)^3\) acting diagonally by sign changes. [Accepted manuscript](https://wrap.warwick.ac.uk/id/eprint/48790/2/WRAP-Curves-surface-cuboids-26.pdf).
- **Freitag–Salvati Manni, “Parametrization of the box variety by theta functions,” Michigan Math. J. 65 (2016), 675–691; arXiv:1303.6495.** Gives theta-function coordinates and the modular quotient of two level-eight modular curves by a diagonal level-four subgroup; also identifies a Kummer quotient and a level-4/8 elliptic moduli problem. [arXiv](https://arxiv.org/abs/1303.6495).
- **John Ramsden and Ruslan Sharipov, “Two and three descent for elliptic curves associated with perfect cuboids,” arXiv:1303.0765 (2013).** Primary 37-page manuscript read. Studies two parameter-dependent Mordell-curve families with 2-isogeny descent in the rational-2-torsion case and 3-descent otherwise. Its parameter \(N_0\) is unrelated notation to the repository's squarefree invariant \(N\); no exact master-tuple coordinate map is known. [arXiv](https://arxiv.org/abs/1303.0765).

The detailed crosswalk is in LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md. It records the three Gaussian twist classes \(2\\xi,\\xi^2-1,\\xi^2+1\), their pairwise elliptic twists, the exact derived-triangle gcd products in the six physical atom coordinates, and the rank-two \(\\mathbb F_2\) character matrix. The global \(X(8)\) curve must not be conflated with Cipollini's genus-five master-tuple fibre curve.



## 11. Picard modular congruence towers and the cuboid surface (2026-12-10)

- **A. Muhammed Uludağ, “Covering Relations Between Ball-Quotient Orbifolds,” Math. Ann. 328 (2004), 503–523; arXiv:math/0304412.** Primary manuscript read. Constructs towers of ball-quotient orbifolds on \(\mathbb P^2\) and K3 surfaces. Its four-line/three-diagonal arrangement is the base orbifold used in the cuboid surface's Gaussian Picard modular presentation. [arXiv](https://arxiv.org/abs/math/0304412).
- **Rolf-Peter Holzapfel and Maria Petkova, “An Octahedral Galois-Reflection Tower of Picard Modular Congruence Subgroups,” Progress in Mathematics 304 (2013), 377–401.** Primary PDF read. Over \(\mathbb Z[i]\), they construct the tower \(\Gamma(2)\triangleleft\Gamma'\triangleleft\Gamma(1-i)\triangleleft\Gamma\), with \(\Gamma/\Gamma(2)\cong\mathbb Z/2\times S_4\); the index-24 intermediate group \(\Gamma'\) is the Uludağ surface group. [DOI](https://doi.org/10.1007/978-3-0348-0487-5_11).
- **Benjamin Bakker and Jacob Tsimerman, “The Kodaira dimension of complex hyperbolic manifolds with cusps,” Compositio Math. 154 (2018), 549–564, DOI 10.1112/S0010437X1700762X.** Primary PDF read. General cusp-volume, divisor positivity, and Kodaira-dimension results; a methodological citation in Sato's proof, not a direct cuboid classification theorem. [DOI](https://doi.org/10.1112/S0010437X1700762X).
- **Ernst Kani, “Perfect Cuboids and the Box Variety,” CMS conference abstract (2014).** One-page abstract only; useful orientation, not a technical theorem source. [Abstract](https://www2.cms.math.ca/Reunions/hiver14/res/pdf/aag-ek.pdf).
- **aomussi, perfect-cuboid-curves computational companion, tag v1.0.0 (commit 7270ef1).** Source-inspected README and scripts; not executed here. Appendix A.5 finite sweeps are consistency checks only and do not enter the proof. [Code](https://github.com/aomussi/perfect-cuboid-curves/tree/v1.0.0).

**Group-theoretic crosswalk.** Sato's index-24 subgroup \(\Gamma_P=\pi_2^{-1}(Z(G_2))\) is the same Gaussian Picard subgroup as Holzapfel–Petkova's \(\Gamma'=\langle\Gamma(2),\sigma_0\rangle\). Its index-64 level-four subgroup \(\Lambda\) has quotient \((\mathbb Z/2)^6\), matching the sign deck group of the cuboid surface. The full quotient of order 1536 has the same exact extension by \((\mathbb Z/2)^6\) and \(S_4\) as Stoll–Testa's full automorphism group. The detailed comparison and the caveat that Sato's uniformization remains unverified are in LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md.


- **R.-P. Holzapfel, “Complex Hyperbolic Surfaces of Abelian Type,” Serdica Math. J. 30 (2004), 207–238.** Primary manuscript read, especially §7 on the Kummer surface of the rational-cuboid problem. It gives a Picard modular ball quotient model of the Gaussian Kummer surface, but its claim that Γ/Γ(2) is binary octahedral conflicts with Holzapfel–Petkova (2013) and Sato (2026), who compute Z/2×S4. These order-48 groups are nonisomorphic; the discrepancy is explicitly preserved for further audit. [PDF](https://www.math.hu-berlin.de/~zyska/Holzapfel/Articles/2004.pdf).


- **Ryoichi Kobayashi, Shu Nakamura, and Fumio Sakai, “A Numerical Characterization of Ball Quotients for Normal Surfaces with Branch Loci,” Proc. Japan Acad. Ser. A 65 (1989), 238–241.** Full text read. The log-canonical orbifold Miyaoka–Yau inequality has equality exactly for finite-volume complex 2-ball quotients; this is the foundational criterion used in Sato's argument. [DOI](https://doi.org/10.3792/pjaa.65.238).
- **Matthew Stover, “Volumes of Picard Modular Surfaces,” Proc. Amer. Math. Soc. 139 (2011), 3045–3056; arXiv:1005.4436.** Full text read. Gives orbifold Euler–Poincaré characteristic 1/32 for the standard Gaussian Picard group. An explicit integral Hermitian-form change of basis identifies Stover's lattice with Sato's base lattice; combined with Sato's reported index 1536 this gives Euler number 48. See M-33 and the detailed literature crosswalk. [arXiv](https://arxiv.org/abs/1005.4436).


## Cuboid surface (L)-function and Galois representation

- **Madoka Horie and Takuya Yamauchi, “The (L)-function of the surface parametrizing cuboids,” arXiv:2512.22520 (2025).** [arXiv](https://arxiv.org/abs/2512.22520). Computes the degree-two étale (L)-function of the smooth projective cuboid surface using weight-3 newforms of levels 8, 16, and 32 plus Tate/quadratic-character factors; determines the rank-64 geometric Picard group as a (G_{mathbb Q})-module, with divisor fields (mathbb Q), (mathbb Q(i)), (mathbb Q(sqrt{-2})), and (mathbb Q(sqrt2)). Primary text read. It refines the Stoll–Testa global-surface modular picture but gives no rational-point nonexistence theorem and no known map to the six physical gcd atoms. See `LITERATURE_KEYWORD_SWEEP_KUMMER_ATOM_SURFACE_LFUNCTION_2026-12-10.md`.
