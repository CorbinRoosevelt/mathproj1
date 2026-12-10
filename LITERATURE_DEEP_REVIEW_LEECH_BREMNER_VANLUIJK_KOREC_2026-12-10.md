# Deep review: Leech (1977/1978), Bremner (1988), van Luijk (2000), and Korec (1983/1984)

**Date:** 2026-12-10  
**Branch:** `research/internet-update-2026-12-09`  
**Purpose:** Close the high-priority literature leads left open by the expanded keyword sweep, and test their relevance to the repository's M-75–M-81 claims.

## Access and review-status statement

- **van Luijk (2000):** Full 2000 undergraduate thesis, *On Perfect Cuboids*, was obtained in a public full-text copy and the relevant literature review, perfect-cuboid surface, Kodaira-dimension, and K3/Néron–Severi chapters were read.
- **Bremner (1988):** Full primary journal PDF was obtained from Project Euclid and read through its construction of the quartic surface, birational maps, symmetry, line/conic classification, elliptic pencils/Jacobians, and parametrized curves.
- **Korec (1983):** Full primary volume scan, pp. 73–86, was obtained from Göttingen Digitalisierungszentrum and read. The exact program result and its hypotheses were checked against the original text.
- **Korec (1984):** The original bibliographic record and pages (Acta Math. Univ. Comen. XLIV–XLV (1984), 39–48) were verified, but I did not obtain a readable copy of that sequel. Its reported content was reviewed through van Luijk's full thesis (2000), which gives a detailed account and flags a formula error. Treat the 1984 paper as a secondary-text audit, not as a direct primary-text reading.
- **Leech (1977):** The original Monthly paper's bibliographic record and erratum were verified, but the full 1977 article PDF was not accessible in this pass. Its detailed cuboid parameterization and claims were examined through van Luijk's full thesis literature review and Leech's own 1981 note. The erratum was read in the available scan/search text. Do not describe the 1977 article itself as fully read.

## 1. John Leech (1977), “The Rational Cuboid Revisited,” and 1978 erratum

**Bibliography:** *American Mathematical Monthly* 84(7) (1977), 518–533, DOI 10.1080/00029890.1977.11994405. Erratum: *American Mathematical Monthly* 85 (1978), 472.

### What the work contributes

Leech's article is a systematic classical account of rational/body, face, and edge cuboids and their parameterizations, rather than a proof of the full perfect-cuboid conjecture. The full article was not accessible here; the following detailed mathematical points are those explicitly recorded in van Luijk's 2000 literature review and corroborated where possible by Leech's 1981 note.

For a body/rational cuboid, Leech uses primitive Euclid pairs ((a_i,b_i)), (gcd(a_i,b_i)=1), to write each right triangle in the form
[
x_i:x_{i+1}:y_{i+2}=a_i^2-b_i^2:2a_ib_i:a_i^2+b_i^2.
]
After consistent edge ordering and parity normalization, the third triangle can be described using (alpha=(a_3+b_3)/2), (eta=(a_3-b_3)/2), and the six generator parameters satisfy a single multiplicative relation of the form
[
rac{a_1^2-b_1^2}{2a_1b_1}
rac{a_2^2-b_2^2}{2a_2b_2}
=
rac{alpha^2-eta^2}{2alphaeta}.
]
This is a parameter-space relation for Euler bricks (three face diagonals integral); it does not impose that the body diagonal is square.

The thesis records Leech's observation that (a_i/b_i=2) cannot occur in the relevant equation, giving the exclusion of rational cuboids with two edges in ratio (3:4). Leech also tabulated bounded parameter solutions and treated derived cuboids. He gave a short proof that neither the Euler/Saunderson family nor its derived family can be perfect. These are restricted-family results, not global nonexistence.

Leech's 1981 note makes the Euler/derived-family obstruction especially transparent: it reduces the two cases to the impossibility of simultaneous integer solutions of (m^2+n^2=p^2) and (m^2+5n^2=q^2). It states the derived-cuboid construction explicitly: replace the three edges by pairwise products (x_2x_3,x_3x_1,x_1x_2), then remove common factors. This is a family transformation, not the full primitive master-tuple classification.

### Erratum

The 1978 correction identifies:
- p. 523: (550,576) should read (520,576);
- p. 524: ((x_2x_3)^3) should read ((x_2x_3)^2);
- p. 530: (alpha+b) should read (alpha+eta).

The first correction is a numerical/table correction; the latter two are typographical/formula corrections. The 1981 note and the erratum do not suggest that the broad classification/parameterization framework is invalid, but exact numerical data and powers must be taken from the corrected version.

### Relevance to M-families

- Prior art for Euclid-pair parameterization of the three face triangles, derived-cuboid pairwise-product transformation, parity normalization, and the (3:4) ratio exclusion.
- This is a classical predecessor of the broad Euler-brick parameter framework, but it is not the later complete primitive master-tuple theorem.
- No physical six pairwise-gcd atoms, K4 atom support matrix, M-22 six-observation decoder, E1 signed Gaussian channels, or physical atom-to-Kummer edge map is identified in the material reviewed.
- M-75/M-77 must not present Euclid-pair parameterization, opposite-parity normalization, or derived-cuboid pairwise products as novel.

## 2. Andrew Bremner (1988), “The Rational Cuboid and a Quartic Surface”

**Bibliography:** *Rocky Mountain Journal of Mathematics* 18(1) (1988), 105–122 (the PDF's opening pages and some bibliographic records list 105–121), DOI 10.1216/RMJ-1988-18-1-105. Full primary PDF read.

### The exact object studied

Bremner begins with the **rational cuboid/Euler-brick** system
[
X^2+Y^2=R^2,quad Y^2+Z^2=S^2,quad Z^2+X^2=T^2,
]
which is the intersection (V) of three quadrics in (mathbb P^5). This does not impose (X^2+Y^2+Z^2) square. The article explicitly says the perfect-cuboid condition is the further equation (X^2+Y^2+Z^2=square).

He gives a birational correspondence between (V) and a quartic surface (Wsubsetmathbb P^3):
[
(x^2-y^2)(z^2-t^2)=2yz(x^2-t^2).
]
The map in one direction is
[
(x,y,z,t)=((Z+S)(Z+T),,X(Z+S),,(X+R)(Z+T),,Y(Z+T)),
]
with an explicit rational inverse in the paper. The quartic (W) has four isolated double points. The paper enumerates 22 lines (14 over (mathbb Q), 8 over (mathbb Q(sqrt2))), studies conics and genus-zero curves, and constructs several pencils of elliptic curves (labelled (E_1,ldots,E_{10}) in the detailed treatment). It derives the Jacobian of an intersection of two quadrics using the determinant quartic (det(lambda Q_1+MQ_2)=N^2), and gives explicit birational maps for examples.

Bremner proves, up to conjugacy and symmetry, that there are precisely four parametrizable plane cubics on (W), and gives explicit rational curves of degree four and higher that generate further Euler-brick parameterizations. The symmetries include a group of order 64 on (W); the induced transformation on (V) includes the classical derived-point involution
[
(X,Y,Z,R,S,T)mapsto(YZ,ZX,XY,RZ,SX,TY).
]
This is the geometric formulation of the pairwise-product derived-cuboid operation.

### What it does not prove

The quartic surface (W) is a birational model of the **three-face-diagonal rational-cuboid variety**, not the full seven-distance perfect-cuboid surface. Its elliptic pencils and rational curves produce Euler bricks. They do not by themselves impose the fourth/body-diagonal square condition, and the article is not a nonexistence proof for perfect cuboids.

### Relevance to M-families

- Strong prior art for algebraic-geometric treatment of the Euler-brick variety, birational quartic models, elliptic pencils/Jacobians, symmetry groups, and the derived-pairwise-product involution.
- This is important context for any claimed novelty involving elliptic pencils on the three-face surface or the derived-cuboid symmetry.
- It is a **different surface** from van Luijk's full perfect-cuboid box surface (Upsilon), and from the Cipollini master-tuple genus-five curve and Peschmann torsion-translation cover.
- No atom/gcd valuation support or master/E1/torsion/Kummer local map is developed.

## 3. Ronald van Luijk (2000), “On Perfect Cuboids”

**Bibliography:** Doctoraalscriptie, Universiteit Utrecht, June 2000, supervisors F. Beukers and B. Moonen. Full thesis copy obtained; relevant sections read.

### The full perfect-cuboid surface

Van Luijk defines a projective surface (Upsilonsubsetmathbb P^6) whose rational points with nonzero edge coordinates correspond to perfect cuboids. He studies its automorphisms and its singularities. Over (mathbb Q), the surface has exactly 48 singular points, all ordinary double points; their stabilizers in the displayed symmetry group have order 16. Blowing them up gives a nonsingular model.

The thesis proves that (Upsilon) is of general type. More precisely, the canonical sheaf of the resolution is the pullback of (mathcal O_{mathbb P^6}(1)), (K^2=16), and the topological Euler characteristic is 80. The general-type result is an unconditional geometric theorem. The further inference that rational points should not be Zariski dense invokes Lang-type conjectures; general type alone does not prove that there are no rational points.

The thesis identifies low-genus curves on (Upsilon) associated with trivial/degenerate cuboids. It records three families/orbits: 24 rational conics defined over (mathbb Q), 8 rational conics over (mathbb Q(i)), and 60 elliptic curves over (mathbb Q(i)), (mathbb Q(sqrt2)), or (mathbb Q(sqrt2,i)). The elliptic curves in those nontrivial fields do not supply (mathbb Q)-rational points. Van Luijk also constructs infinitely many cuboids that are perfect over (mathbb Q(sqrt2,sqrt3)); this is a number-field result, not a rational perfect cuboid.

### A different K3 surface

Van Luijk then takes a quotient by an involution changing the sign of a face-diagonal coordinate and studies a K3 surface (V) associated with face cuboids. Its smooth model has Néron–Severi rank 20 over (mathbb C), with generators described through exceptional curves and conics. This K3/elliptic-fibration calculation belongs to the quotient/face-cuboid geometry; it should not be conflated with the full perfect-cuboid surface (Upsilon), which is of general type.

The thesis's K3 fibration has an elliptic generic fibre with torsion sections and an explicit Mordell–Weil analysis. It is genuine prior art for the surface/elliptic-fibration layer, but it is not a Kummer-T local image computation attached to the repository's physical gcd atoms.

### Relevance to M-families

- M-81's broad surface/general-type/automorphism/K3/Néron–Severi context is prior art, not new. The global surface geometry was studied in detail in 2000, long before Stoll–Testa and Horie–Yamauchi.
- The full surface and its face-cuboid K3 quotient are two distinct geometric objects. The thesis's K3 rank-20 result must not be assigned to (Upsilon) itself.
- No physical six-atom support map, E1 Gaussian gcd orientation, or atom-indexed Kummer character is established.
- Van Luijk's number-field perfect cuboids also predate Bremner's 2018 construction; Bremner's theorem is a later broad construction over number fields, not the first existence result over an extension field.

## 4. Ivan Korec (1983) and the 1984 sequel

### Korec (1983), “Nonexistence of a Small Perfect Rational Cuboid”

**Bibliography:** *Acta Mathematica Universitatis Comenianae* XLII–XLIII (1983), 73–86. Full primary scan read.

For a putative perfect cuboid with least edge (x), Korec introduces positive integers (a,b,c) by expressing the other edges and the third face diagonal as
[
y=	frac12(x^2/a-a),quad z=	frac12(x^2/b-b),quad
sqrt{y^2+z^2}=	frac12(x^2/c-c).
]
After ordering, (c<a,b) and (b<a). Eliminating (x) yields auxiliary integers (d,v) satisfying
[
d^2=(a^2+b^2)(a^2-c^2)(b^2-c^2),
]
[
v^2=abc(abc-d)(a^2+b^2-c^2).
]
The system is weighted homogeneous under
[
(a,b,c,d,v)mapsto(ka,kb,kc,k^3d,k^4v),
]
so Korec normalizes (gcd(a,b,c)=1). He derives
[
a<rac{bc}{sqrt{b^2-c^2}},qquad b<csqrt2,qquad
x>(sqrt2+sqrt3)c.
]
The key method is not simply a search over edges: it derives strong modular restrictions on (a) for fixed (b,c), using valuations (operatorname{ord}_p), especially for primes (pequiv3mod4), and combines congruences into a progressively refined modulus. For example, if (pequiv3mod4) and (pmid c) with (p^2
mid c), the theorem gives (aequivpm cpmod{p^3}); at (p=2), a corresponding case gives (aequivpm cpmod8). The paper also proves additional valuation-pattern exclusions and a quadratic-residue selector involving the two signs (abc(abcpm d_1)(a^2+b^2-c^2)).

The actual CDC 3300 computation is reported to exclude every (cle3200) in three hours. The resulting theorem is: **no perfect rational cuboid has least edge (le10,000)**. This is a bounded computational theorem, not global nonexistence. The original paper states that its program's possible survivors would have been printed for further consideration; none occurred.

### Korec (1984), “Nonexistence of a Small Perfect Rational Cuboid. II”

**Bibliography:** *Acta Mathematica Universitatis Comenianae* XLIV–XLV (1984), 39–48. Full primary text not obtained in this pass; the following is based on van Luijk's detailed review in his thesis.

Van Luijk reports that the sequel uses the same parameterization and the (c>3200) result to extend the computational lower bound to least edge (>10^6). For each candidate least edge (xle10^6), it generates possible (c,b), computes the corresponding (a), and tests whether (a) is an integer divisor of (x). Several factorization-pattern exclusions and valuation relations are used to accelerate the search.

**Critical caveat:** van Luijk explicitly identifies a mistake in the 1984 paper's formula expressing (a) in terms of (x,b,c), and says that it is impossible from the paper to check whether the same mistake was present in the computer program. Therefore the advertised (10^6) bound is not safe to cite as an unqualified certified result without locating the program or independently recomputing the argument. Keep it labelled as a published claimed computation with a known formula error and unresolved program impact.

### Why this matters for the repository

- Korec's 1983 paper is direct prior art for p-adic valuation casework, prime (3mod4) valuation constraints, congruence lifting such as (aequivpm cpmod{p^3}), squareclass/sign alternatives, and using a finite family of local congruences to exclude parameter triples.
- It is not the same as the repository's six physical gcd atoms. Korec's (a,b,c,d,v) are auxiliary variables derived from the least-edge setup; the paper does not identify the six physical pairwise-gcd atoms, their K4 incidence structure, or the master/E1/Kummer allocation.
- The overlap is nevertheless strong enough that M-76 and M-75 must not claim p-adic valuation methods or generic signed squareclass selection as new. Any novelty must be in the exact physical-atom coordinate map and the specified torsion/Kummer branch refinement.
- The 1984 sequel's million-edge bound must carry the formula-error caveat.

## 5. Consolidated novelty consequences

| Repository family | New prior art found here | Updated boundary |
|---|---|---|
| M-75 | Leech's primitive Euclid-pair framework and derived-cuboid products; Korec's p-adic valuations; Plick/Roberts/Korec local divisibility and diagonal support | Keep only the six-physical-atom localization and exact master/E1 pullback as candidate new content. |
| M-76 | Korec 1983 gives detailed (p)-adic valuation constraints and congruence lifting in auxiliary perfect-cuboid parameters; van Luijk records elliptic/Mordell–Weil structure in a face-cuboid K3 quotient | Generic p-adic methods and broad elliptic surface connections are prior art; candidate novelty is the atom-indexed torsion-T branch translation. |
| M-77 | Leech's Euclid parameter equations and Bremner's birational quartic/Euler-brick geometry | Six-observation F2 decoding remains an application-specific linear algebra packaging; don't claim abstract parameter reconstruction as new. |
| M-78 | Bremner's elliptic pencils on the three-face Euler-brick variety; van Luijk's distinct perfect-cuboid surface and K3 quotient | No exact physical atom-to-Cipollini six-sum genus-five Kummer fingerprint found. Keep this as the strongest candidate connection, but make explicit the different underlying varieties. |
| M-79 | Leech/Bremner derived-cuboid and Euclid pair parameterization; Korec's valuation and signed-residue conditions | The E1 Gaussian ingredients remain prior art from Peschmann and Wongpradit–Sangwisut; only the physical atom-to-E1 orientation interface remains candidate new. |
| M-81 | van Luijk's 2000 full perfect-cuboid surface, 48 nodes, general type, automorphisms, low-genus curves, and face-cuboid K3 quotient | Global surface geometry is emphatically not new. A conditional arithmetic volume check is not a new atom/Picard bridge. |

## 6. Open access and review limitations

- The Leech 1977 original is still paywalled/inaccessible in the sources available here; the mathematical details above are from van Luijk's full thesis and Leech's accessible 1981 note. The 1978 erratum was checked.
- Korec 1984's full text remains to be obtained; the million-edge computation has a known formula error flagged by van Luijk. Do not cite it as fully verified.
- Bremner 1988 and van Luijk 2000 were read in full for the sections relevant to this comparison.
- The review does not replace an exhaustive MathSciNet/zbMATH or multilingual citation-priority search.

## Primary access links

- Leech 1977 DOI: https://doi.org/10.1080/00029890.1977.11994405
- Leech 1978 erratum, JSTOR DOI: https://doi.org/10.2307/2320066
- Leech 1981 note: https://doi.org/10.4153/CMB-1981-058-1
- Bremner 1988 DOI/PDF: https://doi.org/10.1216/RMJ-1988-18-1-105
- van Luijk 2000 thesis full-text record: https://www.researchgate.net/publication/2365677_On_Perfect_Cuboids
- Korec 1983 Göttingen scan: https://gdz.sub.uni-goettingen.de/download/pdf/PPN312901348_42-43/PPN312901348_42-43.pdf
- Korec 1984 bibliographic record in Korec 1992 references: https://dml.cz/handle/10338.dmlcz/132903?show=full
