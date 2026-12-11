# Literature audit of the global cuboid constraints

**Audit date:** 2026-12-10  
**Repository scope:** active global constraints M-75, M-80, M-83, and derived claims M-106–M-115, plus their direct literature dependencies.  
**Branch:** `main`.

## Executive conclusion

The audit finds substantial prior art for the *ingredients* of several constraints, but no exact published match in the sources reviewed for the repository's full normalized-leg (K_4) valuation-star statements. The correct conclusion is not that all of these statements are new. Many are compositions, reformulations, or scalar consequences of elementary prime-valuation identities.

| Repository result | Literature verdict | What is known / what remains a candidate contribution |
|---|---|---|
| M-75: six physical gcd atoms, master/E1 support, 5-support | **Partly known; candidate coordinate crosswalk** | Edge divisibility by 5 and stronger seven-segment 5-adic budget are prior art (Roberts 2010; Plick 2017). Master-tuple parametrization is prior art (Peschmann 2026, Thm. 2.4; Cipollini 2026, Prop. 1). Korec 1992 already gives Gaussian prime allocation across the three body-diagonal right triangles. The six physical pairwise-gcd atoms and their exact pullback into master/E1 coordinates are not stated in those sources as reviewed. |
| M-80: edge prime-factor lower bounds | **Known external result; source-inspected** | The yachi Lean project is the direct source. This is imported, not a repository novelty claim. The exact theorem-introducing commit 95cb89a92ff74695c987e0c2c5db9268f9b89344 imports the module into the project root, and GitHub Actions core job 124584077187 completed `lake build` successfully. Source and build are verified; no local build was run in this session. |
| M-83: valuation-leading (K_4) star and weighted sum/gap profile | **No exact match located; derived synthesis** | Korec 1992, Lemmas 2.1–2.3 and Theorems 3.1–3.3, already contain strong prime restrictions and coordinated Gaussian allocations in the three body-diagonal triangles. Roberts 2010 also uses the three derived right triangles. Neither reviewed source states the unique-maximum physical (K_4) leader rule or the exact three-leg ((r+s,|r-s|,|r-s|)) profile in the repository's six matching-normalized legs. The profile is an algebraic consequence of the exact normalizers and six-atom support, so it should be described as a repository synthesis, not an independent deep prime theorem. |
| M-106: E1 factor split and prime allocation | **Substantial overlap; exact physical gcd refinement candidate** | Peschmann 2026, arXiv:2604.28072, gives the same master norm (f_1), its (R L) factorization, and signed Gaussian gcd channels. Peschmann 2026, arXiv:2605.00573, gives the canonical gcd extraction, disjoint Gaussian-gcd supports, and the E1 nonsquare conjecture. The repository's (H=gcd(R,L)=q_Bq_C) in physical atom coordinates and the exact (q_B/q_C) residual valuation pair are the distinguishing crosswalks identified here. Do not claim E1 itself or the Gaussian channel architecture as new. |
| M-107: odd valuation of the six-leg product | **Derived corollary; no independent novelty claim** | This is the parity sum of the M-83 weighted star. The reviewed literature uses derived triangles and prime allocations, but no exact same six normalized-leg product formula was located. It is a scalar consequence of M-83, not a separate obstruction. |
| M-108: (omega(N_{m odd})ge4) | **Conditional synthesis** | It transports the externally sourced M-80 edge-prime counts through an elementary incidence count and primitivity. The counting argument is transparent and has an abstract sharpness pattern; no exact prior statement for this particular squarefree class was located. |
| M-109: four-prime equality rigidity | **Conditional combinatorial classification; prior-art input in M-110** | Given M-80 and equality `omega(N_odd)=4`, the incidence constraints force one singleton edge prime, exactly three pair-supported edge primes, and a prime-power diagonal. Korec 1992, Theorem 5.1, is prior art for excluding the prime-power diagonal; the exact support-pattern list was not located in the reviewed sources. |\n| M-110: (omega(N_{m odd})ge5) | **Known theorem input + conditional synthesis** | Korec 1992, Theorem 5.1, explicitly proves that a perfect rational cuboid's body diagonal is neither a prime power nor a product of two primes. M-110 combines the prime-power exclusion with M-108/M-109. The diagonal theorem is prior art; the lower bound on (omega(N_{m odd})) is the repository's conditional composition. |
| M-111: inert (7mod8) parity in the exceptional fifth-half pair | **Elementary arithmetic known; cross-coordinate placement not located** | For any primitive Pythagorean triple, the odd/even leg-square difference is (1mod8), its odd prime divisors are (pm1mod8), and the parity of its (7mod8) prime exponents follows from its sign. This is a direct quadratic-reciprocity consequence, not a new standalone theorem. The identification of the orientation-sensitive parity with the exceptional fifth elliptic-half weighted pair is a repository-specific coordinate synthesis; no exact match was located. |
| M-112: (N_1^3N_2^5midmathcal P) | **Derived valuation corollary; exact packaging not located** | The exponents (3r) and (3r-s) follow directly from M-83's weighted profile. The exponent lower bounds are not independent of M-83. Plick's (5^4) theorem is a different divisibility budget on the seven ordinary cuboid segments and should be compared, not conflated, with this six-normalized-leg product. |
| M-113: two-prime star concentration | **Elementary conditional pigeonhole synthesis** | Follows from M-110 and the four leader factors. No separate novelty claim is warranted; the useful content is the explicit normalized-leg gcd translation. |
| M-114: four-star valuation decoder | **No exact match located; compression of M-83** | The profiles ((3r,r,r,r)) and ((3r-s,r+s,r-s,r-s)) are obtained by summing the three incident M-83 leg valuations. The four-coordinate decoder is a useful exact compression, but is not independent of M-83 and should be labelled a repository-derived decoder pending a broader priority search. |
| M-115: five-prime common core in all four stars | **Conditional composition; no independent novelty claim** | This is precisely M-110's prime count transported through M-114's divisibility. It does not improve the five-prime lower bound and is not a new prime-count theorem. |

## Primary sources read or inspected

### Ivan Korec (1992)

Ivan Korec, “Lower bounds for perfect rational cuboids,” *Mathematica Slovaca* 42 (1992), no. 5, 565–582. [Journal record](https://dml.cz/handle/10338.dmlcz/132903) · [Full PDF](https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf).

Read the primary PDF. Lemma 2.1 proves every prime divisor of the primitive body diagonal is (1mod4). Theorem 5.1 (p. 579) proves the body diagonal is neither a prime power nor a product of two primes; the prime-power argument is explicit, while the second assertion follows from Lemma 3.5(ix). The paper also develops Gaussian-integer factorizations and simultaneous allocation of a selected body-diagonal prime across the three right triangles (Theorems 3.1–3.3). These are prior art for split-prime support and coordinated Gaussian allocation. M-110 uses Theorem 5.1 directly; it does not claim it as new.

### Thomas A. Plick (2017)

Thomas A. Plick, “A New Constraint on Perfect Cuboids,” *INTEGERS* 17 (2017), Article A3. [Full PDF](https://math.colgate.edu/~integers/r3/r3.pdf).

Read the primary paper. Theorem 1 proves that one of the seven segment lengths is divisible by 25, and among the other six either one more is divisible by 25 or two are divisible by 5. Corollary 1 gives (5^4) dividing the product of all seven segment lengths. The proof is a modulo-125 argument propagated through all four cuboid equations. This is prior art for a global 5-adic segment-divisibility constraint. It does not, as stated, identify which of the six physical pairwise-gcd atoms contains 5 or provide the repository's E1 normalization signatures.

### William Paulsen and Graham West (2022)

William Paulsen and Graham West, “On perfect cuboids and CN-elliptic curves,” *Houston Journal of Mathematics* 48 (2022), no. 2, 227–240, 227–240. [Journal abstract](https://math.uh.edu/~hjm/Vol48-2.html) · [PDF](https://www.math.uh.edu/~hjm/restricted/pdf48%282%29/01paulsen.pdf).

The journal abstract was reviewed; the primary PDF was not successfully retrieved in this pass, so no full-paper equivalence claim is made. The abstract reports a common congruent-number condition for the three Heron angles of a derived cuboid, exclusion of rank-one congruent numbers, and bounded tests through 7500. This is relevant to M-76 and the derived-triangle context, but the abstract does not establish the same six-leg valuation-star identities.

### Roberts (2010)

Tim S. Roberts, “Some constraints on the existence of a perfect cuboid,” *Australian Mathematical Society Gazette* 37 (2010), 29–31. [Primary PDF](https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf).

The existing repository prior-art note records the paper's modular proofs that some edge is divisible by 7 and by 19, and its derived-triangle proof that all prime divisors of the primitive space diagonal are (1mod4). This is prior art for modular edge restrictions and use of the three derived triangles, but not the exact normalized (K_4) star statement.

### René Peschmann (2026), master tuples and E1

René Peschmann, “A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers,” arXiv:2604.28072. [Primary source](https://arxiv.org/abs/2604.28072).

Primary HTML was reviewed. Theorem 2.4 gives the complete master-tuple parametrization of primitive Euler bricks. The paper's master norm and factorization (f_1=R L), together with its signed Gaussian gcd factors, are direct prior art for the master/E1 architecture. Its 1,072 fiber exclusions are bounded in (max(m,n)le100), not global.

René Peschmann, “Odd-exponent blockers and a Mordell-Weil construction of Euler bricks,” arXiv:2605.00573. [Primary source](https://arxiv.org/abs/2605.00573).

Primary HTML was reviewed, especially §§4.1–4.5. Conjecture 4.1 (universal exponent-one blocker) and Conjecture 4.14 (E1) are explicitly conjectures, verified only on the reported finite dataset of 151,575 fully factored Master-Hits (with related finite checks). Proposition 4.10 gives a p-adic asymmetry: unequal valuations of the two summands force an even valuation of (f_1); odd blockers require equal valuations and cancellation. Proposition 4.21 proves disjoint support of the two signed Gaussian gcds. These results overlap the repository's E1 and Gaussian-channel setup. They do not, in the reviewed statements, identify the repository's physical (q_A,q_B,q_C) atoms or prove (gcd(R,L)=q_Bq_C) in those physical coordinates.

## Important scope and priority cautions

1. **“No exact match located” is not “proved novel.”** The search covered the repository's cited primary sources and targeted searches of perfect-cuboid, Pythagorean, Gaussian-integer, congruent-number, and valuation terminology. It is not an exhaustive survey of every paper, thesis, language, or unpublished manuscript.
2. Plick's seven segment lengths are not the six normalized legs (L_{XY}). His (5^4) product theorem and M-112's (N_1^3N_2^5midmathcal P) concern different integers.
3. Korec's three body-diagonal Gaussian allocations are prior art. The repository's candidate distinction is the physical (K_4) gcd-atom normalization and the leader-star support map, not simultaneous Gaussian factorization itself.
4. Peschmann's (f_1=RL), canonical gcd extraction, disjoint signed Gaussian gcd channels, and E1 conjecture are prior art. The candidate distinction in M-106 is the exact physical-atom common-content identification and its valuation refinement.
5. M-107, M-112, and M-114 are algebraic consequences of M-83; M-113 and M-115 are short compositions of earlier claims. They should not be advertised as independent discoveries.
6. M-108 and M-110 remain conditional on M-80 as currently recorded. Korec's Theorem 5.1 is a published input, not a repository theorem.
7. This audit does not alter the open status of the unrestricted perfect-cuboid problem.

## Database integration

The corresponding machine-readable literature assessments are attached to M-75, M-80, M-83, and M-106–M-115 in `research/claims.json`. Source provenance and primary-paper review notes are recorded in `research/sources.json`. The canonical file catalog and status page link to this audit.


## E1 parameter-product gcd law (new exact cross-content constraint)

The new note `E1_PARAMETER_PRODUCT_GCD_CONSTRAINT_2026-12-10.md` proves that any hypothetical perfect cuboid in the standard master-tuple coordinates, with (S^2=f_1), satisfies
\[
\boxed{\gcd(S,abmn)=q_Bq_C.}
\]
Equivalently, (q_Bq_C) is the full prime-power content shared by the space-diagonal norm root and the product of all four Euclid parameters. The proof uses the complementary identity
\[
f_1=(W_1W_2)^2-(V_1V_2)^2
]
to form the integer Pythagorean triple ((S,V_1V_2,W_1W_2)), together with the exact cross-gcd (gcd(W_1W_2,V_1V_2)=q_Bq_C).

**Literature comparison:** Peschmann, arXiv:2605.00573, Lemma 4.13 and Conjecture 4.14, is direct prior art for (f_1), its canonical coprime sum-of-squares decomposition, and the E1 conjecture. Cipollini, arXiv:2609.14526, is prior art for the same master-tuple reduction and genus-five/Kummer bounded-fiber method. I inspected the relevant primary-text sections and searched for the exact (gcd(sqrt{f_1},abmn)) / (W_1W_2,V_1V_2) formulation; I did not find this parameter-product gcd identity stated there. The result is a narrow exact coordinate crosswalk derived from known ingredients, not an independent E1 obstruction or an absolute priority claim.

It is important not to overstate the result: the identity is a corollary of the existing E1 product-and-sum reformulation (M-45) plus the exact common-content theorem (M-44). It sharpens their prime-power interpretation but does not prove E1 false. The universal E1 conjecture and unrestricted perfect-cuboid problem remain open.
