# René Peschmann's perfect-cuboid programme: three-paper synthesis and reproducibility/code audit

**Date:** 2026-12-10  
**Scope:** one-pass review of the three Peschmann perfect-cuboid papers listed on the author's research page, their arXiv primary texts, the public companion repository `renpe/euler-brick-obstructions`, selected supporting scripts and READMEs, and the repository's existing crosswalks. This note is a literature synthesis and audit map, not a new cuboid theorem.

## 0. Corpus and scope of review

The author's research page lists three Euler-brick/perfect-cuboid publications:
1. *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328 (Paper 1).
2. *Exponent-one blockers and a Mordell-Weil construction of Euler bricks*, arXiv:2605.00573 (Paper 2; the HTML heading uses the alternate wording "Odd-exponent blockers...").
3. *A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers*, arXiv:2604.28072 (Paper 3).

The companion GitHub repository says its three subdirectories correspond to these three papers. I inspected the top-level and per-paper READMEs, selected core analysis/generation scripts, and the published tree. I did not download the multi-gigabyte PostgreSQL dump, the 90 MB ZIP companion package belonging to Cipollini, or independently rebuild Sage/PARI computations. The off-repository database and factorization artifacts therefore remain external evidence, not locally replayed evidence.

## 1. Programme overview: three different layers

Peschmann's papers form a coherent programme but answer three different questions.

| Paper | Mathematical layer | Main output | Logical status |
|---|---|---|---|
| 1 / 2604.09328 | Global quartic/genus-three/elliptic quotient reduction | Necessary geometric model; Kummer-character and 2-descent exclusions | Several unconditional lemmas, but residual descent classes remain |
| 3 / 2604.28072 | Fixed `(m,n)` genus-three fibers | Every primitive Euler brick has a master tuple; 1,072 fibers excluded | Theorem on each of 1,072 explicit fibers, not all fibers |
| 2 / 2605.00573 | Global master-hit variety, arithmetic data, elliptic fibration | 1,284,670 Master-Hits generated; blocker and E1 conjectures | Exact generator correctness and finite checks; universal blocker/E1 remain conjectural |

Paper numbering follows the companion repository, not arXiv chronology: Paper 3 was submitted before Paper 2. Paper 3 strengthens Paper 1's one-way implication by proving a complete master-tuple parametrisation theorem. Paper 2 is a large computational/structural programme on the master-hit variety and is logically orthogonal to the fixed-fiber rank-zero proof.

## 2. Paper 1 — quartic pair, genus three, elliptic quotients, Kummer character

Primary source: https://arxiv.org/abs/2604.09328

### 2.1 Exact reduction

Starting with two primitive Euclid pairs
```
U1=a^2-b^2, V1=2ab, W1=a^2+b^2
U2=m^2-n^2, V2=2mn, W2=m^2+n^2,
```
the edge construction (up to common rational scale) is
```
e1=U1 U2, e2=V1 U2, e3=U1 V2,
```
with two face diagonals automatic. The remaining third-face-diagonal and body-diagonal square conditions are respectively
```
M = (V1 U2)^2 + (U1 V2)^2 = square,
f1 = (W1 U2)^2 + (U1 V2)^2 = square.
```
The paper also gives an equivalent symmetric quartic pair in a conic parameter `lambda`. Its product is
```
f1 f2 = lambda^8 + A lambda^4 + 1,
A = 2 - 4 c^2,
c = (s^4 - 6s^2 + 1)/(1+s^2)^2, s=a/b.
```
A perfect cuboid therefore gives a non-degenerate rational point on the genus-three curve
`C_A: w^2=lambda^8+A lambda^4+1`. Paper 1 does not prove the converse at this stage for arbitrary points; it gives a necessary curve point from a cuboid.

### 2.2 Elliptic quotient decomposition

The genus-three curve has a Klein-four group of involutions and three genus-one quotients:
- `E_A: y^2=(x+A)(x-2)(x+2)`;
- `E'_A: u^2=eta^4-4 eta^2+(A+2)`;
- `E''_A: v^2=sigma^4+4 sigma^2+(A+2)`.

Kani–Rosen gives the Jacobian decomposition up to isogeny
`Jac(C_A) ~ E_A x E'_A x E''_A`.
The three quotient factors are the genus-three analogue of the three-face/three-character decomposition; they should not be conflated with Cipollini's later genus-five curve or its four elliptic quotients.

### 2.3 Kummer character

On `E_A), Peschmann uses
```
f(P)=2y/((x-2)(x+2)),
div(f)=(T1)-(T2)-(T3)+(O),
f(P)^2 = 4(x+A)/(x^2-4).
```
A non-degenerate rational point on `C_A) is equivalent to an elliptic point for which `f(P)` is a nonzero rational square other than 1. The Kummer character is nontrivial on two of the rational 2-torsion points, trivial on the third, and nontrivial on every rational 4-torsion point. The divisor proof is a useful template for the repository's divisor-pullback programme: the divisor of a rational function controls its translation character.

### 2.4 2-descent exclusions and remaining gap

The 2-descent classes `(delta_1,delta_2,delta_3)` satisfy:
- if `delta_3=1`, then `f(P)` has square class 2 and cannot be a rational square;
- if an odd prime divides `delta_3`, it must divide `delta_1` or `delta_2`.

The paper explicitly leaves residual descent classes. It reports computational checks through parameter bounds 1,000, 175,418 modular-lattice points with no candidates, and blocker-prime statistics for the product obstruction; these are finite evidence, not universal exclusions. It reports 42 rank-zero specialisations of `E_A` and 54 of `E'_A` in the companion rank evidence, not a generic-rank theorem.

### 2.5 Relevance to this repository

The most promising precise crosswalk is between Peschmann's `delta_i` squarefree support and the six physical gcd atoms. The curves and coordinates are different, so a direct identification is not justified. The repository's existing `LITERATURE_SYNTHESIS_MASTER_TUPLE_DESCENT_SYMMETRY_2026-12-10.md` already flags this as a candidate incidence layer. The divisor of `f` suggests a geometric approach: pull back atom-support functions to the elliptic/genus-three model and compare divisor classes, rather than merely comparing parity tables.

## 3. Paper 3 — master-tuple completeness and 1,072 fiber exclusions

Primary source: https://arxiv.org/abs/2604.28072

### 3.1 Master-tuple reduction theorem

For a primitive Euler brick, exactly one edge is odd. Designate it `X`; the two primitive Pythagorean triples containing `X` uniquely determine two coprime, opposite-parity Euclid pairs `(a,b)` and `(m,n)`, up to the stated partner-label swap. With
```
g = gcd(U1,U2),
X = U1 U2/g, Y=V1 U2/g, Z=U1 V2/g,
```
the remaining face diagonal is exactly the Master condition `M=square`. This is a completeness theorem for primitive Euler bricks, not just a convenient family. It closes the scope caveat in Paper 2's own discussion: Paper 2 alone says it does not claim the converse from its parametrisation, while Paper 3 separately proves every primitive brick has a master tuple.

### 3.2 Gaussian signed gcds and the body-diagonal factor

Define
```
A+=am+bn, B+=an+bm,
A-=am-bn, B-=an-bm,
g+ = gcd(A+,B+), g- = gcd(A-,B-).
```
Paper 3 proves
`g+ g- = gcd(U1,U2)` and `gcd(g+,g-)=1`.
The body-diagonal norm `f1` factors into two Brahmagupta sums of squares `R L`, with `g+^2|R` and `g-^2|L`. This is exactly the Gaussian signed-channel architecture later used in the repository's M-41/M-42/M-44 work. The repository's further identity `gcd(R,L)=q_B q_C` and its q_A torsion-sign placement are additional cross-coordinate refinements, not statements to attribute to Peschmann.

### 3.3 Fixed-fiber genus-three geometry

Fix `(m,n)). The master condition defines a genus-one quartic; adjoining the body-diagonal square gives a genus-three fiber `H_{m,n}`. Its Jacobian decomposes up to isogeny into three elliptic factors `E_PQ x E_uV x E_3`, matching the three involutions `t -> -t`, `t -> 1/t`, and `t -> -1/t`.

The torsion-intersection idea is simple and strong: if one elliptic quotient has rank zero, its rational points are finite torsion; the rational points of the genus-three curve inject into the quotient's finite rational points with fibers of size at most two, adjusted for rational ramification. An explicit lift count can then show that only the eight degenerate/trivial points occur. Rank zero is certified either by a sharp PARI `ellrank` interval or by a nonzero exact modular-symbol value `L(E,1)/Omega_E` for a semistable curve, combined with modularity and Kolyvagin.

### 3.4 Exact bounded result

The paper checks all 2,040 coprime opposite-parity `(m,n)` pairs with `max(m,n)<=100`; 1,072 satisfy one of its rank/torsion/lift-count cases:
- 827 use `E_3` with rank zero and torsion order 4;
- 245 use `E_uV` with rank zero and torsion order 8, plus an explicit exclusion of the extra affine torsion lifts;
- the torsion-order-6 `E_uV` case is not encountered in the scan.

This is an unconditional exclusion on those 1,072 entire fibers (all rational `(a,b)` specialisations on each), not merely a bounded search over `a,b`. The remaining 968 fibers are not solved by Paper 3. The paper distinguishes persistently ambiguous rank cases from hard fibers where all three factors have rank at least one; ordinary Chabauty applies only if total Jacobian rank is below genus 3, and the authors identify quadratic Chabauty as a natural next direction.

### 3.5 Later completion by Cipollini

Cipollini's arXiv:2609.14526 reports elimination of the complementary 968 fibers, giving all 2,040 fibers with `max(m,n)<=100`. This is still bounded in the outer `(m,n)` parameters. Do not attribute the 968-fiber completion to Peschmann; Peschmann supplied the first 1,072.

## 4. Paper 2 — Master-Hit data, elliptic fibration, blocker and E1 conjectures

Primary source: https://arxiv.org/abs/2605.00573

### 4.1 Master-Hit variety and Mordell–Weil generation

For fixed coprime opposite-parity `(m,n)`, the master condition is a genus-one quartic
```
H_mn: s^2 = V2^2 t^4 + (4U2^2-2V2^2)t^2 + V2^2,
t=a/b.
```
It has a rational point at `(0,V2)`, hence is an elliptic curve after a quartic-to-Weierstrass transformation. Peschmann constructs a rational function `tau` on the Weierstrass model that recovers `t^2`; rational points with positive-square `tau) lift to admissible Euclid pairs after exact positivity/parity/coprimality and master-square checks.

The database contains 1,284,670 Master-Hits: 61,829 classical hits plus 1,222,841 generated by Mordell–Weil combinations over 411 fibres. The generator is a search method with a bounded scalar/height exploration; its correctness theorem says every emitted tuple is a Master-Hit. It does not claim to enumerate every rational point or every Master-Hit.

The paper reports several fibres with at least five independent generators found. These are rigorous lower bounds on rank, not exact rank-5 claims. It reports that the Mordell–Weil generator contributes 95.2% of database records.

### 4.2 The exponent-one blocker conjecture

For each Master-Hit,
`f1=(W1 U2)^2+(U1 V2)^2`.
A blocker is a prime `ell` with `v_ell(f1)=1` and coprime to all 29 canonical parameter expressions. This is explicitly **Conjecture 4.1**, not a theorem. It is verified on the 151,575 Master-Hits whose `f1` is fully factored. The paper gives counterexamples to natural strengthenings: the largest outside-parameter prime need not be the blocker, and the weaker/stronger variants are not interchangeable.

Paper 2's Proposition 4.10 is an important exact local fact. If
`alpha_p=v_p(W1 U2)` and `beta_p=v_p(U1 V2)`, then when `alpha_p != beta_p`,
`v_p(f1)=2 min(alpha_p,beta_p)`.
Thus an odd-exponent blocker can occur only in the equal-valuation cancellation case. If the two valuations are equal, only a lower bound is automatic; cancellation must be studied. For coprime sums of two squares, odd-exponent primes must split in `Z[i]`, so they are `1 mod 4`. The paper reports no `v_5(f1)=1` among the finite factored records, explicitly as an empirical observation, not a theorem.

### 4.3 Canonical decomposition and E1

Let
`g0=gcd(W1 U2,U1 V2)`, and write
`f1=g0^2(xi^2+eta^2)` with `gcd(xi,eta)=1`.
This is Lemma 4.13. E1 (Conjecture 4.14) says `xi^2+eta^2` is never a square for any Master-Hit. It is equivalent to saying the coprime pair `(xi,eta)` is never a Pythagorean leg pair. E1 implies the basis blocker existence conjecture and would rule out every perfect cuboid once combined with Paper 3's master-tuple completeness theorem.

The paper explicitly describes where its proof strategy stalls: combining the Master condition with hypothetical pythagoreity gives two coupled Gaussian-square identities, but a uniform height/discriminant estimate on `E_mn` is missing. This is the cleanest single global target in Peschmann's programme, but it remains open.

### 4.4 Gaussian anatomy and invisible square factors

The two signed Gaussian gcds
`g_+=gcd(am+bn,an+bm)` and
`g_-=gcd(am-bn,an-bm)`
have disjoint prime supports. Their squares divide `f1`. The canonical `g0) gcd also square-divides `f1`. Empirically, among exponent-two prime occurrences, the paper reports 27.1% visible in one of the signed Gaussian gcds, 55.2% visible in `g0`, and about 45% as symmetric Gaussian primes invisible in all three gcd expressions. This is a key warning: gcd extraction does not account for every square factor of the Gaussian norm.

The paper identifies twelve empirical square-extracting formulas. The repository's exact M-41 factorisation of the two signed Gaussian gcds into four signed gcd channels, and M-44's `gcd(R,L)=q_B q_C`, are valuable refinements. They still do not prove E1 because the residual squarefree norm can remain nontrivial.

### 4.5 Further empirical structural conjecture

Paper 2 reports that all 272 single-blocker hits in the fully factored data are strictly semi-scaled: exactly one of `g_+,g_-` exceeds 1. It states this as Conjecture 6.2; no converse is claimed. The repository has an exact finite audit script. Treat the single-blocker/semi-scaled implication as empirical conjecture, not as a theorem.

## 5. Companion code and data audit

Public code: https://github.com/renpe/euler-brick-obstructions

### 5.1 What is present

- `paper1/`: genus-three model, Kummer-character computations, rank evidence, modular search, blocker statistics, product-square search.
- `paper2/`: PostgreSQL schema/helpers, Mordell–Weil fibre worker and dispatcher, rank scans, factorization pipeline, exact database checks for Master-Hit records, blocker counts and perfect-cuboid checks.
- `paper3/`: rank/torsion/lift-count and genus-three Chabauty/quotient scripts, including dead-end explorations, with `proven_fibers.csv` and `scan_full_M100.jsonl`.

### 5.2 Reproducibility boundaries

1. The Paper 2 README says the public DB has 1,284,670 records and 151,575 fully factored records, but the database dump, factorization logs and some scan artifacts are hosted off-repository. The public scripts can rebuild them, but that is a substantial PostgreSQL/Sage/PARI/YAFU/CADO computation, not a quick standalone test.
2. The Mordell–Weil generator's `E.gens(proof=False)` and bounded combinations generate valid points/hits after exact checks. The worker's discovered generators and scan bounds do not establish that all rational points have been found.
3. `perfect_check.py` and `validate_xyz.py` are exact finite-database integrity checks. They verify only the records present in the database.
4. `theorem_check.py` has a potentially misleading docstring calling the blocker result “Theorem 4.1”. In the paper, §4.1 is explicitly **Conjecture 4.1**. The script only checks that `num_blockers=0` is absent among currently fully factored DB records; it cannot prove the universal conjecture. This is a documentation/interpretation mismatch, not a mathematical counterexample.
5. The old `paper3/analysis/cuboid_torsion_intersect.sage` describes itself as rigorous but explicitly obtains quotient-parameter points by brute-force rational enumeration with a fixed bound 100. That routine alone cannot certify that all rational torsion lifts have been found. The later full torsion/lift-count scripts and manuscript theorem are the relevant proof pipeline; do not cite the bounded brute-force helper as the completeness certificate.
6. `paper3/README.md` still describes a 117-fiber result at `M_MAX=50`, while the arXiv paper and newer data/scripts report 1,072 fibers through `M_MAX=100`. The README is a stale snapshot, not the current theorem statement.
7. The Paper 1 `product_square_check.py` is a finite search helper; its default bound is 80 even though a larger bound can be passed as an argument. It must not be mistaken for the symbolic genus-three/Kummer proof. Likewise, the Paper 1 script called `sage_blocker_primes.sage` studies blockers of the product `f1*f2`; these are not the same as Paper 2's parameter-coprime exponent-one blockers of `f1`.
8. One Paper 2 Sage worker contains a hard-coded database connection string. This is an operational hygiene issue in the public code; avoid copying its credentials/configuration into local notes or tools. The README also documents environment-based configuration, so the hard-coded worker connection should be replaced by the shared configuration helper before reuse.

### 5.3 Scope labels to preserve

- Paper 1's Kummer and 2-descent lemmas are unconditional within their stated curve/function-field scope; residual rational-point classes remain.
- Paper 2's generator correctness is a theorem about emitted records; universal blocker and E1 are conjectures; non-square checks are finite.
- Paper 3's 1,072 fiber exclusions are unconditional on the listed fibers; they are not a global theorem.
- Cipollini's 968 complementary fiber exclusions complete the `m<=100` outer range, not the unbounded `(m,n)` range.

## 6. Crosswalk to the repository's current discoveries

| Peschmann structure | Repository connection | What is genuinely additional / unresolved |
|---|---|---|
| `g_+ g_- = gcd(U1,U2)`, coprime signed channels | M-04, M-41 and the Gaussian signed-channel audit | M-41 resolves the four signed gcd factors and q_A torsion sign |
| `f1=R L), `g_+^2|R`, `g_-^2|L` | M-39, M-40, M-44 nested Gaussian and Brahmagupta split | M-44 proves `gcd(R,L)=q_Bq_C`; q_A sign selects the Gaussian channel |
| E1: coprime residual norm `xi^2+eta^2` nonsquare | M-44 and M-45 | M-45's coprime parameter system is a descent attempt, not a proof; remaining coupling with Master quartic |
| Equal-valuation cancellation required for odd blockers | M-32/M-35 weighted torsion valuation and signed residue character | Do not identify parameter-coprime blocker primes with physical primes `p|N` |
| Genus-three `C_A` and `delta_i` 2-descent | six-atom matrix, M-22, derived-triangle square classes | Need an actual rational map/divisor pullback to identify `delta_i` with atom characters |
| Three elliptic quotients of genus-three fiber | rank-two/Kummer-T and genus-five four-quotient work | Different curves, different quotient maps, and different descent levels; no automatic equivalence |
| Mordell–Weil fibration of master-hit quartic | M-45 and E1 coprime parameter descent | Potential source of uniform height bounds; no all-fiber rank/height theorem |
| Empirical blocker database | repository's prime-local regressions and Gaussian channel controls | Database is a powerful test bed, not a proof of universal blocker/E1 |

## 7. Highest-value questions now exposed

1. **E1 plus the master quartic:** turn the two coupled Gaussian-square identities in Paper 2 §4.6 into a uniform height/discriminant inequality on `E_{m,n}`. M-45 is a more normalized starting point, but it must retain the master-quartic condition.
2. **Atom-to-`delta_i` divisor pullback:** find a rational map from the master tuple / physical cuboid data to Peschmann's `E_A) or `C_A`, then compute divisors of the six atom functions. A mere F2 rank comparison is insufficient.
3. **Explain the symmetric Gaussian-prime residual:** approximately 45% of exponent-two occurrences in the Paper 2 dataset are not seen by `g0,g+,g-`. Can these residual square factors be expressed by a new ideal/gcd invariant or divisor class? This is a more specific target than simply adding more gcd selectors.
4. **Uniformize the fixed-fiber proof:** understand whether the three quotient ranks, torsion structures and lift counts have a structural distribution as `(m,n)` varies. The 1,072/2,040 result is strong but leaves a majority of fibers unresolved in Peschmann's paper.
5. **Audit companion certificates:** independently replay Paper 3's exact modular-symbol rank-zero certificates and torsion lift counts, and inspect the off-repository data/checksums. The old brute-force scripts should be separated from proof-producing scripts in any local reproduction.
6. **Use the complete master-tuple theorem correctly:** Paper 3 supplies the all-primitive-brick coverage needed to make E1 a global target. Paper 2's own parameterization paragraph should not be read in isolation as establishing that coverage.

## 8. Primary sources and companion materials

- Peschmann, Paper 1: https://arxiv.org/abs/2604.09328
- Peschmann, Paper 3: https://arxiv.org/abs/2604.28072
- Peschmann, Paper 2: https://arxiv.org/abs/2605.00573
- Author research/data page: https://renepeschmann.de/research
- Companion code: https://github.com/renpe/euler-brick-obstructions
- Cipollini, complementary 968 fibers: https://arxiv.org/abs/2609.14526

**Conclusion:** Peschmann's strongest global target is E1, but it remains conjectural. His strongest proved cuboid result is complete master-tuple coverage plus 1,072 unconditional fixed-fiber exclusions; Cipollini completes the remaining 968 fibers only for `max(m,n)<=100`. The repository has already developed meaningful exact refinements of his Gaussian gcd/E1 architecture, especially M-41 through M-45. The main unresolved bridges are the residual Gaussian norm, the genus-three `delta_i` divisor pullback, and a uniform argument beyond fixed fibers.
