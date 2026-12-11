# Literature and novelty assessment: M-75–M-81

**Date:** 2026-12-10  
**Method:** targeted search and primary-source reading, cross-checked against existing repository literature notes and source registry. This is not an exhaustive MathSciNet/Zentralblatt priority search.

## Executive verdict

No active M-family is wholly new as a bundle of mathematical objects. The strongest candidate new contributions are *connections* between known objects and the repository's physical six-atom model.

| Family | Prior art | Candidate novelty | Verdict |
|---|---|---|---|
| M-75 physical atoms/master support | Peschmann 2604.28072; Cipollini 2609.14526; Roberts; Plick; yachi Lean | Full six-atom K4 support crosswalk through master/E1 normalization | Partly known; interface may be new |
| M-76 derived triangles/CN | Paulsen–West 2022; Asiryan 2610.10643; Top–Yui | Atom gcd, quarter-character, opposite-edge squareclass and rank-two T-branch crosswalk | Broad connection known; refinement may be new |
| M-77 F2 decoder | Standard linear algebra; yachi character/formalization work | Six-observation decoder combining physical incidence, product-only selectors and opposite-edge pairing | Exact formulation not found; abstract novelty limited |
| M-78 genus-five Kummer | Cipollini 2609.14526; Peschmann 2604.09328; Stoll–Testa | Physical atom support/torsion index/magnitude/sign mapped to Cipollini's six-sum K4 and sparse Kummer edge | Strongest candidate new connection |
| M-79 Gaussian/E1 | Peschmann 2605.00573; Wongpradit–Sangwisut 2023 | q_B q_C common content, q_B/q_C composition orientation, q_A/g torsion sign selecting exclusive E1 side | Core known; cross-coordinate interface may be new |
| M-80 edge factor lower bound | yachi Lean | None claimed | Not new; external formalization |
| M-81 Picard/volume | Stoll–Testa; Horie–Yamauchi; Sato manuscript | Conditional lattice/volume consistency calculation only | Not a new cuboid connection |

## Primary sources read and comparisons

### 1. Master tuples and E1

**René Peschmann, arXiv:2604.28072**, “A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers.” Theorem 2.4 gives the complete standard master-tuple parametrization for primitive Euler bricks (odd edge designated; partner swap convention). Theorem 4.5 excludes 1,072 complete (m,n)-fibres with max(m,n)<=100. Each fixed fibre still permits unbounded (a,b); this is not a global nonexistence theorem. Direct prior art for master tuples and bounded-fibre geometry. https://arxiv.org/abs/2604.28072

**René Peschmann, arXiv:2605.00573**, “Odd-exponent blockers and a Mordell–Weil construction of Euler bricks.” Primary arXiv HTML read through setup, Gaussian anatomy, E1 decomposition, and open questions. It defines
\[
f_1=(W_1U_2)^2+(U_1V_2)^2=N_{\mathbb Z[i]}(W_1U_2+iU_1V_2)
\]
and proves
\[
f_1=g_0^2(\xi^2+\eta^2),\quad
g_0=\gcd(W_1U_2,U_1V_2),\quad \gcd(\xi,\eta)=1.
\]
The universal non-square assertion is Conjecture 4.14 (E1). The exponent-one blocker is Conjecture 4.1, verified only on 151,575 fully factored Master-Hits. Proposition 4.10 proves odd valuation of f1 requires equal coordinate valuations and cancellation; Proposition 4.21 proves the signed Gaussian gcd channels have disjoint prime support. The paper explicitly says it does not claim every primitive body cuboid is a Master-Hit (Remark 2.3); reconcile with the separate completeness theorem in 2604.28072, and do not silently merge paper scopes. https://arxiv.org/html/2605.00573

**Ricky Cipollini, arXiv:2609.14526.** PDF read directly. Proposition 1 gives the unique master tuple for every primitive Euler brick. Theorem 2 eliminates the remaining 968 fibres, completing 2,040 fibres with m<=100 together with Peschmann. It constructs the exact genus-five curve
\[
C_{U,V,W}:\quad y_U^2=T^2+U^2,\quad y_V^2=T^2+V^2,\quad y_W^2=T^2+W^2,
\]
its four split elliptic quotients, explicit correlated halves Q_ij,Q_A, and a Kummer parity lemma. These are prior art. The repository's potential contribution begins with expressing the curve coordinates in physical lengths and pulling the six physical gcd-atom support cases onto the six sums B+E,B+G,B+D,E+G,E+D,G+D. https://arxiv.org/abs/2609.14526

### 2. Derived triangles and congruent numbers

**Paulsen–West (2022), “On perfect cuboids and CN-elliptic curves.”** The paper explicitly connects the three derived Heron angles to one common congruent number and gives a rank-one obstruction. This broad M-76 connection is prior art. https://www.math.uh.edu/~hjm/Vol48-2.html

**Valery Asiryan (2026), arXiv:2610.10643**, “On the Rank Condition for Perfect Cuboids.” Full HTML read. It proves the three points from a positive cuboid configuration generate a subgroup of rank at least two, correcting a parity gap in the rank-one discussion. It uses N=sf(abcg/2) and t_i=tan(alpha_i/2), which match the repository invariant after notation alignment. Thus the shared congruent number, half-angle coordinates, and rank-at-least-two result must be credited as prior art. Potential novelty is limited to the atom/gcd/quarter-character and rank-two T-branch crosswalk. https://arxiv.org/abs/2610.10643

### 3. Gaussian Pythagorean composition

**Attawut Wongpradit and Ekkasit Sangwisut (2023), “The group of primitive Pythagorean triples over Gaussian integers,” Heliyon 9(6), e16747.** Full PMC article read; Lemma 10 and Theorem 12 inspected. Lemma 10 gives the exclusive conjugate/direct composition dichotomy modulo the square of an odd Gaussian prime; Theorem 12 describes the free abelian group and independent Gaussian-prime orientation choices. This is prior art for the composition selector. The repository's candidate contribution is the prime-power extension and exact substitution into E1 coordinates, producing the q_B/q_C dictionary. https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/

Other Gaussian/Pythagorean group literature (Sexauer, Kubota, Cross, Zanardo–Zannier, Somboonkulavudi–Harnchoowong, Busenhart et al., Yekutieli) is summarized in LITERATURE_CROSSLINK_GAUSSIAN_PYTHAGOREAN_GROUPS_2026-12-10.md. Gaussian prime orientation is established theory; the possible new object is the shared-side/physical-atom compatibility across six triangles.

### 4. Global cuboid surface/Picard geometry

**Michael Stoll and Damiano Testa (2026), “Curves on the surface of cuboids,” Mathematics of Computation, DOI 10.1090/mcom/4238.** Peer-reviewed. Determines the Picard group/Galois structure and full automorphism group of the cuboid surface; gives the modular X(8) product-quotient geometry and low-degree curve classification. Automorphism group order 1536 is already established. https://wrap.warwick.ac.uk/id/eprint/48790/

**Madoka Horie and Takuya Yamauchi, arXiv:2512.22520.** Full nine-page PDF read. Theorem 1.1 computes the surface L-function and Picard Galois module (rank 64 and divisor field-of-definition split 34/26/1/3). It does not map Picard characters to physical atoms or torsion signs. https://arxiv.org/abs/2512.22520

**Shuma Sato, Hexagon 2612.00964v1.** The 22-page manuscript was inspected. It claims an explicit level-four subgroup of index 1536 and a genus-at-most-one curve classification. Hexagon metadata labels it “Primarily AI-generated” and “Human understanding: no parts”; it is unrefereed and unverified. Stoll–Testa already establish the automorphism order 1536. M-81 remains a conditional basis/volume consistency check, not independent verification of Sato. https://hexagonmath.org/2612.00964v1

### 5. Three distinct genus-five curves

Do not conflate:
1. Cipollini's master-tuple fibre curve C_{U,V,W};
2. Peschmann's genus-five torsion-translation cover of an elliptic quotient;
3. the modular curve X(8) in the global cuboid-surface construction.
They share genus, not an established map or birational equivalence.

## Family-by-family assessment

**M-75.** Master tuple and 5-divisible-segment constraints are prior art. The repository's exact six-atom K4 organization and complete support pullback to master/E1 coordinates were not matched in the primary papers read. Candidate novelty: atom-to-master/E1 interface, not Pythagorean parametrization or 5-divisibility itself. The repository's E1_GCD_5_ADIC_SIGNATURE note already credits earlier 5-localization; Plick's 5^4 product theorem is related but not identical to the unique-atom theorem.

**M-76.** Broad three-angle congruent-number bridge and rank condition are prior art. Candidate novelty: detailed atom/gcd/quarter-character and rank-two T-branch crosswalk. Product(1-t_i) square is an equivalent reformulation, not an independent obstruction.

**M-77.** No exact same six-observation matrix/decoder was located. Its abstract content is routine F2 linear algebra. Candidate novelty: cuboid-specific observation selection and integration of incidence, product-only, and opposite-edge data. No proof that all formal bit vectors are realizable.

**M-78.** Curve, four elliptic quotients, explicit halves, and basic Kummer parity are Cipollini's. Candidate novelty: physical prime-support/torsion-index-to-six-sum-edge fingerprint in the all-odd rank-two T branch. This is the strongest candidate connection, not a new curve and not a global obstruction.

**M-79.** Peschmann already has f1, gcd extraction, Gaussian factorization, signed channels, and E1 conjecture; Wongpradit–Sangwisut already have the Gaussian composition lemma. Candidate novelty: exact q_B/q_C common-content identification, composition orientation, and q_A/g torsion-sign selector for exclusive E1 factors. Residual R0-versus-L0 cancellation remains unresolved.

**M-80.** Imported external Lean result. No novelty claim.

**M-81.** Relevant cuboid surface geometry and automorphism order are prior art; Sato's new lattice/classification claims are unverified. The repository calculation is conditional and does not connect to the core Diophantine family. No novelty claim.

## Limits and next checks

“Not found” means no exact match in the inspected corpus, not proof of originality. No exhaustive MathSciNet, Zentralblatt, thesis, or preprint-server priority search was performed. A new notation or matrix encoding of a standard identity is not automatically a new theorem. A new explicit map between known structures can be a meaningful contribution if proved and used.

Next:
1. Compare M-78's atom-to-sum fingerprint line-by-line with Cipollini's local height/Kummer sieve; isolate independent parity data.
2. Compare M-79's H=q_Bq_C common-content theorem against every gcd identity in Peschmann Theorem 2.1 and Proposition 4.21; isolate what is not a corollary.
3. Align Asiryan's D_N,E_N,Q_i notation with repository N,t_i and compare product/squareclass identities line-by-line.
4. Audit M-75 against Plick's modulo-125 proof and yachi's five-divisibility theorem.
5. Keep M-81 out of the core novelty narrative absent an explicit Picard-character-to-atom map.



## M-82 literature/novelty boundary

M-82 is an internal exact valuation corollary of the already recorded product-diagonal identity and M-25's unique-nonunit theorem. It should not be advertised as a new independent cuboid obstruction or as a new Gaussian factorization. Its precise gain is to close the q_B/q_C common-content *parity* test: the residual exponents are 0 or twice the excess valuation of D, and for q_B/q_C primes in N in the all-odd T branch they are both zero. The residual side remains undetermined. See QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.
