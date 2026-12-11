# Gaussian Pythagorean-triple groups and prime-orientation literature crosswalk

**Date:** 2026-12-10  
**Scope:** literature directly relevant to the six primitive Gaussian/Pythagorean squares, their Gaussian-prime orientations, and the shared-side gluing problem.  
**Status:** primary-source literature synthesis. This note imports established algebraic structure; it does not prove a new global compatibility theorem or a perfect-cuboid obstruction.

## 1. Main result of the literature search

The direct prior art is substantially stronger than the elementary Euclid-formula reference alone. Two additional integer-coordinate papers are especially decisive: Busenhart–Halbeisen–Hungerbühler–Riesen (2021) give an explicit Gaussian-prime subset formula for primitive sums of two squares, and Yekutieli (2023) gives a fixed-hypotenuse orientation parametrization via the rational unit circle.

1. **Sexauer (1966), Kubota (1972), and Cross (1986)** establish the Gaussian/UFD parameterization and generation framework for Pythagorean triples. The 2012 paper below explicitly cites and uses these foundations.
2. **Zanardo–Zannier (1991)** place groups of primitive Pythagorean triples over number fields in the multiplicative norm-one group of the quadratic extension \(K(i)/K\), and describe the free part using units and prime ideals/class groups.
3. **Somboonkulavudi–Harnchoowong (2012)** prove unique factorization of primitive Pythagorean triples over \(\mathbb Z[i]\), identify a group of equivalence classes with \(\mathbb Q(i)^\times\), and relate two natural triple operations.
4. **Wongpradit–Sangwisut (2023)** prove that the specified group of primitive Gaussian Pythagorean triples is free abelian, with basis indexed by odd Gaussian-prime hypotenuse triples. They give an explicit factorization with pairwise independent signs and enumerate triples with a fixed odd Gaussian hypotenuse.
5. **Colman (1994)** constructs a “perfect cuboid in Gaussian integers,” but the exhibited object has zero space diagonal. It is not a positive rational/integer perfect cuboid and does not challenge the usual open problem.

The key conceptual import is that Gaussian prime orientations are genuine independent coordinates in the *individual-triangle* factorization theory. The papers do not impose the additional six-triangle shared-edge constraints present in M-50. Thus they explain what the local Gaussian orientation variables are, but do not supply the missing global gluing theorem.

## 2. The primitive integer triangle orientation lemma

Let \((x,y,h)\) be a primitive integer Pythagorean triple with \(h\) odd, and put
\[
\alpha=x+iy\in\mathbb Z[i],\qquad \alpha\bar\alpha=h^2.
\]
For every rational prime \(p\mid h\), necessarily \(p\equiv1\pmod4\), so
\[
p=\pi_p\bar\pi_p
\]
for nonassociate Gaussian primes. Since \(\gcd(x,y)=1\), no odd Gaussian prime divides both \(\alpha\) and \(\bar\alpha\). Therefore, if \(e=v_p(h)\), the factorization of \(\alpha\) contains exactly one of
\[
\pi_p^{2e}\quad\text{or}\quad\bar\pi_p^{2e},
\]
up to a Gaussian unit. Equivalently, each split rational prime dividing the primitive hypotenuse contributes one binary orientation choice. For an *unordered* positive pair of legs, global conjugation/complement identifies the two opposite orientation vectors, giving the familiar count (2^{k-1}) when (h) has (k) distinct prime factors. If the two legs are labeled (as they are in the cuboid's shared-side network), the complementary choice swaps the ordered legs and must not automatically be quotiented out; there are then (2^k) ordered choices.

This is the prime-by-prime orientation variable relevant to each normalized Gaussian integer in M-50. The exact count and parametrization are not new: Busenhart–Halbeisen–Hungerbühler–Riesen (2021, Theorem 4 and Proposition 5) and Yekutieli (2023, Theorem 19 and Corollary 20) make the orientation choices explicit for a single primitive integer representation. The proof is the standard UFD argument in \(\mathbb Z[i]\): \(\alpha\bar\alpha=h^2\), conjugation swaps \(\pi_p\) and \(\bar\pi_p\), and primitivity makes the two conjugate factors coprime away from the ramified prime \(1+i\), which cannot divide \(\alpha\) when \(h\) is odd and \(x,y\) have opposite parity.

**Important scope:** this is an individual-triangle statement. It does not say that the choices for two different triangles sharing a side are independent, nor that the q_B/q_C torsion characters \(\rho_2,\rho_3\) equal any one of these Gaussian orientation bits.

## 3. Wongpradit–Sangwisut (2023): fixed Gaussian hypotenuse and independent generators

Attawut Wongpradit and Ekkasit Sangwisut, “The group of primitive Pythagorean triples over Gaussian integers,” *Heliyon* 9(6) (2023), e16747, DOI 10.1016/j.heliyon.2023.e16747.  
Primary full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/

The paper fixes the parity convention in which the first and third Gaussian coordinates are odd and the second is even modulo \(1+i\). Its operation is
\[
[a,b,c]\otimes[d,e,f]=[ad-be,ae+bd,cf].
\]
This is complex multiplication of the first two coordinates:
\[
(ad-be)+i(ae+bd)=(a+ib)(d+ie),
\]
with hypotenuse multiplied. The authors prove the quotient set is an abelian group (Theorem 9), with inverse represented by \([a,-b,c]\), and prove (Theorem 12) that it is free abelian with basis given by primitive triples whose hypotenuse is an odd Gaussian prime. For a triple with hypotenuse
\[
c=p_1^{r_1}\cdots p_k^{r_k}
\]
in Gaussian-prime factorization, their formula expresses its class as the product of the \(r_j\)-th powers of the prime-hypotenuse generators; the signs are pairwise independent (Theorem 12). Their example \(c=5=(1+2i)(1-2i)\) gives eight distinct triples in their equivalence convention.

**What this contributes here:** the prime-hypotenuse generators give a canonical vocabulary for Gaussian-prime orientation data. The inverse operation is conjugation of the Gaussian leg \((a+ib)\mapsto(a-ib)\). The result confirms that fixed-hypotenuse Gaussian-triple classes have a free-abelian prime-generator description.

**What it does not contribute:** The theorem is about Gaussian-coordinate triples and its specified equivalence/parity convention. It is not a theorem that the six M-50 integer-coordinate triples can be chosen independently. Integer-coordinate triples form a more restrictive sublocus; the shared physical edges impose additional equations not present in the paper. Also, the paper explicitly leaves the even Gaussian-hypotenuse case open.

## 4. Somboonkulavudi–Harnchoowong (2012): UFD factorization and two group laws

Cheranoot Somboonkulavudi and Ajchara Harnchoowong, “Pythagorean Triples Over Gaussian Integers,” *International Journal of Algebra* 6(2) (2012), 55–64.  
Primary full text: https://www.m-hikari.com/ija/ija-2012/ija-1-4-2012/somboonIJA1-4-2012.pdf

The paper applies Kubota's UFD parameterization to \(\mathbb Z[i]\). Its Corollary 2.4 gives a primitive Gaussian triple in Euclid form, with the denominator/divisibility conditions at \(2\) retained. It uses \(\delta=1+i\) for Gaussian parity and proves that a primitive triple has exactly one even coordinate modulo \(\delta\) (Lemma 2.7); it also proves the special \(\delta\)-divisibility statement (Proposition 2.9).

The central factorization result is Proposition 2.16: a primitive triple factors uniquely, up to order and multiplication by triple-units, into irreducible triple factors corresponding to Gaussian prime factors of its first coordinate, together with the special ramified \(\delta\)-factor when applicable. The signs of the irreducible factors are constrained by primitivity; opposite choices can multiply to a nonprimitive scalar triple. The paper then defines equivalence under common \(\mathbb Q(i)^\times\)-scaling, proves the quotient is an abelian group, and identifies it with \(\mathbb Q(i)^\times\) by
\[
[a,b,c]\longmapsto\frac{b+c}{a}
\]
(Proposition 3.4). A second operation, the Eckert-type sum/difference law, is isomorphic to the first (Proposition 3.6).

**Connection to the current variables:** this provides a second, ratio-based coordinate on a primitive Gaussian triangle, in addition to the Gaussian leg \(a+ib\). It may be useful for converting conjugation/orientation questions into multiplicative factorization questions. The \(\delta=1+i\) analysis also warns that parity at the ramified prime must be kept separate from odd split-prime orientation.

## 5. Zanardo–Zannier (1991): the number-field generalization

P. Zanardo and U. Zannier, “The Group of Pythagorean Triples in Number Fields,” *Annali di Matematica Pura ed Applicata* (IV) 159 (1991), 81–88, DOI 10.1007/BF01766294.  
Primary PDF: https://link.springer.com/content/pdf/10.1007/BF01766294.pdf

For a number field \(K\) with \(i\notin K\), ring of integers \(R\), and \(S\) the ring of integers of \(K(i)\), they identify equivalence classes of primitive triples with
\[
\{z\in K(i)^\times:N_{K(i)/K}(z)=1\}.
\]
They then describe the group using units of \(S\), prime ideals, and the ideal class group. In the UFD case, the free part admits prime-element generators (Proposition 4). They also show that the torsion subgroup can be larger than the four Gaussian units in general, while it is exactly \(\{1,-1,i,-i\}\) when \(S=R[i]\) (Propositions 5–6).

**Relevance:** this is the right general framework if a future compatibility argument needs to move from \(\mathbb Q(i)\) to a number field or a local/global extension. It also separates two kinds of data: unit/torsion information and prime-ideal/free-part information. That separation is structurally analogous to the repository's distinction between torsion signs and Gaussian prime orientations, but no canonical identification with \(\rho_2,\rho_3\) is established.

## 6. Colman (1994): Gaussian cuboid terminology must be handled carefully

W. J. A. Colman, “A Perfect Cuboid in Gaussian Integers,” *The Fibonacci Quarterly* 32(3) (1994), 266–268, DOI 10.1080/00150517.1994.12429225.  
Primary scan: https://www.fq.math.ca/Scanned/32-3/colman.pdf

Colman constructs a parameterized cuboid system and specializes to
\[
x=4,\quad y=3,\quad z=5i,
\]
with face-diagonal values \(5,3i,4i\) and space-diagonal square \(x^2+y^2+z^2=0\). Thus the space diagonal is zero. This is a valid nonzero-edge Gaussian-integer solution under the paper's stated convention, but it is degenerate in the space-diagonal coordinate and is not a positive-real perfect cuboid. The paper itself asks whether a solution with all seven quantities nonzero is possible. It must not be cited as an example or counterexample to the ordinary perfect-cuboid problem.

## 7. Exact interface with M-50/M-51/M-52

M-50 supplies six primitive integer right triangles:
\[
(A,B,E),\ (A,C,F),\ (B,C,G),\ (G,A,D),\ (F,B,D),\ (E,C,D),
\]
after dividing each by its corresponding physical gcd atom. Each normalized Gaussian leg
\[
\alpha_t=x_t+i y_t
\]
therefore has its own split-prime orientation map
\[
\epsilon_t(p)\in\{+1,-1\},\qquad p=\pi_p\bar\pi_p,
\]
for every rational split prime dividing that normalized triangle's hypotenuse.

The literature suggests the right refinement of the open compatibility question:

- **Within one triangle:** the orientation vector is encoded by the Gaussian-prime factorization of its primitive Gaussian leg; conjugation reverses all selected prime orientations.
- **Across the six triangles:** shared physical legs and the common space diagonal impose cross-triangle equations. None of the papers above proves the required six-object compatibility.
- **At q_B/q_C:** \(\rho_2,\rho_3\) are residue-character data attached to the master/torsion formulas. They should be compared with the orientation vectors only after an explicit map is derived; the literature does not identify them.
- **At the ramified prime 2:** the \(\delta=1+i\) parity constraints from the Gaussian-triple literature must be separated from the odd split-prime orientation variables. This is a likely source of extra integral compatibility absent from the 13-adic odd-prime countermodel.
- **For E1:** the exponent-one blocker concerns rational prime valuations of the master norm. The Gaussian triple group structure gives a language for the Gaussian prime factors, but it does not prove the E1 blocker or its universal conjecture.

## 8. Research consequences and next exact tasks

1. For each of the six M-50 triangles, factor the primitive Gaussian leg over \(\mathbb Z[i]\) symbolically as
   \[
   \alpha_t=u_t\prod_{p\mid h_t}\pi_p^{2e_{t,p}\,[\epsilon_t(p)=+1]}\bar\pi_p^{2e_{t,p}\,[\epsilon_t(p)=-1]},
   \]
   with the unit \(u_t\in\{\pm1,\pm i\}\) fixed by the parity/ordering convention. Here \(h_t\) is that triangle's primitive hypotenuse.
2. Build a bipartite incidence structure whose left vertices are the six triangles and whose right vertices are rational split primes; attach \(\epsilon_t(p)\) only when \(p\mid h_t\). Overlay the physical shared-side incidence graph from M-50.
3. Derive the exact transformation of \(\epsilon_t(p)\) under swapping the two legs, conjugating the Gaussian integer, and multiplying by a Gaussian unit. Keep these symmetries distinct.
4. Translate the q_B/q_C residue characters into these \(\epsilon_t(p)\) only on primes where the relevant normalized hypotenuse/leg ratios are units; handle common valuations before reduction.
5. Use the \(1+i\) parity constraints and ordinary integer positivity/gcd conditions to search for a genuinely global gluing restriction. The 13-adic M-52 model shows that a simple odd-prime first-order identity is insufficient.

No new claim number is assigned: this is a literature crosswalk and a derived dictionary, not a new theorem about the existence of perfect cuboids.


## 9. Two direct integer-coordinate orientation papers

### 9.1 Busenhart–Halbeisen–Hungerbühler–Riesen (2021)

Chris Busenhart, Lorenz Halbeisen, Norbert Hungerbühler, and Oliver Riesen, “On primitive solutions of the Diophantine equation \(x^2+y^2=M\),” *Open Mathematics* 19(1) (2021), 863–868, DOI 10.1515/math-2021-0087.  
Primary full text: https://www.degruyterbrill.com/document/doi/10.1515/math-2021-0087/html

This is the most direct paper for the integer-coordinate prime-orientation statement. For distinct split rational primes \(p_\ell=\alpha_\ell\bar\alpha_\ell\) and
\[
M=\prod_{\ell=1}^{n}p_\ell^{k_\ell},
\]
Theorem 4 constructs a primitive representation by choosing, independently for each \(\ell\), either \(\alpha_\ell^{k_\ell}\) or \(\bar\alpha_\ell^{k_\ell}\), multiplying the choices, and taking real and imaginary parts. Proposition 5 proves that there are exactly \(2^{n-1}\) positive primitive unordered solutions when the prime factors are all \(1\bmod4\) and the exponent of 2 is at most one; otherwise there are no primitive solutions. The complement of a chosen subset conjugates the product and gives the same unordered pair, explaining the factor \(2^{n-1}\).

For a primitive Pythagorean hypotenuse \(h\), apply this with \(M=h^2\): if \(h=\prod p_\ell^{e_\ell}\), then \(M=\prod p_\ell^{2e_\ell}\). The Gaussian factor at \(p_\ell\) is selected with exponent \(2e_\ell\), exactly as in the orientation lemma above.

### 9.2 Yekutieli (2023)

Amnon Yekutieli, “Pythagorean Triples, Complex Numbers, Abelian Groups and Prime Numbers,” *The American Mathematical Monthly* 130(4) (2023), 321–334, DOI 10.1080/00029890.2023.2176114.  
Primary full text: https://www.tandfonline.com/doi/full/10.1080/00029890.2023.2176114

Yekutieli encodes a normalized integer triple by the rational unit-circle point
\[
\zeta=\frac{a}{c}+i\frac{b}{c}\in G(\mathbb Q).
\]
Theorem 17 describes \(G(\mathbb Q)\) as its four-element unit subgroup times a free abelian group with one generator \(\zeta_p\) for each rational prime \(p\equiv1\bmod4\). Theorem 19 then gives an explicit bijection for normalized triples with a fixed hypotenuse
\[
c=\prod_{\ell=1}^{k}p_\ell^{n_\ell}:
\]
after fixing the sign of the first prime generator, the signs of the remaining \(k-1\) generators are independent. Corollary 20 gives exactly \(2^{k-1}\) normalized positive triples with hypotenuse \(c\) under its unordered-leg normalization, and none if a prime divisor of \(c\) is not \(1\bmod4\). For ordered, labeled legs, the complementary orientation gives the swapped pair, so retain both when side labels matter. The paper explicitly notes that Theorem 17 and Corollary 20 were already known, while the constructive fixed-hypotenuse parametrization in Theorem 19 appears to be new.

This is an integer-coordinate formulation of the same split-prime orientation vector. Its independent signs are not a new cuboid compatibility theorem: the theorem concerns one hypotenuse at a time. In the M-50 network, the six hypotenuses differ and the six triangles share edge coordinates, so the cross-triangle equations remain additional constraints.

## 10. Updated literature conclusion

The fixed-hypotenuse orientation problem for a *single* primitive integer Pythagorean triangle is already completely understood. For each split prime \(p\) in its hypotenuse, one chooses one of the two conjugate Gaussian primes; choices are independent across distinct rational primes, with global conjugation/complement identifying the same positive unordered triangle. The number of normalized positive *unordered* triangles is \(2^{\omega(h)-1}\). If the legs are ordered/labeled, retain the complementary orientation as the swapped ordered pair, giving \(2^{\omega(h)}\) ordered choices.

Accordingly, the genuinely open part of the repository's question is not “what are the Gaussian orientations of one triangle?” It is:

> Which six orientation vectors, belonging to the six different normalized hypotenuses in M-50, can occur simultaneously when the six triangles share the physical legs \(A,B,C,E,F,G\) and the common space diagonal \(D\), and how do the q_B/q_C torsion characters constrain those vectors?

The cited literature does not answer that coupled problem. This sharper formulation avoids rediscovering the fixed-hypotenuse classification and focuses future work on the shared-side compatibility equations.


## 11. Murru–Abrate–Barbero–Cerruti (2017): other group laws and conic coordinates

Nadir Murru, Marco Abrate, Stefano Barbero, and Umberto Cerruti, “Groups and monoids of Pythagorean triples connected to conics,” *Open Mathematics* 15 (2017), 1323–1331, DOI 10.1515/math-2017-0111.  
Primary full text: https://iris.unitn.it/retrieve/e3835196-d3d6-72ef-e053-3705fe0ad821/14%20-%20Groups%20and%20monoids%20of%20Pythagorean%20triples%20%282017%29.pdf

The paper recovers the Eckert operation
\[
(x_1,y_1,z_1)\cdot(x_2,y_2,z_2)
=(x_1x_2-y_1y_2,\ x_1y_2+y_1x_2,\ z_1z_2),
\]
and studies additional operations induced by natural injections from triples to \(3\times3\) matrices. It characterizes broad families of commutative monoids preserving Pythagorean triples. In §5 it transports a two-parameter family of these operations to a product on the conics
\[
x^2+2\beta xy-(1-2\gamma)y^2=z.
\]
The conic at \(z=1\) is a group; Theorem 5.4 maps that group to a group of Pythagorean triples and gives an explicit inverse. The conic multiplication is related to Pell equations through the norm form
\[
(x+\beta y)^2-(\beta^2-2\gamma+1)y^2.
\]

**Relevance to this project:** it confirms that there are several natural group structures on Pythagorean triples, and that some are governed by binary quadratic norm forms/Pell equations rather than Gaussian multiplication. This may offer alternate coordinates for a future descent or local-global comparison. However, these parameterized operations are not interchangeable with the Eckert/Gaussian product, and the paper does not discuss Gaussian split-prime orientation or the six cuboid triangles. For the M-50 problem, use the Gaussian/Eckert group law when tracking \(\mathbb Z[i]\)-prime factors; use the conic/Pell group only if an explicit map from the cuboid variables is first established.


## 12. Further primary-source checks: ordered legs and non-UFD extensions

### 12.1 Eckert–Vestergaard (1989): the inverse is the labeled-leg swap

Ernest J. Eckert and Preben Dahl Vestergaard, “Groups of Integral Triangles,” *The Fibonacci Quarterly* 27(5) (1989), 457–464. Primary scan: https://www.fq.math.ca/Scanned/27-5/eckert.pdf

This paper makes an important convention explicit. In the group H_(pi/2) of primitive Pythagorean triangles, a triple is represented by the ordered point (a/c,b/c) on the unit circle. The group inverse of (a,b,c) is (b,a,c), not the same ordered triple. Thus the group distinguishes the two leg labelings even though the underlying geometric triangles are congruent. The operation is angle addition modulo pi/2, and the group is free abelian with generators given by primitive triples whose prime hypotenuse is p = 1 mod 4.

This independently confirms the bookkeeping rule used above: conjugation/complement is not to be discarded when the physical cuboid labels the two legs. It is the inverse in the orientation group. The paper also extends the construction to fixed non-right angles H_gamma, with rational cosine, and gives explicit transformations between Pythagorean triples and gamma-angled integral triangles. That extension is adjacent rather than directly applicable to the six right triangles.

### 12.2 Somboonkulavudi–Harnchoowong (2014): the quadratic-field parity layer

C. Somboonkulavudi and A. Harnchoowong, “A Ring of Pythagorean Triples over Quadratic Fields,” *Ukrainian Mathematical Journal* 66(1) (2014), 135–143. Primary full text: https://umj.imath.kiev.ua/index.php/umj/article/download/2117/1236/4913

For a quadratic field with ring of integers R assumed to be a UFD, this paper partitions all triples by eta = gamma - beta, parametrizes each stratum P_eta, and constructs ring operations on the strata and on the full set of triples. Its preliminary section carefully distinguishes the three splitting behaviours of 2 in a quadratic ring: ramified, split, and inert. When 2 ramifies, the prime delta above 2 plays the role of the Gaussian parity element 1+i.

The result is not a new restriction on our rational-integer cuboid, but it reinforces a methodological point: the prime above 2 must be treated through the ring's splitting type, not by importing ordinary integer parity unchanged. For the present Gaussian setting, 1+i is ramified and the earlier Gaussian parity analysis is the correct one.

### 12.3 Sharpened number-field interpretation of Zanardo–Zannier (1991)

The full paper was rechecked at the level of its ideal-theoretic construction. For L = K(i), the norm-one group is represented by elements x = y/sigma(y). Prime ideals of S = O_L split into ramified, inert, and split-conjugate classes. Only the split-conjugate primes contribute free orientation generators P/sigma(P). In the non-UFD case, Proposition 2 imposes the exact condition

    sum_(P in C*) e_P [P] = 0 in Cl(S)/M,

where M is the subgroup generated by ambiguous ideal classes; Theorem 3 then constructs a basis of the allowed free subgroup. If S is a UFD, this class-group condition disappears and the split-prime generators are free, recovering the simple Gaussian orientation picture.

This is a useful conceptual separation, not a hidden constraint in the current Q(i) problem: Z[i] is a UFD, so the relevant ideal-class quotient is trivial. The six-triangle compatibility must therefore come from shared-coordinate equations, the labeled-leg involutions, and integral/2-adic constraints—not from a nontrivial Gaussian class group.

### 12.4 Reading-status boundary for older foundations

The 1966 Sexauer, 1972 Kubota, and 1986 Cross papers remain bibliographic leads whose publisher records and use by later primary papers have been checked, but their original full texts were not retrieved in this pass. We therefore rely only on the exact formulations quoted and applied in the fully read Somboonkulavudi–Harnchoowong (2012) paper, and do not promote stronger claims directly to those earlier authors. The 1984 Eckert paper is likewise recorded as a bibliographic lead; the ordered-leg group statements above are independently visible in Eckert–Vestergaard (1989), and the 2023 Yekutieli paper.


## 13. Wongpradit–Sangwisut Lemma 10: a local conjugate-composition selector

A further close reading of the 2023 paper identifies a particularly relevant local lemma, not just its global free-abelian group theorem. Let a,b,d,e be Gaussian integers and let p be an odd Gaussian prime such that
- abde is a unit modulo p^2;
- a^2+b^2 and d^2+e^2 are both 0 modulo p^2.

Then exactly one of the following alternatives holds:
\[
\begin{aligned}
&ad+be\equiv bd-ae\equiv0\pmod{p^2},\\
\text{or }&ad-be\equiv bd+ae\equiv0\pmod{p^2}.
\end{aligned}
\]
The proof first shows that p^2 divides (ad+be)(ad-be), but cannot divide both factors because that would force p^2 | 4abde. The second congruence in the selected pair follows by applying the product-of-two-squares identity modulo p^4.

In the Gaussian composition law, the two alternatives are the two conjugate choices for the second factor: they select which real/imaginary cross-coordinate pair acquires the p^2 divisibility. This is a precise local orientation-selection mechanism behind the prime-generator factorization in Theorem 12.

**Potential E1 connection, not yet a theorem transfer.** M-44 writes the two coprime E1 factors as
\[
R=(am+bn)^2+(an+bm)^2,\qquad
L=(am-bn)^2+(an-bm)^2.
\]
M-51 asks which of R or L receives the extra common-content cancellation at q_B/q_C primes. Lemma 10 has exactly the same broad ingredients—two primitive square norms, four cross-coordinate combinations, and a conjugate-pair choice detected at p^2. However, the current note has not identified a substitution that makes its hypotheses and selected pairs exactly equal to the M-44 R/L expressions. It must therefore be treated as a candidate local tool to translate, not as a proof of the missing E1 selector.

The immediate algebra task is to find (or rule out) a sign/unit/coordinate permutation of the two master Gaussian factors that sends the Lemma 10 cross-pairs to the four linear forms underlying R and L, while preserving the actual q_B/q_C valuation hypotheses. The M-52 13-adic model is a useful falsification test: any proposed translation must allow its observed lambda_13=6 unless it adds a genuinely stronger hypothesis than local six-square solvability.


## 13. Exact translation of Lemma 10 into the E1 composition network (M-53)

The previous subsection's statement that no exact substitution had yet been identified is superseded by the following calculation. Take
\[
(x,y)=(P_+,Q_+),\qquad(z,w)=(P_-,Q_-).
\]
Then
\[
xz+yw=U_1W_2,\quad yz-xw=V_1U_2,\quad
xz-yw=W_1U_2,\quad yz+xw=U_1V_2.
\]
The prime-power extension of Lemma 10 therefore selects exactly one of the q_B and q_C channels. In Gaussian product form,
\[
(P_++iQ_+)(P_--iQ_-)=U_1W_2+iV_1U_2=Z_B,
\]
\[
(P_++iQ_+)(P_-+iQ_-)=W_1U_2+iU_1V_2=Z_C.
\]
q_B primes select the conjugate product Z_B, and q_C primes select the direct product Z_C, to their full common-content exponent h=v_p(q_Bq_C). The proof, including the arbitrary-prime-power extension and the unit checks, is recorded in E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md.

This exact translation does not identify the M-51 residual selector lambda_p with either torsion sign and does not decide whether R or L has extra cancellation. The M-52 value lambda_13=6 remains compatible with the q_B composition alternative.

## Third-wave common-hypotenuse integration

The new synthesis THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md places the Gaussian PPT group and the AMRAL common-hypotenuse (p^2q) work alongside the existing M-41–M-53 channels. Wongpradit–Sangwisut's Theorem 12 gives a free-abelian prime-Gaussian-hypotenuse factorization for each primitive Gaussian triple; it does not solve the six-triangle gluing problem. AMRAL's 2-adic seven-state lemma is a separate valuation layer and leaves 22 (p^2q) orbits open. The key next construction is a six-triangle Gaussian generator matrix with conjugate-prime exponents and shared-side constraints.

## Earlier general prior art: Zanardo–Zannier (1991)

The group operation on primitive Pythagorean triples is already the multiplication law on the norm-one torus (N_{K(i)/K}(x)=1), under ((a,b,c)\mapsto a/c+i b/c), in Zanardo–Zannier (1991). Their Theorem 3 constructs the free part from split prime ideals with an ideal-class-group correction; for (K=\mathbb Q), (\mathbb Z[i]) is a PID and the correction vanishes. Their Proposition 6 identifies the global unit torsion as (\{\pm1,\pm i\}) when (S=R[i]). Thus the 2023 Gaussian group paper is a later explicit specialization, not the origin of the group law. Keep the local M-42 conjugate-prime orientation bit distinct from global unit torsion. Full reading and exact scope are recorded in THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md.
