# Further literature review: Sharipov–Ramsden, de Grey–Gibbs–Helm, and the 2026 AMRAL preprints

**Date:** 2026-12-10  
**Branch:** `research/internet-update-2026-12-09`  
**Scope:** A second keyword sweep across symmetric polynomial reductions, inverse problems, cuboid conjectures, squarefree-part/near-cuboid families, elliptic rank filters, Gaussian hypotenuse factorization, and machine-assisted search/recomputation.

## Access and source-quality statement

- **Sharipov, “Perfect cuboids and multisymmetric polynomials” (2012):** full 12-page arXiv PDF read.
- **Ramsden–Sharipov, “Inverse problems associated with perfect cuboids” (2012):** full arXiv PDF read.
- **Sharipov, “A note on the second cuboid conjecture. Part I” (2012):** full 34-page PDF read.
- **Sharipov, “Perfect cuboids and irreducible polynomials” (2012):** full Russian journal PDF read; the English abstract and bibliographic record were cross-checked.
- **Sharipov, “Asymptotic approach…” (2015):** bibliographic record and abstract checked; the journal PDF was located, but the mathematical argument was not fully audited in this pass.
- **Sharipov, “Symmetry-Based Approach…” (2018/2021):** journal/review bibliographic record and abstract checked; not treated as a new theorem source because it is a survey of the author's and Ramsden's S3 programme.
- **de Grey–Gibbs–Helm (2024), “Novel required properties of, and efficient algorithms to seek, perfect cuboids”:** full arXiv HTML text read through the definitions, plinth/picture-frame reductions, BPC classification, elliptic curves, aspect-ratio theorems, explicit edge-cuboid families, numerical results and conclusions.
- **AMRAL 2026 preprints (version 0.1, November 2026):** overview, body-diagonal factorization, search-to-10^12 and fixed-slice pages and Markdown papers inspected. These are self-hosted research-lab preprints whose own contribution statements explicitly identify AI-generated research/recomputation roles. Their reported independent recomputation is an internal/lab process, not external peer review. Record as provisional literature and do not promote their claims to peer-reviewed theorem status without an independent mathematical/code audit.

## 1. Sharipov's S3/multisymmetric reduction programme

### 1.1 “Perfect cuboids and multisymmetric polynomials” (arXiv:1205.3135, 2012)

Sharipov starts with the seven cuboid quantities and the six equations that express the three face-Pythagorean relations together with the body-diagonal completion. The natural action of (S_3) permutes the three edge/face-diagonal coordinate pairs while fixing the body diagonal. The paper applies the multisymmetric invariant ring to factor the equation system relative to this action.

This is not merely a general symmetry observation: it is an explicit polynomial reduction of the cuboid equations into invariant/factor equations. The paper is direct prior art for:
- treating edge/face-diagonal data as an (S_3)-orbit;
- deriving polynomial invariants and factor equations from the full cuboid system;
- any claim that the symmetry reduction of the three edge/face channels is new.

It does **not** introduce the repository's six physical pairwise-gcd atoms, K4 support incidence, atom-valued parity observations, or the M-22 six-observation inverse. A possible genuinely distinct repository task is to prove that the physical-atom observation map is equivariant under this (S_3) action and determine its orbit stabilizers. Until that is done, M-22 should be described as an application-specific decoder, not a new symmetry theory.

### 1.2 Ramsden–Sharipov, “Inverse problems associated with perfect cuboids” (arXiv:1207.6764, 2012)

The paper explains the eight multisymmetric factor equations and states a positive-coordinate converse: positive integer/rational solutions of the factor system recover solutions of the original cuboid equations. It then transforms the factor equations to E-form and formulates polynomial inverse problems.

This is prior art for:
- factor-system reformulations of the perfect-cuboid equations;
- inverse reconstruction of cuboid variables from invariant/factor data;
- polynomial solvability and parametrization in the S3-invariant framework.

It does not supply a gcd-atom support matrix or a physical-atom-to-Kummer map. Any novelty claim for M-77 must therefore identify exactly what the physical six-observation system adds beyond standard inverse reconstruction from the eight factor equations.

### 1.3 Sharipov's cuboid conjectures and polynomial reductions

Sharipov's 2012 work describes a four-parameter homogeneous degree-12 Diophantine equation in parameters (a,b,c,u), with the exact equivalence domain
[
a,b,u<c,qquad (a+c)(b+c)>2c^2.
]
The variables (a,b,c,u) are auxiliary parameters, not the cuboid edges or diagonals. The associated first, second and third cuboid conjectures assert irreducibility of specialized polynomials (degrees 8, 10 and 12 in the relevant cases). The irreducibility statements are conjectural; finite verification for roughly 10,000 parameter choices is not a proof. The second-conjecture note derives structural consequences from a hypothetical integer root and proves exclusions for selected parameter values, not the universal conjecture.

The 2015 asymptotic paper applies asymptotic inequalities to a characteristic equation in the second-conjecture branch to narrow parameter ranges and accelerate searches. It is a conditional parameter-domain/search refinement, not a global theorem. The 2021 symmetry-based article surveys this broader Sharipov–Ramsden programme.

**Repository consequence:** auxiliary polynomial parametrizations, symmetry reductions, and inverse-factor-equation approaches are already well represented in the literature. They do not invalidate the repository's physical gcd identities, but they mean any claim that the master-tuple or atom equations are a novel *general* parameterization must be narrowly stated and compared against Sharipov's exact parameter domains.

## 2. de Grey–Gibbs–Helm (2024): perfect plinths, squarefree parts, BPCs and elliptic filters

**Bibliography:** Aubrey de Grey, Philip Gibbs and Louie Helm, arXiv:2401.06784 (2024), *Novel required properties of, and efficient algorithms to seek, perfect cuboids*.

The paper is a substantial, relevant source, not just a search note.

### 2.1 Perfect plinths and perfect picture frames

An isosceles trapezium with parallel sides (b,c), sloping side (a), and diagonal (d) satisfies (d^2-a^2=bc). Scaling the two parallel sides by (i^2,j^2) and the sloping side by (ij) preserves integrality of the trapezium diagonals. The authors use this to generate infinite families of perfect plinths and reduce the cuboid case to a “perfect picture frame” with a square condition on the product of two parallel sides.

Their picture-frame parameterization gives a perfect cuboid exactly when five quantities are all squares:
[
ln,quad k^2+l^2,quad k^2+ln,quad k^2+n^2,quad l^2-ln.
]
This is a new global reduction/search coordinate system in that paper, not a proof that a cuboid exists.

### 2.2 Bi-perfect cuboids and squarefree-part partition

They define the squarefree part (SFP) of an integer as the integer after removing its largest square divisor. A bi-perfect cuboid (BPC) is one where the seven squared inter-vertex distances split into two squarefree-part classes: some are squares and all remaining ones share a common SFP. They classify the cases by the number of non-square distances:
- 0-BPC: perfect cuboid;
- 1-BPC: the three familiar near-perfect types (Euler brick, face cuboid, edge cuboid);
- 2-BPC: six subclasses;
- 3-BPC: two surviving subtypes, face-BPC and internal-rectangle-BPC.

The authors explicitly note that the six 2-BPC subclasses yielded no small examples in their bounded searches, but do not prove nonexistence.

### 2.3 Elliptic curves and aspect-ratio exclusions

The product of all seven squared distances of a perfect cuboid is a square. For selected BPC subtypes, this produces cubic elliptic curves. The paper defines face curves EF1–EF4 and internal-rectangle curves EI1–EI4. A rank-zero result for the appropriate curve(s) excludes the corresponding Pythagorean aspect ratio from a perfect cuboid. This is a precise theorem schema: for a given Pythagorean ratio ((p^2-q^2):2pq), specified elliptic ranks being zero rules out that ratio as a face or internal rectangle.

For (ple 1000), the authors report 202,861 admissible Pythagorean parameter pairs, excluding 115,637 ratios as faces and 33,614 as internal rectangles. They report 1,319 face-/internal-BPC examples from their elliptic-curve algorithm. These are finite computational results, not a positive-density theorem; the positive-density statement is explicitly speculation.

### 2.4 Parametric edge-cuboid families and torsion

The paper proves two families of edge cuboids with a prescribed Pythagorean aspect ratio. It also explains “cousin” F-BPC pairs through a torsion point on the relevant elliptic curve; the F-BPC and I-BPC curves have different torsion groups. This is direct prior art for the idea that torsion on elliptic curves can organize related near-cuboid families and parameter transformations.

The authors also identify a relationship between F-BPC cousin pairs and Leech pentacycles, but explicitly say the correspondence is not one-to-one and the broader implication is speculative.

### 2.5 Relevance to the repository

- M-75/M-76: squarefree-part stratification and elliptic rank restrictions are prior art. The repository's valuation support at individual gcd atoms is a different refinement, but novelty must be the atom-local pullback, not the SFP/rank framework.
- M-77: parameter reconstruction and use of Euclidean Pythagorean parameters are established. The six physical atom observation matrix remains application-specific.
- M-78: torsion groups and torsion-induced transformations on elliptic curves are prior art. This does not identify the Cipollini genus-five Kummer halves or their atom-indexed local fingerprints.
- M-79: common squarefree factors and elliptic torsion selectors are prior art in a nearby cuboid setting. Do not claim the general concept of a torsion selector is new; the candidate is the exact Gaussian gcd/physical-atom dictionary.
- M-81: no new global surface result from this paper.

## 3. AMRAL 2026 self-hosted recomputation/preprint line

The 2026 AMRAL pages describe a 123-file research programme and an independent recomputation tree. The overview states that the programme itself was generated collaboratively by a named research-lab author and ChatGPT models, and that the recomputation was performed by Claude models, with a separate lab review. The papers are version 0.1, self-hosted, and explicitly state that they do not resolve the perfect-cuboid problem. This is not a conventional peer-reviewed journal publication. The claims are worth recording because they overlap with Gaussian factorization and bounded computation, but should remain provisional until independently checked outside the lab.

### 3.1 Body-diagonal factorization and the (p^2q) frontier

The body-diagonal paper revisits Korec's theorem that a primitive perfect cuboid body diagonal (g) is neither a prime power nor a product of two primes. It uses Gaussian factorization (p=piarpi), common-hypotenuse representations (g^2=x^2+y^2), and the fact that the three even legs associated with a hypothetical cuboid must themselves form a Pythagorean relation.

For (g=p^2q), the paper lists seven nontrivial even-leg states with angles
[
alpha, 2alpha, eta, alpha+eta, alpha-eta, 2alpha+eta, 2alpha-eta,
]
and 105 candidate Pythagorean relations. Conjugating the Gaussian prime above (q) sends (eta) to (-eta), exchanges the (D/E) and (F/G) states, and partitions the relations into 57 conjugation orbits. A relation and its conjugate are different conditions on the parameter domain; both must be excluded to close an orbit.

The preprint reports 35 of 57 orbits closed (15 by elementary arguments and 20 by a 2-adic valuation gate), leaving 22 open orbits. It reports a scan through (p,qle20,000) with no internal Pythagorean triple among the seven legs. Its own recomputation found a missing near-hit in the source record and corrected three one-conjugate-only arguments by other methods. The 22 remaining orbits are explicitly unmeasured; this is not a proof that (g=p^2q) is impossible.

**Novelty consequence:** Gaussian-prime conjugation/orientation, allocation of sum-of-two-squares representations, and 2-adic valuation gates on body-diagonal factor states are now explicit nearby prior art. M-79 cannot claim those broad mechanisms as new. Its only plausible new content is a rigorously proved map from the repository's physical (q_A,q_B,q_C) gcd atoms to the E1 signed channels and then to these particular conjugate Gaussian states. The preprint does not provide that map.

### 3.2 Search to (10^{12})

The companion search paper reports an exhaustive search in body diagonal (gle10^{12}) and a second search in odd edge (le10^9). The overview explicitly says these lie inside Matson's already-published odd-edge lower bound (2.5	imes10^{13}). Thus this is a claimed independent recomputation and a measured-cost/search-kernel contribution, not a stronger lower bound than Matson's.

### 3.3 The fixed (448:1073) edge/body-diagonal slice

The third companion paper claims to exclude any perfect cuboid having an edge and body diagonal in ratio (448:1073), by mapping the slice to a genus-2 curve and using a Mordell–Weil sieve and quadratic Chabauty at 11. It explicitly says this is one fixed slice only, and that the method (Mordell–Weil sieve and quadratic Chabauty for bielliptic genus-2 curves) is established rather than new.

The overview/recomputation paper reports that the earlier research-programme quadratic-Chabauty series had errors (including a height normalization and missing division-polynomial factors) and that the recomputation corrected them. The fixed-slice paper says it has not yet been reviewed outside the lab. Treat the claimed slice theorem as an interesting, narrow, self-hosted preprint result—not as independently verified literature. No conclusion about other ratios follows.

## 4. Updated novelty boundary for M-75–M-81

| Family | New prior art in this sweep | What may remain candidate-new |
|---|---|---|
| M-75 | Sharipov's auxiliary parameter equations; de Grey–Gibbs–Helm SFP partition; Korec/AMRAL Gaussian factor-state allocation and local gates | Exact physical six-gcd-atom localization and its master/E1 pullback, provided it is not merely a restatement of SFP or Gaussian support |
| M-76 | Sharipov polynomial reductions; BPC elliptic rank filters; AMRAL's Gaussian conjugate states and 2-adic gate | Exact atom-indexed torsion-(T)/rank-two branch correspondence |
| M-77 | Sharipov's S3 multisymmetric factor equations and inverse reconstruction | Physical six-observation decoder only if its equivariant relation to the eight factor equations is proved and shown to add information |
| M-78 | de Grey–Gibbs–Helm torsion-organized BPC families; extensive elliptic rank methods | Physical atom support mapped to Cipollini's *specific* six-sum genus-five Kummer fingerprint |
| M-79 | Sharipov Gaussian-independent polynomial factorization; Korec/AMRAL Gaussian prime conjugation and orientation; BPC SFP/torsion selectors | Exact prime-power (q_B/q_C) physical-atom orientation map into Peschmann's E1 channels; no broad Gaussian orientation novelty |
| M-81 | No substantive new global surface prior art in this sweep; AMRAL slice is a fixed genus-2 curve, not a surface classification | No new Picard/atom bridge established |

## 5. Specific repository work suggested by this literature

1. Prove or disprove (S_3)-equivariance of the M-22 six-observation map. Write the induced permutation on ((u,v,e,q_A,q_B,q_C)), on the six observations, and on the reconstructed vector. Compare it with Sharipov's eight multisymmetric factor equations. This is a concrete way to establish whether M-22 adds a physical incidence invariant not present in the factor equations.
2. Compare de Grey–Gibbs–Helm's SFP classification against every repository squarefree-part and product-support claim. A squarefree-part identity is not new merely because it is written in atom coordinates; the atom decomposition must yield additional local information.
3. For M-79, compare the repository's (q_B,q_C) selector directly against the AMRAL (smapsto-s) conjugation (Dleftrightarrow E,Fleftrightarrow G). State exactly what extra information the physical gcd atoms contribute beyond choosing a Gaussian prime orientation.
4. Treat AMRAL's 22 (p^2q) orbits as a possible testbed, not as a closed theorem. No map from those seven states to the repository's six physical atoms has been established.
5. Do not incorporate AMRAL's (gle10^{12}) search as a stronger bound than Matson; record it as an internal independent recomputation only. Keep the (448:1073) slice result explicitly provisional pending outside replication.

## Primary sources and access

- Sharipov, *Perfect cuboids and multisymmetric polynomials* (2012): https://arxiv.org/abs/1205.3135
- Ramsden–Sharipov, *Inverse problems associated with perfect cuboids* (2012): https://arxiv.org/abs/1207.6764
- Sharipov, *A note on the second cuboid conjecture. Part I* (2012): https://arxiv.org/abs/1201.1229
- Sharipov, *A note on the third cuboid conjecture. Part I* (2012): https://arxiv.org/abs/1203.2567
- Sharipov, *Perfect cuboids and irreducible polynomials* (2012): https://arxiv.org/abs/1108.5348
- Sharipov, *Asymptotic approach to the perfect cuboid problem* (2015): https://doi.org/10.13108/2015-7-3-95
- Sharipov, *Symmetry-Based Approach to the Problem of a Perfect Cuboid* (2021 English translation): https://doi.org/10.1007/s10958-020-05159-4
- de Grey–Gibbs–Helm (2024): https://arxiv.org/abs/2401.06784
- AMRAL 2026 overview: https://amral.evemisslab.com/en/perfect-cuboid/papers/overview/
- AMRAL 2026 body-diagonal factorization: https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/
- AMRAL 2026 search-to-<=10^12: https://amral.evemisslab.com/en/perfect-cuboid/papers/search-to-1e12/
- AMRAL 2026 fixed slice: https://amral.evemisslab.com/en/perfect-cuboid/papers/fixed-slice/

## Limitations

This is a targeted keyword sweep and review, not an exhaustive MathSciNet/zbMATH or multilingual thesis search. The 2015 Sharipov asymptotic paper was not fully audited; the 2021 symmetry paper was checked as a survey record; AMRAL 2026 papers are self-hosted version-0.1 preprints with internal AI-assisted recomputation, not external peer-reviewed results. All priority statements remain provisional.
