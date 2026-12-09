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
