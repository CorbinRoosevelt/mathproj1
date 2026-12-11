# Second-wave literature sweep: primary sources, derived cuboids, and modular surface methods

**Date:** 2026-12-09  
**Branch:** `research/internet-update-2026-12-09`  
**Structured registry after this pass:** 87 source records  
**Scope:** a second bibliography-mining pass, starting from the full references and cuboid sections of Top–Yui (2008), Leech (1977, 1981), Spohn (1972, 1974), Chein (1977), Lagrange (1975–79), and related citation chains.

This note supplements, rather than replaces, `EXPANDED_LITERATURE_BIBLIOGRAPHY_2026-12-09.md`. It distinguishes (i) results about the full perfect cuboid, (ii) results about Euler bricks/rational cuboids or derived families, (iii) semi-perfect variants, and (iv) general arithmetic-geometry tools. The unrestricted positive rational/integer perfect-cuboid problem remains open.

## 1. Newly recovered classical primary literature

### 1.1 Eulerian and derived-cuboid family exclusions

These papers are particularly relevant to the repository's product-only and pairwise-product transformations. They are not global nonexistence results.

- **W. G. Spohn, “On the Integral Cuboid,” American Mathematical Monthly 79 (1972), 57–59.** [Journal issue](https://www.tandfonline.com/toc/uamm20/79/1). Excludes perfection for the classical Eulerian family of rational cuboids. The result is family-specific.
- **W. G. Spohn, “On the Derived Cuboid,” Canadian Mathematical Bulletin 17(4) (1974), 575–577**, [DOI](https://doi.org/10.4153/CMB-1974-102-6). Studies the derived triple obtained by replacing ((x,y,z)) by pairwise products ((yz,zx,xy)), followed by reduction. The argument leaves an exceptional generator-divisibility possibility involving 705180.
- **E. Z. Chein, “On the Derived Cuboid of an Eulerian Triple,” Canadian Mathematical Bulletin 20(4) (1977), 509–510**, [DOI](https://doi.org/10.4153/CMB-1977-076-8). Closes the exceptional case for the derived Eulerian triple and proves that this derived family is not perfect.
- **Jean Lagrange, “Sur le dérivé du cuboïde eulérien,” Canadian Mathematical Bulletin 22(2) (1979), 239–241**, [DOI](https://doi.org/10.4153/CMB-1979-031-7). Gives a further treatment of the derived Eulerian family and a more general formulation. The paper explicitly notes that Spohn's 1974 proof was incomplete in its exceptional case.
- **Jean Lagrange, “Sur le cuboïde entier,” Séminaire Delange–Pisot–Poitou 17 (1975–76), Exposé G1, 5 pp.** [Numdam record and scan](https://www.numdam.org/item/SDPP_1975-1976__17_2_A8_0/). An early systematic treatment with numerical and parametric tables for the full system and the three natural relaxed systems.
- **John Leech, “A Remark on Rational Cuboids,” Canadian Mathematical Bulletin 24(3) (1981), 377–378**, [DOI](https://doi.org/10.4153/CMB-1981-058-1). Short historical and derived-cuboid note; its reference chain includes Chein, Lagrange, Saunderson, and Spohn.

**Research consequence.** The operation ((x,y,z)mapsto(yz,zx,xy)) is a classical, literature-saturated transformation, not a new observation. What may be new in the present project is the *arithmetic refinement* obtained by transporting primitive gcd atoms, congruent-number square classes, and Kummer conditions through related but not identical constructions. Any novelty statement must be attached to those exact refined identities, not to the derived-cuboid operation itself.

### 1.2 Historical tables and computational data

- **John Leech, “Five Tables Relating to Rational Cuboids,” Mathematics of Computation 32(142) (1978), 657–659.** Historical rational-cuboid tables; consult alongside Leech's 1977 survey and its erratum.
- **W. G. Spohn, “Table of Integral Cuboids and Their Generators,” Mathematics of Computation 33(145) (1979), 428–429.** Historical Euler-brick/cuboid data and generator conventions.
- **Randall L. Rathbun and Torbjörn Granlund, “The Integer Cuboid Table, with Body, Edge, and Face Type of Solutions,” Mathematics of Computation 62(205) (1994), 441–442.**
- **Randall L. Rathbun and Torbjörn Granlund, “The Classical Rational Cuboid Table of Maurice Kraitchik,” Mathematics of Computation 62(205) (1994), 442–443.**
- **Randall L. Rathbun, “The Rational Cuboid Table of Maurice Kraitchik,” arXiv:math/0111229.** This is a data and historical-table source, separate from Rathbun's later integer-cuboid search.
- **L. Lal and W. J. Blundon, “Solutions of the Diophantine Equations (x^2+y^2=l^2, y^2+z^2=m^2, z^2+x^2=n^2),” Mathematics of Computation 20 (1966), 144–147.** A foundational Euler-brick table cited by Spohn and Lagrange.

The table papers are not all independent mathematical results. Their main value is data provenance, parameter normalization, search replication, and reconciliation of historical enumerations.

## 2. Newly recovered rational-cuboid parameterization literature

- **W. J. A. Colman, “Some Observations on the Classical Cuboid and Its Parametric Solutions,” Fibonacci Quarterly 26(4) (1988), 338–343.** [PDF](https://www.fq.math.ca/Scanned/26-4/colman.pdf). Develops increasingly complicated two-parameter solutions through quartic conditions and iteration. Colman explicitly warns that generated formulas need not be independent; a special parameter choice recovers Saunderson's solution. This is important prior art for comparing the repository's product-only normal form with iterated classical parametrizations.
- **Florian Luca, “Perfect Cuboids and Perfect Square Triangles,” Mathematics Magazine 73(5) (2000), 400–401**, [DOI](https://doi.org/10.1080/0025570X.2000.11996886). Gives an equivalence with a perfect-square-triangle problem over the rationals. This should be translated explicitly into the current (x,y,z), (m,S,Q,R) and derived-triangle variables before being treated as independent.
- **B. E. Peterson and J. H. Jordan, “Integer Hexahedra Equivalent to Perfect Boxes,” American Mathematical Monthly 102(1) (1995), 41–45.** A geometric/Diophantine reformulation. The exact correspondence and hypotheses need primary-text inspection before use.
- **Allan MacLeod, “On Two of John Leech's Unsolved Problems Concerning Rational Cuboids,” Glasnik Matematički 50(70) (2015), 269–277**, [DOI](https://doi.org/10.3336/gm.50.2.02). Studies square-difference problems attached to rational cuboids. One is always solvable; extensive computation found no example for the other. This is an adjacent problem, not a direct proof about the space diagonal.
- **W. J. A. Colman, “A Perfect Cuboid in Gaussian Integers,” Fibonacci Quarterly 32(3) (1994), 266–268.** [PDF](https://www.fq.math.ca/Scanned/32-3/colman.pdf). Constructs a Gaussian-integer version. It is not a positive rational/integer perfect cuboid; it is useful for understanding which factorization obstructions change over (mathbb Z[i]).
- **W. J. A. Colman, “On Certain Semiperfect Cuboids,” Fibonacci Quarterly 26(1) (1988), 54–57.** Nearby relaxed problem, not the full system.

## 3. The full box surface and its modular parametrization

- **Eberhard Freitag and Riccardo Salvati Manni, “Parametrization of the Box Variety by Theta Functions,” Michigan Mathematical Journal 65(4) (2016), 675–691; arXiv:1303.6495.** [arXiv](https://arxiv.org/abs/1303.6495), [author manuscript](https://www.mathi.uni-heidelberg.de/~freitag/preprints/box.pdf). This is a major addition to the full-surface side of the bibliography. The projective box variety is defined by the three face Pythagorean equations and the space-diagonal equation. The authors give a theta-function parametrization and identify the complexified surface with a modular quotient; the parametrization is defined over the Gaussian field. This is directly about the full seven-coordinate cuboid surface, unlike the product-type Kummer surfaces in semi-perfect variants.
- **Michael Stoll and Damiano Testa, “Curves on the Surface of Cuboids,” Mathematics of Computation (2026), DOI 10.1090/mcom/4238.** [Warwick repository](https://wrap.warwick.ac.uk/id/eprint/48790/). Read this together with Freitag–Salvati Manni: one supplies modular uniformization/parametrization, the other detailed Picard/Galois and low-degree curve geometry.
- **Ronald van Luijk, “On Perfect Cuboids,” undergraduate/doctoraal thesis (2000).** [Author's thesis page](https://pub.math.leidenuniv.nl/~luijkrmvan/). Top–Yui report that the full cuboid surface is of general type. The thesis remains a priority for direct reading, especially to identify exactly which surface model, desingularization, and canonical-bundle calculation are used.
- **Robin Hartshorne and Ronald van Luijk, “Non-Euclidean Pythagorean Triples, a Problem of Euler, and Rational Points on K3 Surfaces,” The Mathematical Intelligencer 30(4) (2008); arXiv:math/0606700.** [arXiv](https://arxiv.org/abs/math/0606700). This is an adjacent K3 reformulation of Euler's problem about three integers whose pairwise square differences are squares. It is not the full box surface, but it is especially relevant to difference-of-squares and product-only coordinates.
- **Frits Beukers and Bert van Geemen, “Rational Cuboids” (1995), unpublished Utrecht preprint.** Still a lead cited by Top–Yui, not a peer-reviewed/publicly inspected source. Seek the manuscript through the authors or thesis citation chain.

**Important model distinction.** The full box surface, its theta/modular presentation, the singular K3/Kummer surfaces arising after relaxing one diagonal condition, and the product-only K3 double cover used in this repository are different birational models with different rational-point questions. Maps between them must be written down; conclusions cannot be transferred by name alone.

## 4. Newly catalogued arithmetic-geometry method sources

Top–Yui's bibliography supplies a useful curated set of tools. The following are not direct cuboid results, but are plausible method sources for the project's elliptic, K3, genus-three, and Vojta/abc branches.

### 4.1 Generalized Fermat and higher-genus curves

- **Frits Beukers, “The Diophantine Equation (Ax^p+By^q=Cz^r),” Duke Mathematical Journal 91(1) (1998), 61–88.**
- **Henri Darmon and Andrew Granville, “On the Equations (z^m=F(x,y)) and (Ax^p+By^q=Cz^r),” Bulletin of the London Mathematical Society 27(6) (1995), 513–543.**
- **Nils Bruin, “The Diophantine Equations (x^2pm y^4=pm z^6) and (x^2+y^8=z^3),” Compositio Mathematica 118(3) (1999), 305–321.**

These become relevant only after a valid reduction to a fixed-exponent superelliptic/generalized-Fermat equation with the required coprimality. They do not convert a variable-parameter family into a finite list by themselves.

### 4.2 K3 surfaces, Kummer surfaces, and elliptic surfaces

- **Masato Kuwata and Li Wang, “Topology of Rational Points on Isotrivial Elliptic Surfaces,” International Mathematics Research Notices 1993(4) (1993), 113–123.** Kummer and elliptic-surface rational-point topology.
- **JongHae Keum and Shigeyuki Kondō, “The Automorphism Groups of Kummer Surfaces Associated with the Product of Two Elliptic Curves,” Transactions of the AMS 353(4) (2001), 1469–1487.**
- **Tetsuji Shioda and Hiroshi Inose, “On Singular K3 Surfaces,” in *Complex Analysis and Algebraic Geometry* (1977), 119–136.**
- **Tetsuji Shioda, “On the Mordell–Weil Lattices,” Commentarii Mathematici Universitatis Sancti Pauli 39(2) (1990), 211–240.**
- **Keiji Oguiso and Tetsuji Shioda, “The Mordell–Weil Lattice of a Rational Elliptic Surface,” Commentarii Mathematici Universitatis Sancti Pauli 40(1) (1991), 83–99.**
- **E. B. Vinberg, “The Two Most Algebraic K3 Surfaces,” Mathematische Annalen 265 (1983), 1–21.**
- **David R. Morrison, “On K3 Surfaces with Large Picard Number,” Inventiones Mathematicae 75 (1984), 105–121.**
- **R. G. E. Pinch and H. P. F. Swinnerton-Dyer, “Arithmetic of Diagonal Quartic Surfaces, I,” in *L-functions and Arithmetic* (1991), 317–338.**
- **Scott Ahlgren, Ken Ono, and David Penniston, “Zeta Functions of an Infinite Family of K3 Surfaces,” American Journal of Mathematics 124(2) (2002), 353–368.**

The immediate project use is not to cite these as cuboid theorems. It is to import exact methods for computing Picard lattices, Mordell–Weil heights, automorphism actions, Kummer quotients, and zeta functions, then check whether the hypotheses match the surface actually under study.

### 4.3 Classical elliptic-curve and Chabauty tools

Top–Yui also cites Chabauty, Coleman, Faltings, Gross–Zagier, Kolyvagin, Tunnell, Waldspurger, Shimura, and Coates–Wiles. These remain useful background for rank certification and rational-point computations. The project already uses the corresponding modern methods in the Peschmann/Cipollini fixed-fiber work and the genus-three/Chabauty investigations. The exact theorem hypotheses—analytic rank, semistability, modular-symbol normalization, Manin constant, Jacobian rank versus genus—must remain explicit.

## 5. Historical and reference-chain corrections

1. **Derived cuboid is a classical term and operation.** Leech, Spohn, Chein, and Lagrange make it clear that pairwise-product transformations have a long history. Novelty must lie in new gcd/valuation/Kummer structure, not the transformation itself.
2. **Spohn's 1974 exception was resolved for the Eulerian derived family.** Chein (1977) and Lagrange (1979) should be cited alongside Spohn. A research note that cites Spohn alone as a final exclusion is incomplete.
3. **Saunderson is the historically attributed first rational-cuboid parametrization.** Tou (2025) explicitly distinguishes Saunderson's 1740 work from the later Euler-associated formula.
4. **Semi-perfect is not perfect.** Top–Yui §§7–8 describe two relaxed problems, each with infinite families and K3/Kummer methods. These results cannot be silently promoted to the full problem.
5. **Gaussian-integer examples are not rational-positive examples.** Colman's 1994 construction is an extension-ring result and may illuminate factorization, but it does not settle the integer problem.
6. **Luca's perfect-square-triangle equivalence deserves a direct algebraic crosswalk.** It may expose a concise translation of the product-only identities, but the equivalence itself is prior art.

## 6. Concrete crosswalk tasks opened by this pass

1. **Derived transformation versus product-only coordinates.** Write the exact rational map from ((x,y,z)) to ((yz,zx,xy)), account for common-factor removal, and compare its primitive gcd atoms with (u,v,e,q_A,q_B,q_C). Determine whether the new (K_0) identity is invariant, covariant, or specific to the three derived right triangles.
2. **Luca perfect-square triangle.** Translate both directions of Luca's equivalence into the (m,S,Q,R,kappa) notation and the physical ((A,B,C,E,F,G,D)) variables. Check whether the square-triangle condition is already implied by, or genuinely strengthens, the product-only normal form.
3. **Colman iterative parametrizations.** Reconstruct the elliptic/quartic iteration and identify the map on parameter space. Compare its exceptional and degenerate loci with Peschmann's master tuple and the E1 condition.
4. **Gaussian-integer versus rational obstruction.** Recompute Colman's example over (mathbb Z[i]), identify exactly which real-positivity and prime-factorization steps fail, and compare with the Gaussian norm conditions already in the E1 literature.
5. **Theta surface versus Stoll–Testa Picard lattice.** Identify the explicit quotient map and Galois action in Freitag–Salvati Manni's model. Compare its boundary and exceptional curves with the six split lines and rational line-pencil curves in the product-only K3 audit.
6. **Van Luijk thesis recovery.** Obtain the thesis and verify the general-type statement and its model independently. Track the relation to Stoll–Testa's minimal desingularization.
7. **Table replication.** Import Leech, Spohn, Rathbun–Granlund, and Rathbun datasets with provenance and reproduce the first entries by independent code. Avoid treating a table as a proof of completeness unless its enumeration argument is available.

## 7. Registry additions and evidence labels

This pass added 34 net source records to the existing database, after removing two duplicate alias entries; the registry now has 87 distinct records. New entries cover:
- Spohn, Chein, Lagrange, and Leech's derived-cuboid chain;
- classical cuboid tables and generator records;
- Colman's parameterization and Gaussian-integer papers;
- Luca's square-triangle equivalence and Peterson–Jordan's hexahedron reformulation;
- MacLeod's two related rational-cuboid problems;
- Freitag–Salvati Manni's modular theta parametrization and Hartshorne–van Luijk's adjacent K3 problem;
- generalized-Fermat, Chabauty, Kummer, elliptic-surface, and K3-lattice method references.

A few bibliographic records remain leads rather than fully verified theorem sources (notably Beukers–van Geemen and the exact text of van Luijk's thesis). Several database items are methods/background rather than direct cuboid papers. Their type and status fields say so.

## 8. Primary sources inspected in this pass

- Top–Yui, [full MSRI survey PDF](https://library2.msri.org/books/Book44/files/19yui.pdf), especially §6 and §§7–8 and its full reference list.
- Spohn, [1974 derived-cuboid paper](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F3C252A85B1A99C8998E7B6981183BF1/S0008439500069939a.pdf/on_the_derived_cuboid.pdf).
- Chein, [1977 derived Eulerian triple paper](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D2F05B7647E7D5E5025C37488FAE6928/S0008439500066959a.pdf/div-class-title-on-the-derived-cuboid-of-an-eulerian-triple-div.pdf).
- Lagrange, [1979 derived Eulerian cuboid paper](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/16E7BE7CFA19DE351416DF4814A46535/S0008439500057209a.pdf/sur-le-derive-du-cuboide-eulerien.pdf), and [1975–76 systematic note](https://www.numdam.org/item/SDPP_1975-1976__17_2_A8_0/).
- Colman, [1988 parameterization paper](https://www.fq.math.ca/Scanned/26-4/colman.pdf), and [1994 Gaussian-integer paper](https://www.fq.math.ca/Scanned/32-3/colman.pdf).
- Freitag–Salvati Manni, [arXiv:1303.6495](https://arxiv.org/abs/1303.6495).
- Hartshorne–van Luijk, [arXiv:math/0606700](https://arxiv.org/abs/math/0606700).
- MacLeod, [2015 article](https://doi.org/10.3336/gm.50.2.02).

This is a much deeper second pass through the classical and geometric citation chains, but not a mathematical proof or a claim that every old recreational, computational, and number-theoretic mention has been found. The next high-value pass is to mine the complete reference lists of Stoll–Testa, Leech, and the 2025 Tou article, and then read the newly identified primary papers against the current claims ledger.


## Additional public research leads captured

- The public [AMRAL Perfect Cuboid × PITC catalogue](https://amral.evemisslab.com/en/research-packages/perfect-cuboid-pitc/) indexes R01–R53 and related packages. Its own descriptions flag numerous Lean candidates as uncompiled or not kernel-passed, and report duplicated package files. It is a useful certificate/archive index, not a verified global proof.
- A public Zenodo/Hexagon item attributed to Jonathan Reed claims a nonexistence proof. It is now recorded as an **unverified claimed proof**, not accepted as a theorem. In particular, numerical rank indications or nonzero residues do not by themselves certify Mordell–Weil rank zero. Any future audit must inspect the exact Lean axiom boundary and proof dependencies.


## 2026-12-10: literature method synthesis

See LITERATURE_SYNTHESIS_MASTER_TUPLE_DESCENT_SYMMETRY_2026-12-10.md. This note reads primary papers and records exact methods and boundaries rather than adding another bibliography list. Highest-priority bridges: (i) Peschmann 2-descent divisor valuations versus the six physical gcd atoms, (ii) S3-equivariant M-22 decoder, and (iii) E1 Gaussian blocker versus the M-25 N_i prime partition.
