# Third-wave literature synthesis: Gaussian common hypotenuses, Pythagorean groups, and the p²q frontier

**Date:** 2026-12-10  
**Scope:** primary-text reading and cross-program synthesis. This note adds no new perfect-cuboid theorem. It integrates two directly relevant literature families into the repository's Gaussian sign, three-body-triangle, weighted-star, and search architectures.

## Executive findings

This sweep adds three useful external frameworks/frontiers:

1. **Zanardo–Zannier (1991), “The Group of Pythagorean Triples in Number Fields.”** Primitive Pythagorean triples over a number field are the norm-one torus in \(K(i)\); the free part is built from split prime ideals with an ideal-class correction. For \(K=\mathbb Q\), \(\mathbb Z[i]\) is a PID, so the correction vanishes and the prime-generator model is especially simple. This is the general prior art for the later Gaussian group law.
2. **Wongpradit–Sangwisut (2023), “The group of primitive Pythagorean triples over Gaussian integers.”** Its Theorems 9 and 12 give a free-abelian Gaussian Pythagorean group with prime-Gaussian-hypotenuse generators, and Lemma 10 gives an exclusive conjugate/direct composition alternative modulo the square of an odd Gaussian prime. This is individual-triangle prior art, not a simultaneous compatibility theorem for the three cuboid body triangles.
3. **AMRAL crystallization papers (2026-11), three self-hosted version-0.1 preprints.** They recast the body diagonal as a common hypotenuse, enumerate its Gaussian-prime representations, and give a 2-adic valuation gate for the seven even-leg states when \(g=p^2q\). The p-power and \(pq\) exclusions are Korec's 1992 theorems, not new. Their \(p^2q\) analysis leaves 22 conjugation orbits open; it is a finite frontier, not an exclusion. A separate genus-two Chabauty result excludes only the fixed edge/body-diagonal ratio \(448:1073\). The \(g\le10^{12}\) search lies inside Matson's published odd-edge bound and is an independent recomputation, not a stronger bound.

The new synthesis is a proposed **two-axis local architecture**: the repository's odd-prime physical-atom/weighted-star data and its signed Gaussian channels can be studied alongside the common-hypotenuse 2-adic representation states. These are distinct prime-local layers; no direct identification is asserted.

---

## 1. Wongpradit–Sangwisut (2023): Gaussian Pythagorean group

**Primary source:** Attawut Wongpradit and Ekkasit Sangwisut, “The group of primitive Pythagorean triples over Gaussian integers,” *Heliyon* 9(6) (2023), e16747, DOI 10.1016/j.heliyon.2023.e16747. Open full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/

The article was read through its Gaussian Euclid parametrization, group law, local composition lemma, and prime-hypotenuse factorization theorem.

### 1.1 The group law and prime generators

For primitive Gaussian Pythagorean triples modulo common nonzero \(\mathbb Q(i)\)-scaling, the operation is
\[
[a,b,c]\otimes[d,e,f]=[ad-be,\,ae+bd,\,cf].
\]
The identity is \([1,0,1]\), and the inverse of \([a,b,c]\) is \([a,-b,c]\). Theorem 9 proves this is an abelian group. Theorem 12 proves it is free abelian, with basis represented by primitive triples whose hypotenuse is an odd Gaussian prime:
\[
\left[\frac{\pi^2+1}{2},\,\frac{\pi^2-1}{2}i,\,\pi\right],
\]
with independent sign choices in the two leg coordinates. Every primitive Gaussian triple with odd Gaussian hypotenuse factors as a product of powers of these prime-hypotenuse generators.

The underlying Gaussian Euclid parametrization is
\[
(a,b,c)=(u^2-v^2,\,2uv,\,u^2+v^2),
\quad \gcd(u,v)=1,\quad u\not\equiv v\pmod{1+i}.
\]
This is the Gaussian-integer counterpart of ordinary Euclid parametrization, with the ramified prime \(1+i\) carrying the parity condition.

### 1.2 Exact local conjugate selector

Lemma 10 is particularly relevant. For an odd Gaussian prime \(\pi\), if \(a,b,d,e\) are \(\pi\)-units and
\[
a^2+b^2\equiv d^2+e^2\equiv0\pmod{\pi^2},
\]
then exactly one of the following pairs vanishes modulo \(\pi^2\):
\[
(ad+be,\ bd-ae),\qquad
(ad-be,\ bd+ae).
\]
The proof uses the product identities
\[
(ad+be)(ad-be)
=d^2(a^2+b^2)-b^2(d^2+e^2),
\]
and the corresponding identity for the other cross-pair. Both alternatives cannot hold because that would force \(\pi^2\mid4abde\).

This is the local algebraic source of an exclusive conjugate/direct composition orientation. The repository already uses this lemma in M-53, where the prime-power extension and the substitution into the two Brahmagupta E1 Gaussian factors identify the physical \(q_B\) and \(q_C\) composition channels. The theorem itself and its local dichotomy are prior art; the cuboid-specific \(q_B/q_C\) dictionary is the repository's additional coordinate translation.

### 1.3 Exact relation to the six-atom Gaussian network

The repository has three primitive body-diagonal Gaussian triples
\[
(G+iA)/q_A,\qquad (F+iB)/q_B,\qquad (E+iC)/q_C,
\]
and three primitive face-triangle Gaussian triples
\[
(A+iB)/v,\qquad (A+iC)/u,\qquad (B+iC)/e.
\]
Wongpradit–Sangwisut supplies a free-abelian factorization framework for each primitive Gaussian triple separately. It does **not** impose the six simultaneous shared-edge equations among these six triples, nor does it identify their prime-generator exponents with the repository's six physical gcd atoms.

The right next object is a **coupled Gaussian generator matrix**: for each rational split prime \(p=\pi\bar\pi\), record the exponents of \(\pi,\bar\pi\) in all six normalized Gaussian triples, then impose the common physical leg/hypotenuse equalities. The M-42 torsion-sign bit and M-41 signed \(G_\pm\) channel should appear as a linear or affine character of this exponent data. This is a research target, not yet a theorem.

### 1.4 What not to infer

- The Gaussian free-abelian group concerns primitive triples modulo \(\mathbb Q(i)\)-scaling; it is not the ordinary integer Pythagorean-triple group without a field/normalization change.
- The theorem treats odd Gaussian hypotenuse under its parity convention. It does not settle even Gaussian hypotenuse.
- Independent prime-generator signs for one triple do not imply independence across the six triangles after shared physical sides are imposed.
- Lemma 10 is a local \(\pi^2\)-selector, not a statement that every prime has a unique global E1 side.

Repository crosslinks: LITERATURE_CROSSLINK_GAUSSIAN_PYTHAGOREAN_GROUPS_2026-12-10.md, THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md, GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md, GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md, PRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md.

---


### 1.5 Zanardo–Zannier (1991): the general norm-one group and class-group correction

**Primary source:** P. Zanardo and U. Zannier, “The Group of Pythagorean Triples in Number Fields,” *Annali di Matematica Pura ed Applicata* (IV) 159 (1991), 81–88. Full eight-page primary article read: https://doi.org/10.1007/BF01766294

This paper is the more general prior-art framework behind the Gaussian Pythagorean group. For a number field \(K\) with \(i\notin K\), ring of integers \(R\), and \(S=\mathcal O_{K(i)}\), it identifies equivalence classes of primitive Pythagorean triples with
\[
\operatorname{PPT}(R)\cong
\{x\in K(i)^*:N_{K(i)/K}(x)=1\},
\qquad
(a,b,c)\longmapsto a/c+i\,b/c.
\]
Thus the Pythagorean group law is simply multiplication in the norm-one torus. The identity and inverse are inherited from multiplication and complex conjugation. This is exactly the conceptual origin of the 2023 Gaussian triple operation:
\[
(a+ib)(d+ie)/(cf)
=(ad-be+i(ae+bd))/(cf).
\]
The group law itself is therefore not new to the 2023 paper.

The 1991 paper goes further than the 2023 Gaussian specialization. It separates the integral-unit part \(G=\operatorname{PPT}(R)\cap S\) from the free part \(F\), and constructs a free basis from conjugate pairs of split prime ideals, subject to a relation in the ideal class group modulo ambiguous ideals (Theorem 3). If \(S\) is a UFD, the class-group obstruction disappears and the free part has a direct prime-generator description (Proposition 4). When \(S=R[i]\), the torsion subgroup is exactly \(\{1,-1,i,-i\}\) (Proposition 6). The rank of the integral-unit part is the number of complex places of \(K\), and \(G/G^*\) is a 2-torsion quotient described by ambiguous principal ideals (Propositions 7–8).

For the repository's base field \(K=\mathbb Q\), \(S=\mathbb Z[i]\) is a PID/UFD, so the class-group correction vanishes and the norm-one Pythagorean group has a particularly simple free part indexed by split rational primes \(p\equiv1\pmod4\), together with the global unit torsion \(\{\pm1,\pm i\}\). This supplies a clean algebraic model for the prime-by-prime Gaussian allocation exponents in the six normalized cuboid triangles.

**Important distinction for the repository:** the local sign \(\rho_i\) in M-42 is a conjugate-prime orientation/exponent-difference character at a split prime; it is not the global order-four unit torsion \(\{\pm1,\pm i\}\). The six-triangle shared-side equations couple the individual norm-one group elements, so their prime-generator exponents are not independent. The class-group term is trivial over \(\mathbb Q(i)\), but it would reappear in any attempted generalization to a non-UFD quadratic extension.

This reading sharpens the priority statement: Zanardo–Zannier already gives the norm-one group and general split-prime/class-group architecture; Wongpradit–Sangwisut gives a later explicit Gaussian treatment, including its Lemma 10 local selector and a concrete prime-generator basis. The repository's added work is the cuboid-specific six-triangle coupling, the physical \(q_B/q_C\) translation of the local selector, and its connection to torsion/E1/Kummer data—not the existence of a group law on primitive Gaussian Pythagorean triples.


## 2. Korec (1992): the common-hypotenuse Gaussian allocation is exact prior art

**Primary source:** Ivan Korec, “Lower bounds for perfect rational cuboids,” *Mathematica Slovaca* 42(5) (1992), 565–582. Full scan: https://dml.cz/handle/10338.dmlcz/132903

The full primary text was re-read at Lemma 2.1, Lemma 2.2, and Theorems 3.1–3.3. For a primitive perfect cuboid, every prime divisor of the body diagonal is \(1\bmod4\). Lemma 2.2 factors a relation
\[
n^2q^2=x^2+y^2
\]
through Gaussian integers and partitions Gaussian prime factors between \(n\) and \(q\). When \(q\) is prime, there are three allocation states: the rational common-factor state and the two conjugate Gaussian allocations.

Theorem 3.1 applies this construction simultaneously to the three body-diagonal right triangles. Theorem 3.2 combines the three allocations into
\[
\alpha u^2+2\beta uv+\gamma v^2=0,
\]
and Theorem 3.3 extracts congruence and 2-adic restrictions. The repository has already translated Korec's indices correctly:
\[
(x_1,y_1)=(B,F),\quad(x_2,y_2)=(C,E),\quad(x_3,y_3)=(A,G),
\]
so the \(k_i=0\) rational allocation states correspond to \(q_B,q_C,q_A\), respectively. Korec's Theorem 3.2 is the already-existing face equation \(B^2+C^2=G^2\) in allocation coordinates; it is not a fourth independent compatibility law.

This is stronger prior art than a generic citation to Gaussian factorization: Korec already has the simultaneous three-body-triangle prime-allocation labels and a shared compatibility equation. The repository's distinct contribution remains the six-atom normalizer system, master/E1 normalization, signed torsion character, and genus-five Kummer crosswalk.

See KOREC_1992_THREE_BODY_TRIANGLE_E1_CROSSWALK_2026-12-10.md; do not claim the three-body Gaussian allocation itself as new.

---

## 3. AMRAL (2026): Gaussian common-hypotenuse search and the \(p^2q\) frontier

**Primary records:** the AMRAL crystallization line's public v0.1 papers:
- “The perfect cuboid at measured strength: a research programme of machine-assisted search and reduction, recomputed” (2026-11-08): https://amral.evemisslab.com/en/perfect-cuboid/papers/overview/
- “No perfect cuboid with body diagonal below \(10^{12}\): a Gaussian common-hypotenuse search…” (2026-11-02): https://amral.evemisslab.com/en/perfect-cuboid/papers/search-to-1e12/
- “Which body diagonals a perfect cuboid can have… and the 22 open orbits of \(p^2q\)” (2026-11-08): https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/
- “No perfect cuboid has an edge and a space diagonal in the ratio \(448:1073\)” (2026-11-08): https://amral.evemisslab.com/en/perfect-cuboid/papers/fixed-slice/

All three companion Markdown papers and the overview PDF were inspected. These are self-hosted version-0.1 research/audit papers, explicitly not externally peer reviewed; the authors describe AI-assisted research and independent AI-assisted recomputation. Their own evidence labels distinguish checked proofs, computed outputs, inherited claims, and unmeasured cases. They should be treated as provisional literature, not silently upgraded to established published theorems.

### 3.1 The common-hypotenuse representation method

For primitive body diagonal \(g=\prod p_i^{e_i}\), each \(p_i\equiv1\pmod4\) splits as \(\pi_i\bar\pi_i\) in \(\mathbb Z[i]\). Every representation \(g^2=x^2+y^2\), up to units, comes from a Gaussian divisor
\[
z=\prod_i \pi_i^{j_i}\bar\pi_i^{\,2e_i-j_i},
\qquad 0\le j_i\le2e_i.
\]
Thus all legs of right triangles with hypotenuse \(g\) can be generated from Gaussian prime exponent allocations. A perfect cuboid imposes a further relation among three even legs: if the unique odd edge is \(a\), and the other two edges \(b,c\) are divisible by \(4\), then the three even legs \(d_{bc},b,c\) satisfy
\[
b^2+c^2=d_{bc}^2.
\]
This common-hypotenuse formulation is exactly the right ambient framework for the repository's three primitive body-diagonal triangles and their Gaussian orientations.

The \(g\le10^{12}\) paper reports a complete Gaussian-prime enumeration of all candidate legs and an exact search, but explicitly states that this lies inside Matson's published odd-edge bound \(2.5\times10^{13}\). It is an independent recomputation and search-cost measurement, not a stronger lower bound. It reports no cuboid with \(g\le10^{12}\), but no inference about larger \(g\).

### 3.2 The 2-adic seven-state gate

For \(g=p^2q\), the factorization yields seven nontrivial even-leg states with angle labels
\[
\alpha,\ 2\alpha,\ \beta,\ \alpha+\beta,\ \alpha-\beta,\ 2\alpha+\beta,\ 2\alpha-\beta.
\]
The 105 possible Pythagorean relations fall into 57 orbits under conjugating the Gaussian prime above \(q\). A relation and its conjugate are distinct conditions on the positive slope domain; both must be excluded to close an orbit.

The recomputation reports 15 orbits excluded by elementary arguments and 20 more by a 2-adic valuation gate, leaving 22 open orbits. The 2-adic lemma, with \(a=v_2(mn)\), \(b=v_2(uv)\), gives:
\[
\begin{aligned}
v_2(A)&=a+1,&v_2(B)&=a+2,&v_2(C)&=b+1,\\
a\ne b&\implies v_2(D)=v_2(E)=\min(a,b)+1,\\
a=b&\implies \{v_2(D),v_2(E)\}\text{ has one value }a+2
\text{ and the other at least }a+3,\\
b\ne a+1&\implies v_2(F)=v_2(G)=\min(a+1,b)+1,\\
b=a+1&\implies \{v_2(F),v_2(G)\}\text{ has one value }a+3
\text{ and the other at least }a+4.
\end{aligned}
\]
This is a useful example of how conjugate Gaussian allocations become distinguishable only at a valuation-cancellation boundary. The paper checks the 2-adic model against 23,562 prime-pair samples and presents a proof of the lemma; it leaves 22 orbits unmeasured. The \(p^2q\) scan up to \(p,q\le20,000\) is also finite.

### 3.3 Exact relationship to repository structures

- **Korec / three-body Gaussian gluing:** the common-hypotenuse triangles are precisely the \(q_B,q_C,q_A\) body triangles in the repository's indexing. Korec already supplies the three simultaneous allocation states; the AMRAL \(p^2q\) paper studies a higher-factor-count version of this allocation problem.
- **M-41/M-42 Gaussian sign:** the conjugate choices in the common-hypotenuse representation are conceptually aligned with the signed \(G_+/G_-\) and \(\rho_i\) channels. No formula currently identifies AMRAL's \(s\mapsto-s\) involution with the repository's \(\rho_i\) for a given physical atom.
- **M-83 weighted star:** M-83 reconstructs odd-prime support and endpoint valuations from the three matching-triangle normalized legs. The AMRAL gate is a separate 2-adic profile on the seven possible even legs when the body diagonal has a specified factorization. These can be assembled into a two-prime-layer data structure, but the AMRAL \(A,\ldots,G\) state labels must not be confused with the repository's physical atoms \(u,v,e,q_A,q_B,q_C\) or its \(T_A,T_B,T_C\) triangles.
- **M-22 atom decoder:** M-22 is an \(\mathbb F_2\) decoder of physical gcd-atom parities; the \(p^2q\) orbit analysis is a Gaussian-exponent allocation problem. A future joint matrix should keep the physical-atom rows, Gaussian conjugation rows, and 2-adic valuation rows in separate blocks.
- **Korec's body-diagonal restrictions:** the exclusions \(g=p^e\) and \(g=pq\) are Korec's published results. The AMRAL paper re-derives and audits them; it does not originate them. The \(p^2q\) case remains open in 22 orbits.

### 3.4 Fixed-slice genus-two Chabauty result

The \(448:1073\) paper fixes the internal rectangle \((448,975,1073)\), maps any cuboid on that ratio slice to a rational point on
\[
Y^2=(2-r^2)(M^2r^4-2M^2r^2+L^2),
\quad M=975^2,\quad L=1352033,
\]
and claims the only rational points are \((\pm1,\pm961408)\). It then uses the map to exclude that one ratio. The proof uses a Mordell–Weil sieve through the two elliptic quotients and quadratic Chabauty at 11; the paper says the method is established and its result is one fixed slice only. Its own paper reports an independent recomputation found errors in the earlier research programme's quadratic-Chabauty series, including a normalization factor and omitted division-polynomial factors, and corrected them. It has not been reviewed outside its lab. This is an interesting source-quality lesson: a sophisticated p-adic calculation needs an exact normalization audit and independent pointwise checks. It does not currently connect to the repository's master-tuple genus-five fibre, and the two curves must not be conflated.

---

## 4. Proposed combined architecture and concrete next calculations

The combined local data should be represented as a block object, not one overloaded matrix:
\[
\mathcal L_p=
\begin{pmatrix}
\text{physical atom support}\\
\text{normalized-leg star and weights}\\
\text{Gaussian prime/conjugate exponents in six triangles}\\
\text{signed torsion/E1 channels}
\end{pmatrix},
\qquad
\mathcal L_2=
\begin{pmatrix}
\text{primitive-triangle parity}\\
\text{Gaussian 2-adic representation-state valuations}
\end{pmatrix}.
\]
The odd-prime block is informed by M-22, M-41/M-42, and M-83. The 2-adic block is inspired by the AMRAL seven-state lemma and must be derived in the repository's own normalization before it is used.

The most valuable explicit calculations to pursue are:

1. **Six-triangle Gaussian generator matrix.** Factor each of \((A+iB)/v,(A+iC)/u,(B+iC)/e,(G+iA)/q_A,(F+iB)/q_B,(E+iC)/q_C\) into Gaussian prime generators. For each split rational prime, record the six pairs of conjugate exponents. Impose the shared-edge equalities and compare the resulting character space with M-41/M-42.
2. **Translate the seven-state 2-adic lemma.** Express the three body-diagonal triangles in the repository's exact \(q_A,q_B,q_C\) primitive normalizations and derive the 2-adic valuations of their even legs directly. Compare with the 2-adic valuations of the six normalized legs in M-83. Do not assume the two coordinate systems agree.
3. **Attack the 22 \(p^2q\) orbits only after exact translation.** The open relations are conditions on common-hypotenuse Gaussian angle states, not directly on the physical atom vector. A useful bridge must first map their Gaussian exponents to the three body-triangle primitive Gaussian factors.
4. **Compare fixed-slice curves to existing genus-five quotients.** Derive the rational map from a fixed ratio \(c:g\) to the relevant master-tuple coordinates before claiming any relation to Cipollini's genus-five curve. No map is currently established.

No claim is made that these calculations have been completed, that the 22 orbits are impossible, or that the fixed slice implies a global result.

## 5. Source-quality and priority ledger

| Source | What was read | Status and safe use |
|---|---|---|
| Wongpradit–Sangwisut 2023 | Full open primary article | Peer-reviewed prior art for Gaussian PPT group, free generators, and Lemma 10 local selector |
| Korec 1992 | Full primary scan; Lemma 2.2, Theorems 3.1–3.3 | Published prior art for common-hypotenuse Gaussian allocations and \(p^e,pq\) exclusions |
| AMRAL overview 2026 | Full PDF/Markdown | Self-hosted v0.1 recomputation report; provisional |
| AMRAL body-diagonal \(p^2q\) 2026 | Full Markdown | 22-orbit frontier; provisional; no \(p^2q\) impossibility result |
| AMRAL search-to-\(10^{12}\) 2026 | Full Markdown | Bounded independent recomputation within Matson's bound; provisional |
| AMRAL fixed-slice 2026 | Full Markdown | Single ratio slice, genus-two Chabauty; provisional and not externally reviewed |

The source registry already contains these AMRAL records and the Wongpradit–Sangwisut record. Their detailed statuses are preserved there; this note is the new synthesis/crosslink layer. No claim-ledger item is added.
