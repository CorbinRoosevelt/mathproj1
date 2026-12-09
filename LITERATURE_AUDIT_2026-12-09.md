# Literature audit — 2026-12-09

This note records a targeted primary-source check prompted by the latest continuation request. It is a research navigation aid, not an endorsement of every claim in the cited preprints.

## 1. The global problem is still not resolved by the works checked

The bounded-fiber papers remain bounded:
- René Peschmann, *A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers*, arXiv:2604.28072 (2026-04-30), claims unconditional exclusions on 1,072 explicit fibers with max(m,n) <= 100.
- Ricky Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem*, arXiv:2609.14526 (2026-09-13), says its result together with Peschmann covers 2,040 admissible fibers with m <= 100, and explicitly says this remains a bounded-fiber theorem, not the full conjecture.

Primary sources:
- https://arxiv.org/abs/2604.28072
- https://arxiv.org/abs/2609.14526

## 2. A useful new necessary condition: every cuboid forces rank at least two

Valery Asiryan, *On the Rank Condition for Perfect Cuboids*, arXiv:2610.10643 (2026-10-07):
- The paper identifies a parity gap in the Paulsen–West proof of the rank obstruction.
- It supplies a proof of the missing case using a geometric restriction on positive triples and Ingram's primitive-divisor theorem.
- Its Theorem 1 proves that the three points associated with any positive cuboid configuration generate a subgroup of rank at least two on the corresponding congruent-number curve. In particular, the ambient curve has Mordell–Weil rank at least two.
- Its conclusion explicitly does **not** exclude configurations whose generated subgroup has rank at least two; it does not solve the perfect-cuboid problem.

This is a rigorous necessary condition and a valuable filter. It is not an existence/nonexistence theorem. It also means that a strategy attempting to rule out every possible cuboid solely by proving that its associated congruent-number curve has rank 0 or 1 cannot work without an additional argument showing that the relevant N or configuration is constrained further.

Primary source: https://arxiv.org/abs/2610.10643

## 3. A recent apparent complete-proof title is explicitly exploratory

Stéphane Yelle, *An Elementary Obstruction to the Existence of a Perfect Cuboid*, arXiv:2602.00239 (2026-01-30):
- Despite the title and abstract language about an infinite descent, the paper's introduction explicitly says it is not claiming a definitive impossibility result and describes the work as exploratory.
- Its later sections analyze restricted gluing strategies, including a rigid cyclic gluing setup. The title/abstract must not be cited as a proof of nonexistence.

Primary source: https://arxiv.org/abs/2602.00239

## 4. A search-index false positive was checked

A third-party problem index associated the identifier arXiv:2612.00398 with a December 2026 perfect-cuboid result. The primary arXiv record for 2612.00398 is actually *Learning Latent Moral Endorsement* in computer science, submitted 2026-11-30. It is unrelated. Do not cite the aggregator's cuboid association.

Primary source: https://arxiv.org/abs/2612.00398

## 5. Consequences for our research plan

1. Keep the fixed-(m,n) 2-Selmer work as a local/fiber experiment only. A rank-zero conclusion for a particular master-hit elliptic fiber is not a global argument.
2. Do not assume the congruent-number curve arising in Asiryan's theorem is the same elliptic curve as the fixed-(m,n) master-hit fiber. They are different constructions; any bridge must be written and proved.
3. A plausible global route must either:
   - derive a contradiction from the rank-at-least-two congruent-number configuration itself (stronger than the known rank obstruction), or
   - prove that every hypothetical cuboid lies in a rigorously classified family of master-hit fibers and then establish a uniform obstruction for all admissible parameters, or
   - find a different global descent/height/local obstruction that covers all primitive cuboids.
4. Before building on any claimed global proof, read the complete primary text, check all quantifiers and exceptional cases, and seek independent formal/computational verification. Abstracts and third-party AI reviews are discovery aids, not proof validation.

## 6. Current status

No complete proof has been obtained in this project. The most recent 2-Selmer calculations remain exploratory pending independent Magma/Sage verification and a hand-checkable local-image certificate. The current handoff file records their exact scope and caveats.
