# Gaussian Pythagorean-triple groups and prime-orientation literature crosswalk

**Date:** 2026-12-10  
**Scope:** literature directly relevant to the six primitive Gaussian/Pythagorean squares, their Gaussian-prime orientations, and the shared-side gluing problem.  
**Status:** primary-source literature synthesis. This note imports established algebraic structure; it does not prove a new global compatibility theorem or a perfect-cuboid obstruction.

## 1. Main result of the literature search

The direct prior art is substantially stronger than the elementary Euclid-formula reference alone:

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
up to a Gaussian unit. Equivalently, each split rational prime dividing the primitive hypotenuse contributes one binary orientation choice.

This is the prime-by-prime orientation variable relevant to each normalized Gaussian integer in M-50. The proof is the standard UFD argument in \(\mathbb Z[i]\): \(\alpha\bar\alpha=h^2\), conjugation swaps \(\pi_p\) and \(\bar\pi_p\), and primitivity makes the two conjugate factors coprime away from the ramified prime \(1+i\), which cannot divide \(\alpha\) when \(h\) is odd and \(x,y\) have opposite parity.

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
