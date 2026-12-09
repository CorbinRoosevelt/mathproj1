# GitHub research landscape audit — 2026-12-09

## Executive conclusion

There is a substantial body of substantive GitHub work. Three projects are especially relevant:

1. **`yachi/lean-playground`** — the most developed Lean formalization located so far. It contains an extensive cuboid theorem library, 91 finite fiber-descent certificates, Kummer/rank reductions, and several new elementary divisibility/prime-support results.
2. **`Kantharr/PerfectCuboidResearch`** — an independent three-parameter reduction. It transforms a hypothetical cuboid into an all-odd ordered triple (x>y>z>0) with a square radicand (R=(x^2+y^2)(x^2-z^2)(y^2-z^2)), excludes the subfamily (y^2=xz) by an elementary infinite descent, and isolates the remaining product-only case (y^2\ne xz).
3. **`weiqi-kids/perfect-cuboid-problem`** — a large research archive with serious elliptic, genus-2/genus-3/genus-5, Selmer, Chabauty, Brauer, height, and density investigations. Its self-corrections are important: it explicitly retracts an invalid Pila–Zannier finiteness inference and refutes its own proposed uniform rank-(le2) route with rank-three fibers.

Additional projects:
- **`MichaelStollBayreuth/EllipticCurves`** — reusable, sorry-free Lean development of Mordell–Weil and explicit 2-descent over number fields, including local formal groups and Selmer computations. Not cuboid-specific, but potentially useful if we formalize the fixed-fiber calculations.
- **`yananz/PerfectCuboid`** — a practical exact-integer Euler-brick search; its `CompleteEuler` graph method claims complete enumeration of primitive Euler bricks inside a specified finite edge bound. Useful for bounded data, not a global theorem.
- **`pullmoll/cuboid`** — contains an informal purported reductio proof and Pythagorean-tree code. No rigorous proof verification was performed; do not rely on the proof claim.
- **`blackle/PerfectCuboids`** — SAT/CNF-style computational exploration, not a proof of global nonexistence.
- **`umpolungfish/perfect_cuboid`** — explicitly honest Lean framework with three axioms for the missing descent operator; it does not prove nonexistence.
- **`AEjonanonymous/Non-existence-of-Perfect-Cuboids`** — its Lean file is not a proof: it assumes the key rank-zero/torsion restriction as a hypothesis and then proves a trivial conditional contradiction. It must not be cited as a solution.

We inspected source text and repository documentation through GitHub. We did **not** clone or build these projects in this environment. Statements below are source-audit findings, not independent reproduction of their Lean builds or CAS runs.

## 1. yachi/lean-playground: extensive formal results

Repository: https://github.com/yachi/lean-playground

Its current README inventories a broad `LeanPlayground/PerfectCuboid/` library. Important items include:

### 1.1 The 91 fiber certificates

- `FiberList.lean` lists 91 master-tuple fibers ruled out.
- `FiberDescent.lean` supplies the generic descent theorem.
- `FiberDescentCert.lean` and the generated `Fibers/F_*.lean` files hold finite certificates.
- The descent theorem `Descent.not_isSol` takes a finite `Covered` certificate and decreases an integer measure. It does not take Mordell–Weil rank or (Sha[2]) as a theorem hypothesis. Rank/Sha computations are search heuristics for selecting fibers; the proof of each listed case is the certificate replay.
- Our experimental fibers ((3,2),(4,1),(5,4)) are already covered by the external list; do not present our 2-Selmer experiment as a new exclusion for them.
- This remains a finite list, not an all-fiber result.

### 1.2 Kummer and rank reductions

- `KummerAddition.lean`, `KummerDescent.lean`, `RankOneReduction.lean`, and `QuarterTriangle.lean` formalize the rank-one obstruction, Kummer addition, and the quarter-triangle reduction.
- `TwistClass.lean` / `TwistRigidity.lean` identify the cuboid twist class and show the relevant square condition is automatic for positive configurations.
- These strengthen our prior notes, but do not eliminate rank-two or rank-three configurations. The rank-one dichotomy is not a theorem about arbitrary higher-rank triples.

### 1.3 New elementary arithmetic restrictions

The README reports, and the source modules develop:
- no face diagonal of a perfect cuboid is a prime power (`DiagonalPrimePower.lean`);
- every edge has at least three distinct prime factors (the `EdgeTwoPrimes` / prime-support modules);
- detailed prime-support shapes for a primitive cuboid (`PrimeSupport.lean`);
- further divisibility results, including classical Leech/Korec constraints;
- polynomial-cuboid specialization and restrictions on monomial/single-root edges.

These are useful necessary conditions. They are not close to a complete contradiction by themselves, but should be imported into future parameter reductions rather than reproved.

### 1.4 The fifth elliptic quotient

The fifth quotient
[
E'':Y^2=(X+V^2W^2)(X+U^2W^2)(X+U^2V^2)
]
and its (mathbb Z/2\timesmathbb Z/8) torsion obstruction are developed in `Kubert.lean`. A cuboid point is a positive-(X) point in (2E''(\mathbb Q)); the visible positive torsion points are not doubles. Thus rank zero of (E'') would exclude a fiber. This is a useful conditional theorem; finite certificates give some unconditional individual cases.

## 2. Kantharr/PerfectCuboidResearch: three-parameter reduction

Repository: https://github.com/Kantharr/PerfectCuboidResearch

The README identifies the associated paper by John Odom as not yet submitted and says the repository contains the tools, not the paper source. Treat its central reduction as promising, independently checkable prior art, but not yet peer-reviewed.

### 2.1 Exact necessary conditions from the formalized master equation

In `lean/PerfectCuboid/Master.lean`, the ordered normal form produces odd integers
[
x>y>z>0,quad m=xyz,quad S=x^2+y^2-z^2,quad
Q=x^2z^2+y^2z^2-x^2y^2,
]
and
[
R=(x^2+y^2)(x^2-z^2)(y^2-z^2).
]
The master equation is
[
QA^4-2m^2A^2+m^2S=0.
]
Completing the square yields
[
(QA^2-m^2)^2=m^2R.
]
Since (m\ne0), this gives an integer (kappa) with
[
kappa^2=R,qquad A^2(m-kappa)=mS.
]
The formalized positivity argument selects the positive branch (0<kappa<m) and gives (Q>0), equivalently
[
x^2(y^2-z^2)<y^2z^2.
]
This is a strong, explicit necessary-condition reduction for every hypothetical cuboid.

### 2.2 The (y^2=xz) family is eliminated

- `Case1.lean` shows that in the branch (y^2=xz), the cuboid equations imply a square of the form
  [
  3x^2z^2-x^4-z^4=t^2.
  ]
- `Quartic.lean` proves the required quartic obstruction by an elementary infinite descent (not merely the elliptic-rank argument mentioned in the paper's original exposition).
- Therefore the (y^2=xz) subfamily is excluded in the formalized development.

This is a genuine and useful global subfamily exclusion.

### 2.3 The remaining product-only family

The unresolved branch is
[
x>y>z>0,quad x,y,z	ext{ odd},quad gcd(x,y,z)=1,quad
R	ext{ a square},quad y^2\ne xz,
]
together with the extra integrality/prime conditions in `ConverseFull.lean`. That theorem characterizes when the reconstructed cuboid edges are integral by excluding explicitly defined bad-prime configurations. The product-only branch is not eliminated.

The tools report:
- exhaustive scan of primitive all-odd triples with (x\le50{,}000);
- 7,202 triples satisfying the square-radicand test;
- classification into (y^2=xz) and product-only;
- squarefree-kernel and divisibility filters;
- Gaussian-integer/Cornacchia prediction of productive coordinate-ratio lines;
- elliptic-curve fibers and Mordell–Weil sieves for selected product-only lines.

These are finite computational observations, not a global theorem. The paper itself is not in the repository, so we cannot verify every paper-level implication from the tool README alone.

### 2.4 Why this matters to our work

This route has a clearer arithmetic target than the current global Kummer parity cases: classify or eliminate the product-only triples with square (R), then impose the bad-prime/integrality condition. Its kernel decomposition
[
x^2+y^2=\alpha\beta u_1^2,quad
x^2-z^2=\alpha\gamma u_2^2,quad
y^2-z^2=\beta\gamma u_3^2
]
with pairwise-coprime squarefree (alpha,eta,gamma) gives a natural bridge to Gaussian integer factorization and our earlier squareclass/gcd work.

This should become a major parallel line of research. The first task is to reconstruct the entire reduction from the formal Lean files, verify the converse and normal-form hypotheses, then derive new uniform restrictions on ((\alpha,\beta,\gamma)) and on bad primes.

## 3. weiqi-kids/perfect-cuboid-problem: extensive archive, with important retractions

Repository: https://github.com/weiqi-kids/perfect-cuboid-problem

This is a large, detailed archive. It explores the PCP elliptic family (E_{PCP}(q)), several genus-5 fibrations and elliptic quotients, 2-/4-descent, Coleman and quadratic Chabauty, Brauer–Manin, height bounds, and density arguments.

Important lessons from its own honest status reports:

1. `PICK-9-2SELMER-UNIFORM.md` explicitly refutes a proposed uniform rank-(le2) bound. Its PARI survey through 331 Pythagorean fibers reports five rank-three fibers, including ((m,n)=(22,17)). This is reported computational evidence in the archive, not an independent CAS reproduction by us, but it is enough to reject the rank-(le2) strategy as a working assumption.
2. `STATUS-2026-05-26-CONSOLIDATED.md` prominently retracts its earlier claim that a Pila–Wilkie/Pila–Zannier argument gave finiteness. It correctly notes that Pila–Wilkie sparsity is not finiteness, and that rational points of degree one do not supply the needed growing Galois-orbit lower bound.
3. `HEIGHT-BOUND-99-28.md` explicitly labels its proposed genus-2 height bound heuristic/conjectural. Its bounded Mordell–Weil enumeration is therefore conditional, not a rigorous closure.
4. `4DESCENT-FRAMEWORK.md` for ((61,38)) records an unresolved rank gap ({0,2}) and unimplemented second descent/Cassels–Tate pairing. This is honest partial work, not a closure.
5. `BRAUER-MANIN-LOCAL.md` discovers its first naive candidate class is globally trivial because the relevant Pythagorean coefficient is already a rational square. It explicitly records that the sample Hilbert-symbol tests do not close any fibers.

The archive is valuable precisely because it documents failed directions and their corrections. We should not import its superseded claims. The strongest potential reusable pieces are the exact elliptic models, scripts for genus-2/3/5 Chabauty, and its explicit analysis of the rank-jump locus. The main gap remains the same: individual fibers and density statements do not provide an exhaustive global contradiction.

## 4. Supporting computational and formalization projects

### Michael Stoll's Lean elliptic-curve library

https://github.com/MichaelStollBayreuth/EllipticCurves

This is a sorry-free formalization of Mordell–Weil and explicit 2-descent over number fields, including Selmer groups and local formal groups. It is not a perfect-cuboid project. It may be the best reusable Lean foundation for independently formalizing our local Kummer-image and Selmer computations.

### yananz/PerfectCuboid

https://github.com/yananz/PerfectCuboid

The `CompleteEuler` mode represents Pythagorean pairs as a graph and enumerates primitive Euler bricks within a finite inclusive edge bound. The project explicitly distinguishes this from its faster non-complete formula-family search. This is useful for reproducible bounded verification, not a proof for unbounded edges.

### Projects not to rely on as proofs

- `pullmoll/cuboid` contains an informal claimed reductio argument but no verified formal proof was established in this audit.
- `umpolungfish/perfect_cuboid` openly marks the missing descent as three axioms; its conditional theorem is honest but does not solve the problem.
- `AEjonanonymous/Non-existence-of-Perfect-Cuboids` has a Lean script whose final implication assumes a torsion restriction `is_torsion_point` and a perfection equation that are not derived from the cuboid equations. The file does not formalize the claimed rank-zero argument. Its conclusion is only conditional on the missing assertion.
- `blackle/PerfectCuboids` is a SAT/CNF computational project; finite encodings cannot by themselves establish global nonexistence.

## 5. Revised research priorities

The GitHub audit suggests a two-pronged strategy:

**Primary new line: the three-parameter product-only reduction.**
1. Independently reconstruct the normal form and master equation from `Master.lean`.
2. Audit the exact converse in `ConverseFull.lean`, including every exceptional prime and positivity/integrality hypothesis.
3. Derive new restrictions on the squarefree kernel triple ((\alpha,\beta,\gamma)) from the pairwise products and the no-bad-prime criterion.
4. Compare these with our existing gcd identities, the (\mathbb Q(\sqrt2)) norm restrictions, and yachi's prime-support theorems.
5. Search for a uniform obstruction to the product-only branch; do not treat the finite (x\le50{,}000) scan as evidence of emptiness.

**Parallel line: formalized arithmetic and fiber exclusions.**
1. Reuse yachi's 91 certificates rather than duplicate them.
2. Investigate new fibers with all three pair curves and (E'').
3. If we continue the Selmer prototype, build it on the general formal 2-descent machinery in Michael Stoll's repository or independently reproduce its local bases in Sage/Magma.
4. Keep the global Kummer rank-two/rank-three route alive, but do not expect it to cover rank three without a new idea.

**Bottom line:** the most promising new lead found in this sweep is not a new claim of a complete proof. It is the exact three-parameter reduction and its product-only square-radicand family. That gives us a clean, global Diophantine target, while the yachi formalization supplies a large stock of reusable necessary conditions and finite certificates. No complete proof has been found.


## 6. New census project: one-base-at-a-time elliptic obstruction

Repository: https://github.com/drew2apps/perfect-cuboid-census

This project (started 2026-11-23; README says it is AI-assisted, directed by Drew, and nobody has reviewed it) is a fresh, relevant addition.

### 6.1 A sound elementary reduction

Fix a primitive Pythagorean base ((a,b,d)=(m^2-n^2,2mn,m^2+n^2)). A cuboid on this base gives a rational (t\ne0) such that (t^2+a^2,t^2+b^2,t^2+d^2) are all squares. Put (X=t^2). Then the same (X) is a rational point abscissa on four curves:
[
E_{ab}:Y^2=X(X+a^2)(X+b^2),quad
E_{ad}:Y^2=X(X+a^2)(X+d^2),
]
[
E_{bd}:Y^2=X(X+b^2)(X+d^2),
]
and the quartic (E_2:Y^2=X(X+a^2)(X+b^2)(X+d^2)), whose Jacobian is also given explicitly in the code. If any one of these four curves has rank zero and none of its rational torsion points has a nonzero square abscissa (after the quartic coordinate conversion for (E_2)), that base is excluded. This is a valid sufficient condition for a fixed base.

### 6.2 Reported census and limitations

The committed PARI/cypari2 census reports 2,040 primitive bases with (m\le100), of which 1,629 are closed by a rank-zero curve and its torsion list. The README states that 171 open bases have an unresolved PARI rank interval, so a hidden rank-zero curve is possible there.

The project's additional two-step descent experiment reports closing 274 of the 411 remaining bases, leaving 137. Its method is a local squareclass sieve for three Gaussian norm forms followed by genus-one curves over (mathbb Q(i)). However, the README explicitly says the two programs have not been read/reviewed by anyone. The local-disc truncation is deliberately an over-approximation, but the global descent, curve construction, conjugation argument, torsion calculation over (mathbb Q(i)), and rank-zero inputs need independent mathematical and computational audit before these 274 are treated as proved.

The rank-one Mordell–Weil sieve reports no surviving coefficient (0<|k|\le10^6) on 369 bases. The README correctly says this is **not a closure**: there is no proved upper bound on (|k|), and the claimed edge-size translation is heuristic. 42 bases have no rank-one generator and are untreated.

### 6.3 Relation to Peschmann's data

The census compares its list with Peschmann's 1,072-fiber list: it reports 1,917 of 2,040 bases closed by one or the other project and 123 open in both. This is a comparison of lists, not a proof audit. It is useful for prioritizing overlaps and residual bases, but does not extend beyond (m\le100).

**Research value:** the four-curve base criterion is an independent formulation of the same underlying requirement that all three remaining diagonal squares hold. It may be an effective complement to master-tuple fibers: for any fixed base we should compare the pair-curve rank-zero obstruction with the yachi/Peschmann three-pair descent and (E''). The experimental Gaussian two-step descent is worth auditing carefully because, if correct, it could close many bases by a method not yet in our own notes.

## 7. Peschmann's code repository and machine-readable fiber data

Repository: https://github.com/renpe/euler-brick-obstructions

This repository contains the computational scripts for three Peschmann papers:
- arXiv:2604.09328 (genus-3 quartic reductions and elliptic obstructions);
- arXiv:2605.00573 (master tuples, exponent-one blockers, Mordell–Weil construction);
- arXiv:2604.28072 (torsion-intersection proof on explicit fibers).

Paper 3's repository README describes a companion result with 117 rank-zero/torsion-(4) fibers at (M_{\max}=50), plus separate inconclusive groups (61 with torsion not equal to 4; about 340 with total rank at least 3, for which quadratic Chabauty is needed). It contains Sage/PARI scripts and a machine-readable `proven_fibers.csv`. The paper README states its finite fiber theorem is rigorous under its rank/torsion certificates, but we have not independently rerun those scripts or checked the full mathematical proof.

The repository also includes:
- Paper 2 rank scans and a large `pari_ranks.csv`;
- Paper 3 genus-3 and Chabauty scripts;
- Kummer-character, blocker-prime, and modular-search experiments.

This is useful for reproducing specific computations and comparing exact fiber coverage. It does not change the global quantifier: all of these lists are finite and leave infinitely many master tuples.


## 8. Drew Carlson's magic-square-of-squares Lean project: method source, not cuboid result

Repository: https://github.com/drew2apps/magic-square-of-squares-lean

The perfect-cuboid base census explicitly borrows its first Gaussian-norm descent from this project. The magic-square repository has a detailed evidence ledger separating Lean-kernel proofs, computer-algebra results, AI-reviewed written arguments, and mere computation. Its README explicitly says the central magic-square existence problem remains open, and its written proofs have not been independently checked line by line.

This is useful methodological context for auditing `perfect-cuboid-census`'s local squareclass sieve: inspect the exact source sections and tier of the borrowed norm-descent lemma rather than assuming the new adaptation inherits a formal proof. The magic-square repository is not itself a cuboid proof and should not be counted as a direct PCP exclusion.


## 9. Broader discovery pass: aiXiv, related conjectures, and recent papers

A wider search across GitHub, arXiv, Zenodo, and the aiXiv problem archive found a connected literature around Sharipov's three cuboid conjectures, Paulsen–West rank conditions, Hilbert cubes of squares, and local prime-power obstructions.

Useful live index: https://aixiv.online/problems/perfect-cuboid-problem . It currently marks the perfect-cuboid problem unresolved and distinguishes author claims from formalized or reproduced results.

New or newly indexed partial results:

- **Asiryan, arXiv:2610.25319**: proves Sharipov's second, degree-10 cuboid polynomial irreducible for all coprime positive parameters. The proof is a genus-2 rank-one Chabauty–Coleman argument at 3. This is a genuine intermediate theorem, not PCP nonexistence. https://arxiv.org/abs/2610.25319
- **Sharipov third polynomial, mod 77 family, aiXiv:2612.00435**: proves irreducibility for triples satisfying gcd(c,77)=1, a^2 congruent to 58 c^2 and b^2 congruent to 4 c^2 modulo 77, including infinitely many (17+77k,2,1). This covers a family only. https://aixiv.online/abs/2612.00435
- **Third-polynomial factor patterns, Asiryan arXiv:2611.10012** (the aiXiv index lists a different identifier for the same title): proves a uniform factorisation normal form and excludes 54 of 76 nontrivial degree partitions. The normal form leaves 22 patterns, with an obligatory even factor of degree at least six or an even quartic with positive square constant. This is a structural sieve on the third conjecture, not a complete irreducibility proof. https://arxiv.org/abs/2611.10012
- **Prime–cofactor edge bound, aiXiv:2612.00398**: claims that for any edge of a primitive perfect cuboid, writing N=a for odd a and N=a/2 for even a, every N=p^k m with p not dividing m must satisfy p≤m^2; in particular no primitive edge is 4p^k for p≥5. The archive labels this AI-assisted, written-proof only, not Lean-formalized and not human peer-reviewed. Preserve as a candidate lemma and independently check the proof before use. https://aixiv.online/abs/2612.00398
- **Paulsen–West rank condition**: the original proof has a gap in its torsion-translation step, but Asiryan's arXiv:2610.10643 supplies a replacement proof of the rank obstruction using division polynomials and Ingram's primitive-divisor theorem. A hypothetical cuboid forces the three associated points to generate a subgroup of rank at least two, even if the ambient congruent-number curve has larger rank. Retain this as a genuine necessary condition; it is not a nonexistence theorem. https://arxiv.org/abs/2610.10643

The first cuboid conjecture has a formal Lean proof indexed as aiXiv:2609.01097. The second is now independently represented by the formal Lean project in §10. The third remains the unresolved polynomial bridge most directly related to PCP. A root-descent theorem in yachi/lean-playground is useful but does not eliminate the positive-square/rational-root case; see §1 and the handoff.

## 10. New formalized subfamilies: body diagonal p^2 q and p^3 q

Repository: https://github.com/Rfishmio/perfect-cuboid-p2q-p3q

The repository states Lean theorems excluding a cuboid whose space diagonal is p^2*q or p^3*q for distinct primes p,q, without a primitive-only restriction in the public statement. The source route is:
1. reduce to a primitive cuboid and invoke the established prime-power / prime-product exclusions for lower exponents;
2. use that prime divisors of the primitive space diagonal are 1 mod 4;
3. split the relevant Pythagorean sums in Z[i];
4. enumerate seven even-leg candidates for p^2 q and ten for p^3 q;
5. dispatch all possible Pythagorean relations by exact valuation, parity, and inequality arguments.

The repository includes a pinned Lean toolchain, lean-build.log, lean-audit.log, and lean-replay.log; its README reports a successful complete build/replay, no sorry, and no project-specific mathematical axioms. Our GitHub code search found no sorry, axiom, or admit hits in this repository. We have **not** independently run the build or line-by-line audited every branch. Treat this as the strongest new formal candidate found in this pass, not yet as a theorem adopted into our own proof.

Cross-check with the AMRAL archive:
- Its earlier p^2 q paper records 22 open orbits after its first 35/57 closures.
- Its later GSC-02 paper is explicitly labelled a proof candidate, splitting 105 relations into elementary, 2-adic, and arithmetic classes and requesting external review.
- Its p^3 q GSC-03 ledger still records 81 retained relations.
These are not immediate contradictions: they are different dated approaches/classifications. The Rfishmio Lean theorem may close cases those earlier analyses had not closed, or there may be a hidden mismatch in hypotheses/normalisation. This discrepancy deserves a dedicated comparison of the 7- and 10-candidate lists against the AMRAL orbit tables.

## 11. New local modular obstruction line: GrubGrub/cuboid-search

Repository: https://github.com/GrubGrubgit/cuboid-search (created 2026-12-07; active experimental project with explicit claim/debt ledgers).

Potentially reusable human-proved residue lemmas:

- **Modulo 343, all edges coprime to 7 are impossible**: reducing unit squares to {1,2,4} mod 7, the pair-sum condition forces all three edge-square residues equal; their total is then one of {3,6,5}, never a square. Thus at least one edge is divisible by 7. The repo marks novelty unverified; the underlying divisibility condition is known in the classical congruence-obstruction family.
- **Modulo 343, valuation pattern (1,1,1) is impossible**: after dividing edges by 7, the same mod-7 argument makes the total non-square.
- **Modulo 169, if all edges are coprime to 13, the space diagonal must be divisible by 13**: a 216-case square-pair argument shows the three unit square residues are a permutation of (1,3,9), whose sum is 0 mod 13. The extension to mod 169 requires 13 | g.
- **General p^3 lemma (H31)**: for odd prime p, a residue Euler triple mod p^3 with edge valuations [0,0,1] mod p^2, say p does not divide a b and v_p(c)=1, let s=a^2+b^2, t=c^2, G=s+t. The face condition makes s a square mod p^3; t=p^2 t' with t' a unit square mod p. If p^2 does not divide s, then G extends to a square mod p^3 by unit Hensel. If p^2 divides s, write s=p^2s'; extension is equivalent to s'+t' being square or zero mod p. For nonzero r=s'/t' square, the lift is stuck exactly when r+1 is a nonsquare. If p is 3 mod 4, -1 is nonsquare, so p does not divide s for unit a,b, and every such [0,0,1] lift extends. For p=1 mod 4, the bad ratio set is {r square : r+1 nonsquare}; examples: p=5 gives {1}, p=13 gives {1,4,10}, p=17 gives {2,4,9,13}, p=29 gives {1,7,9,13,16,20,25}.
- The project has exact enumeration corroboration at 5^3, 13^3, 17^3, 19^3, 23^3. The p^3 statement is more useful than the raw tables; its novelty is unverified and it is not a global contradiction.

This is a plausible local-to-global ingredient for a future proof: combine the p^3 ratio restrictions with global edge prime-support restrictions, the Kantharr square-radicand kernels, or a fixed-base parametrisation. Do not infer global nonexistence from any single residue lemma.

## 12. New arithmetic-geometry and descent repositories

### EgbertRijke/ai-cuboids

Repository: https://github.com/EgbertRijke/ai-cuboids

An AI-generated research archive containing several distinct routes:
- A genus-3 family H_{m,n} and a finite family of 2-coverings indexed by squareclasses supported on rad(2U). One distinguished cover is intended to encode the exact cuboid target.
- A detailed two-cover descent ledger and an exact rational-point closure for a hard fixed fibre (reported as (m,n)=(5,2)).
- A quadratic-Chabauty programme on genus-5 fibres and a Brauer-group/open-surface programme.
- An Euler-brick “exponent-one blocker” conjecture: proving every primitive Euler brick has a prime occurring to exponent exactly one in a specified obstruction integer would rule out a perfect cuboid, since a perfect cuboid forces the corresponding product to be a square.

The archive is useful because it makes covering maps, exceptional fibres, and quantifiers explicit. It is not externally reviewed; several claims are labelled as candidates or conditional. The finite fibre result and the proposed blocker theorem do not yet give a uniform statement for every (m,n).

### nkc-daiki/perfect-cuboid-chabauty

Repository: https://github.com/nkc-daiki/perfect-cuboid-chabauty

This is a genus-2 Prym / Chabauty route. The repository claims:
- a reduction from the cuboid to a genus-2 family C_r;
- fixed-fibre Chabauty exclusions for r=2,...,500 (499 fibres);
- a conditional theorem that rank zero forces only the six Weierstrass rational points;
- local reduction/Frobenius observations that may help a uniform 2-Selmer calculation.

The global gap is explicit: prove a uniform rank-zero (or sufficiently small rank) theorem for all r. A finite run of rank-zero specialisations does **not** prove generic rank zero by Silverman's specialization theorem; the finite exceptional set has no supplied bound. The repository's experimental “full Selmer” script also needs a careful local Kummer-image audit before use. Preserve the genus-2/Prym construction and fixed-fibre certificates as leads, not a global proof.

### heya1234/perfect-cuboid-study

Repository: https://github.com/heya1234/perfect-cuboid-study

Large literature/research archive covering Sharipov, Ramsden, and elliptic families. It proposes a family E_lambda and a structural rank-zero argument. The critical audit warning: bounding only the single coordinate class X-1 does not by itself bound E(Q)/2E(Q) for an elliptic curve with full rational 2-torsion; the full 2-descent (or complementary isogeny descent) is required. Its own notes also identify missing torsion/rank arguments in the O_0 branch. Keep its references and computations, but do not use the claimed uniform rank-zero conclusion without a complete local/global descent audit.

## 13. Additional repositories and archive material worth retaining

- **AMRAL perfect-cuboid research archive**: https://amral.evemisslab.com/en/perfect-cuboid/papers/overview/ . Its many PITC/GSC rounds preserve prime-factorisation and common-hypotenuse approaches, orbit tables, 2-adic closure candidates, p^2 q / p^3 q branches, and explicit “not a proof” boundaries. Particularly relevant: GSC-02 (p^2 q, 105 relation classes), GSC-03 (p^3 q, 81 retained relations), and the earlier 22-open-orbit ledger. It is a lead archive, not independent proof certification.
- **fizawa460-bit/perfect-cuboid-game**: https://github.com/fizawa460-bit/perfect-cuboid-game . A very large 19,000+ file staged archive. Useful items include StageA1/A2 on anchored Hilbert cubes of squares (A2 closes one published equation-(6) family via two-cover / rank-zero methods, but explicitly has no general coverage), Stage34/35 on Peschmann master-tuple fibres and genus-5 fibrations, and Stage38's Cassels–Tate pairing material. Its own handoffs repeatedly state that fibre closure, family closure, and global PCP closure are distinct.
- **paulklemstine/Lean**: https://github.com/paulklemstine/Lean . Contains a Berggren-tree treatment of primitive Pythagorean triples, Saunderson's special Euler-brick construction, and a Pocklington-type quartic obstruction. Useful for one explicit family and for exact enumeration of primitive triples; not a universal parametrisation of all Euler bricks.
- **gkamal666/two-prime-perfect-cuboid-restriction**: https://github.com/gkamal666/two-prime-perfect-cuboid-restriction . An odd-edge prime-support argument; likely subsumed by or overlapping yachi's stronger edge-support theorem (every edge has at least three distinct prime factors). Retain as an independent proof-pattern/source, not new global progress until compared line-by-line.
- **hty942/perfect-cuboid-survey**: https://github.com/hty942/perfect-cuboid-survey . A broad computationally checked survey and useful reference index; not a new global obstruction.
- **profzivkovic/EulerBrickResearch**: https://github.com/profzivkovic/EulerBrickResearch . Large finite Euler-brick enumeration (reported 19,244 primitive bricks to a large edge bound); useful for exact pattern tests, not proof.
- **Sunrise689/math-cluster-verification**: https://github.com/Sunrise689/math-cluster-verification . Finite search / cluster-verification material; bounded evidence only.
- **lefttosolve2/open-math-agents**: https://github.com/lefttosolve2/open-math-agents . Formalises a reduction showing a perfect Euler brick would force failures of Sharipov's cuboid conjectures. This is a useful implication, not a proof of those conjectures or PCP.
- **calr3/tinycryptids**: https://github.com/calr3/tinycryptids/tree/main/perfectcuboid . Formalises a Turing machine that halts iff a perfect cuboid exists, with an exhaustive enumeration schedule. This is an elegant encoding of the search, not a non-halting proof.
- **AnanasClassic/cuboid-2**: https://github.com/AnanasClassic/cuboid-2 . Complete Lean formalisation of Sharipov's second cuboid conjecture, with no sorry and an axiom audit; overlaps Asiryan's theorem. It explicitly says this does not prove or disprove PCP. Useful as a formal reference for factorisation classification, Gaussian/octic descent, and genus-2 Chabauty.
- **JAgbanwa/Perfect-Cuboid-Lean-Proof**: contains a conditional nonexistence theorem. Its key extra hypothesis asks for a prime p=3 mod 4 with odd valuation of r2^2+r3^2; for nonzero integers r2,r3, valuations of a sum of two squares at primes 3 mod 4 are always even. Thus that extra condition is impossible, and the theorem is vacuous unless the parameter setup differs from the apparent integer one. Do not count it as a proof.
- **morluto/jacobian**: includes a finite-scope cuboid-predicate audit benchmark. Useful for keeping Euler bricks, partial boxes, and perfect cuboids semantically distinct; it proves no global theorem.

## 14. Updated priority queue after the broad search

1. Independently replay and audit Rfishmio/perfect-cuboid-p2q-p3q; compare its seven/ten candidate lists with AMRAL GSC-02/GSC-03 and identify exactly which orbit classes are new.
2. Translate the GrubGrubgit p^3 ratio lemma into a theorem on the integer edge/prime valuations of a hypothetical primitive cuboid; combine with yachi prime support and Kantharr squarefree kernels.
3. Audit EgbertRijke/ai-cuboids's distinguished 2-cover and its relation to the exact H_{m,n} cuboid target; see whether its finite cover family can be made uniform in (m,n).
4. Audit the nkc-daiki genus-2 local Selmer computation and find a uniform rank/2-Selmer argument; do not infer generic rank zero from 499 specialisations.
5. Continue the third Sharipov polynomial route: integrate the mod-77 family, 54/76 factor-pattern sieve, yachi's modular residue certificates, and the positive-square rational-root gap.
6. Audit the prime–cofactor edge bound (aiXiv:2612.00398) and test whether it yields a new necessary condition compatible with the squarefree-kernel factorisation.
7. Keep finite searches and fixed-fibre rank-zero work as a supporting database, not the global argument.

No new result in this sweep is a complete proof of the perfect-cuboid conjecture. The most promising new leads are the formal p^2q/p^3q exclusions, the p^3 local lift theorem, and the uniformisation problems for the genus-3/genus-2 covering families.


## 15. Additional AMRAL line: PC–NTC (64 packages)

A second, distinct AMRAL archive line was found: https://amral.evemisslab.com/en/research-packages/pc-ntc/ . It contains 64 packages R01–R63 dated 2026-11-23 through 2026-12-06. The archive itself says:
- the packages are finite configuration searches / exclusion ledgers, not proofs of global existence or nonexistence;
- it did not rerun the packages;
- replay/status labels are inferred from README keywords and filenames, not independent review;
- code is not publicly hosted for most packages (large ZIPs are withheld).

The titles indicate several potentially useful method clusters:
- R03/R05: Gaussian valuation stratification and prime-cube Gaussian descent for p^2q;
- R06–R10: five elliptic quotient decompositions, 2-isogeny / Cassels pairings, and parity screens;
- R17–R24: Gaussian elliptic quotients, relative quadratic-field descent, Chabauty, and Kummer-image refinements;
- R40–R63: height rigidity, multiple quotient projections, saturation, torsion translation, and higher 2-adic descent. R63 (2026-12-06) is titled as a bridge-quotient anchor correction and ten-stage 2-adic descent.

These titles are an index of leads only. The primary files are not available for independent code audit through the archive page, and the archive explicitly grants no L4 independent-replay status. Do not import any claimed closure. Compare its p^2q/p^3q Gaussian classifications with the public Rfishmio Lean development if source material becomes available.

## 16. Sharipov's third polynomial: exact remaining factor-pattern target

Asiryan arXiv:2611.10012 is especially useful because it gives a finite, explicit target for the third conjecture. For positive pairwise-distinct rational parameters, it proves that every complete factorisation of the even degree-12 polynomial has:
- at most two even quadratic factors, each of the form t^2+s^2;
- higher even irreducible factors with constant term a signed rational square;
- every non-even irreducible factor paired with its reflected factor under t -> -t;
- a degree equation and sign equation;
- an obligatory even factor: either degree at least six, or an even quartic with positive square constant.

The paper excludes 54 of the 76 nontrivial complete degree partitions, leaving 22 necessary patterns (largest degrees 10, 8, 6, or 4). The remaining patterns are not claimed to occur. This gives a concrete finite algebraic target for combining the third-conjecture modular sieve, yachi's root descent, and local prime-power constraints.

## 17. Corrected rank-curve lead

Asiryan arXiv:2610.10643 resolves the Paulsen–West proof gap rather than refuting its rank conclusion. The original torsion-translation argument only swaps the relevant abscissa sequences on odd indices; Asiryan replaces it with a division-polynomial / primitive-divisor argument. A perfect cuboid's three associated points generate rank at least two on the congruent-number curve, even when the ambient curve has rank greater than two.

This is a global necessary condition that can be combined with the actual squarefree parameter N=sf(abcg/2). It does not by itself exclude the rank-two or higher curves. Any future use must distinguish the valid theorem from the flawed original proof.


## 18. Sharipov third polynomial: isolate the PCP-relevant retained pattern

The combination of yachi's ThirdConjecture descent and Asiryan's 22-pattern normal form suggests a sharper target than proving all of the third conjecture at once.

- A hypothetical nondegenerate cuboid gives a positive rational root of the third degree-12 polynomial (equivalently a factor X^2-r with r>0).
- The yachi descent proves every nonzero rational root r is either a rational square or the negative of a rational square. It does **not** exclude the positive-square case.
- A positive square root r=m^2 gives the reflected rational linear factors (X-m)(X+m). If the remaining degree-10 quotient is irreducible, the complete degree pattern is 10+1+1; this is one of the 22 patterns retained by Asiryan's 54/76 theorem. If the quotient factors further, the complete pattern is one of the other retained patterns that also contains a paired linear factor.
- In the 10+1+1 case, the normal-form sign equation has H-degree 1, so the degree-10 even factor has **negative** square constant term (not positive). More generally the sign equation constrains the product of signed-square constants according to the total degree of the non-even half H. This is a concrete algebraic target.

Priority: attack the 10+1+1 pattern first. Derive its exact coefficient/constant-term constraints and compare them with the rational-root parametrisation, yachi's cuboid equivalence, and local prime restrictions. The other 21 retained patterns may be relevant to full irreducibility, but they are not the first PCP-specific target. The negative-square root / type-A branch is not the branch that rules out a perfect cuboid.


## 19. Corrected scope of the positive-root factor-pattern target

A positive rational root of the sextic gives a reflected pair of rational linear factors of the degree-12 polynomial. It does **not** force the entire remaining degree-10 quotient to be irreducible. Therefore the PCP-relevant subset of Asiryan's 22 retained complete patterns is the subset containing at least one paired degree-1 factor, not only 10+1+1. The 10+1+1 pattern is the simplest case, when the quotient is irreducible.

In the 10+1+1 case, the normal form has one even degree-10 factor and H of degree 1. The sign equation gives its constant term as a **negative** rational square. The positive-square constant alternative applies to the special even-quartic branch of the obligatory-factor theorem, not to this degree-10 case. Preserve this sign carefully in any coefficient comparison.


## 20. Explicit linear-pair subset of the 22 patterns

Reading the retained-pattern table together with the reflection condition gives 12 retained patterns containing at least one paired linear factor:
- 10+1+1;
- 8+2+1+1, 8+1^4;
- 6+4+1+1, 6+2+2+1+1, 6+2+1^4, 6+1^6;
- 4+4+2+1+1, 4+4+1^4, 4+2^2+1^4, 4+3^2+1^2, 4+1^8.

These are the patterns relevant to a rational root. The other ten retained patterns have no linear factor and cannot encode a rational root of the degree-12 polynomial. This is a sharper PCP-specific finite target than all 22 patterns.

For any of these 12 patterns, the signed-square constant equation is product(epsilon_j)=(-1)^m, where m is the degree of one half of the non-even reflected factors. This should be used pattern-by-pattern; in particular 10+1+1 has m=1 and its sole degree-10 even factor has negative square constant.


## 21. Rfishmio theorem-scope audit: formal statement and build evidence

A closer source check confirms that the public theorem is stated as ForbiddenDiagonal k for all integral cuboids, not merely primitive ones. The Cuboid structure contains positive integer-valued (integer-coerced) edges, all three face diagonals, and the body diagonal, with exactly the four Pythagorean-square equations. The Primitive predicate is the standard condition that no integer d>1 divides all three edges.

The p^2q and p^3q theorems reduce an arbitrary cuboid to its primitive core; every possible primitive diagonal divisor of p^k q is then either a prime power, pq, p^2q, or (for k=3) p^3q. The prime-power and pq cases are discharged by the earlier known obstructions, and the new Gaussian/EvenLegs arguments discharge the last cases.

The repository's logs show:
- Build completed successfully (2020 jobs).
- a fresh replay of CuboidTheorems completed with exit 0;
- the two theorem constants depend only on Lean's standard propext, Classical.choice, and Quot.sound axioms.

This is strong evidence of a genuine kernel-checked partial theorem, although our project has not independently installed the pinned toolchain and replayed the build. It should be treated as an established external formal result conditional on the source/log integrity, not merely an experimental computation. It still leaves all other body-diagonal factorisation patterns open.


## 22. Cipollini's 968-fiber companion package: high-value audit target

Paper: Ricky Cipollini, arXiv:2609.14526, https://arxiv.org/abs/2609.14526

The paper claims to eliminate the 968 master-tuple fibres not covered by Peschmann's 1,072-fibre theorem, completing all 2,040 admissible coprime opposite-parity parameter pairs with m≤100. This is still a bounded set of base fibres, but each fibre exclusion is intended to cover all positive specialisations in the remaining Pythagorean parameter pair; it is much stronger than a bounded edge search.

The paper's own route counts:
- 585 fibres from concordant/rank-zero elliptic quotient arguments and a uniform infinity-class argument;
- 263 more from strengthened rank-zero, trace, negative-branch genus-two, bielliptic quadratic-Chabauty, Gaussian, and CRT arguments;
- 120 final fibres requiring higher 2-descent, torsion arithmetic, and a correlated p-adic height/Kummer sieve on the genus-five curve.

Companion package: https://github.com/mrricky22/968-fibers . The repository contains a single 90,276,716-byte ZIP package. The paper cites the internal file proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md for the all-order p-adic height-series tail bound
v_p(coefficient of T^N) ≥ -4 - 2 floor(log_p(N+1)).
That bound is used to make finite truncations complete modulo p^20; without it, omitted power-series terms might affect the local disk exclusions. The package is too large for our current connector's single-file retrieval limit, so we have not extracted or audited the proof file.

A third-party AI review record (Pith) flags this tail estimate as a major load-bearing point, estimating that 52 of the 968 eliminations depend on it (44 variants of the main height proposition plus 8 rank-one height/Kummer cases). This review explicitly says it did not read the full paper or verify the objection against the source, so this is an audit lead, not an established flaw. The main paper itself defers the all-order derivation to the companion ZIP.

Important cross-check: Drew Carlson's census also enumerates 2,040 primitive Pythagorean bases with m≤100. The parameter counts appear to match the same finite base set, but compare the raw pair lists and conventions before asserting exact identity. If they are the same, the two projects provide complementary coverage data and potentially independent checks of the 2,040-fibre region.

Priority: obtain/extract the 90 MB companion ZIP, inspect proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md and the exact local-disk logic, then compare all 2,040 parameter pairs with the Drew census and Peschmann's CSV.
