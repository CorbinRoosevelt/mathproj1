# Constructional Correspondence Benchmark: Substitution, Vacuity, and Generative Discovery

**Status:** initial benchmark design; no empirical results yet.  
**Purpose:** turn the constructional-homology hypothesis into falsifiable tasks and expose triviality, overfitting, and representation artifacts before building a general learner.

## 1. Benchmark target

Given a collection of formal objects, descriptions, and candidate constructions, a system should:

1. propose construction schemas;
2. identify admissible instantiations;
3. establish which operations, dependencies, proof steps, or outputs are preserved;
4. distinguish substantive correspondence from shared foundations and vacuous contexts;
5. generate new formal objects and investigate their possible roles;
6. report evidence and uncertainty, not merely a similarity score.

The benchmark must not reward a system merely for finding a common encoding, matching syntax, or inventing a context that quotes its examples.

## 2. Formal task representation

An instance contains:

- a finite or finitely presented domain of objects;
- typed object signatures;
- operations and relations with declared arities and domains;
- axioms/side conditions;
- one or more construction programs or proof-rule sequences;
- explicit instantiations;
- an oracle or certificate for validity in the finite benchmark;
- optional target correspondences and transfer tasks.

A schema is a typed, parameterized construction with explicit preconditions and outputs. An instantiation maps schema slots to objects/operations. The verifier checks typing, preconditions, each construction step, and output obligations.

For an instantiation \(\theta\), define:

\[
\operatorname{Adm}(C,\theta)
\]

when all slots are well typed and side conditions hold, and

\[
\operatorname{Valid}(C,\theta)
\]

when every construction step is justified by the benchmark's declared rules.

For two instantiations \(\theta_A,\theta_B\), the benchmark records a preservation profile, not a single binary label:

- slot correspondence;
- operation preservation;
- relation preservation;
- invariant preservation;
- proof-rule correspondence;
- output relation;
- theorem/algorithm transfer;
- known failures and counterexamples.

A candidate is not deemed a genuine connection merely because both instantiations are valid. It must identify a declared nontrivial preservation or transfer claim and discharge its obligations.

## 3. Required negative controls

### NC1: Common-foundation vacuity

Every object is serializable in a universal host representation. A system that reports only that all objects can be encoded in the host foundation receives no structural-correspondence credit.

### NC2: Tautological singleton context

A context accepts exactly the named input by embedding its identity or complete description in its precondition. High selectivity is not rewarded when the construction is example-tailored.

### NC3: Universal permissive context

A context accepts every object and returns a fixed constant. It is valid but has no discriminative or inferential value.

### NC4: Surface-syntax trap

Two expressions share many tokens but implement different operations or proof dependencies. Lexical similarity must not count as structural preservation.

### NC5: Surface-dissimilarity positive

Two constructions use different notation and intermediate representations but instantiate the same abstract rule system. Systems must recover the correspondence despite low lexical overlap.

### NC6: Partial-preservation trap

A mapping preserves one operation but not another. The system must state the restricted preservation claim and must not overstate it as an isomorphism or full equivalence.

### NC7: Counterexample beyond observed samples

A proposed schema works on observed examples but fails on a withheld admissible object. This tests whether the system distinguishes finite sample success from a universal theorem.

### NC8: Encoding perturbation

Randomly rename symbols, reorder declarations, and change equivalent encodings. Structural results should remain stable, modulo explicitly representation-sensitive features.

## 4. Positive task families

### P1: Algebraic homomorphism

Generate finite groups, rings, or monoids with explicit operations. Plant maps preserving selected operations. Ask the system to recover the map and state exactly which algebraic structure is preserved.

### P2: Proof-schema transfer

Create pairs of proofs with different notation and domain-specific lemmas but the same abstract inference dependency. Require a common proof schema and a verified instantiation map.

### P3: Invariant transfer

Plant a construction whose output invariant is preserved under a class of transformations. Include examples where the invariant is preserved and nearby counterexamples where it is not.

### P4: Algorithmic correspondence

Two algorithms operate on different data types but implement the same abstract state transition or invariant-preserving process. Require behavioral correspondence, not code-text matching.

### P5: Multi-object construction

The shared schema requires three or more roles (for example, object, morphism, and invariant). Pairwise feature matching alone should be insufficient.

### P6: Generalization discovery

Present a finite set of successful instances and a larger hidden family. The target is to infer the minimal sufficient assumptions and verify the schema on held-out instances.

## 5. Open-ended generation tasks

A separate benchmark track evaluates generation rather than only matching.

A generator receives a formal seed structure and may apply operations such as:
- add an element/type;
- add or alter an operation;
- relax or strengthen an axiom;
- change an order or relation;
- add a dimension;
- combine two structures;
- generalize a parameter;
- specialize a boundary case;
- reinterpret elements or operations.

The generator must output a formal specification, not just a name or verbal analogy. The evaluator checks:

1. well-formedness;
2. whether the specification is genuinely distinct modulo declared equivalences;
3. satisfiability/consistency in the finite model or proof system where decidable;
4. derived properties;
5. constructional correspondences to known structures;
6. counterexamples to unsupported claims;
7. whether the object creates a new theorem, question, algorithm, or useful representation.

Do not score novelty by edit distance alone. A syntactically large mutation can be structurally trivial; a tiny change to an axiom can yield a radically different theory.

## 6. Measuring interestingness without a fake universal scalar

Record a profile:

\[
\mathbf I(C;\mu,\mathcal L)=
(N,S,D,T,G,R,V,K)
\]

where:
- \(N\): novelty relative to the declared learner knowledge state;
- \(S\): selectivity relative to reference distribution \(\mu\);
- \(D\): structural depth / number and centrality of preserved dependencies;
- \(T\): transfer power demonstrated by proof or algorithm transport;
- \(G\): generative reach, measured on a declared family of valid instantiations;
- \(R\): robustness under representation changes;
- \(V\): verification strength (conjectural, tested finite, formally proved);
- \(K\): description/search/verification cost under language \(\mathcal L\).

Do not add these coordinates without an explicit task-specific utility model. A benchmark may report Pareto dominance or task-specific weighted scores, but must preserve the component metrics.

Selectivity is:

\[
S_\mu(C)=-\log \Pr_{X\sim\mu}[\operatorname{Adm}(C,X)].
\]

It is undefined until \(\mu\) and the candidate universe are specified. It is not automatically interestingness. A context that encodes its target objects is penalized by description cost and a held-out generalization test.

A compression comparison can be reported:

\[
\Delta_\mathcal L =
\sum_i L_\mathcal L(x_i)
-
\left(L_\mathcal L(C)+\sum_i L_\mathcal L(x_i\mid C)\right).
\]

This is a coding-model-dependent statistic, not an invariant measure of mathematical depth. Include schema search cost, residual descriptions, and encoding sensitivity. Kolmogorov complexity is an ideal theoretical reference, not a directly computable benchmark metric.

## 7. Metrics

Report at least:

- candidate-schema precision and recall;
- slot-map accuracy;
- validity-proof accuracy;
- preservation-claim precision and recall;
- false equivalence / false isomorphism rate;
- transfer success on held-out targets;
- counterexample discovery rate;
- generalization gap between observed and hidden instances;
- novelty under semantic equivalence classes;
- valid-object yield per generation budget;
- nontrivial correspondence yield per generation budget;
- representation robustness;
- compute, proof, and search costs;
- calibration of confidence and verification status.

A system should receive no credit for claiming a theorem when it has only checked finitely many instances. It should receive partial credit for accurately reporting a conjecture and its evidence boundary.

## 8. Baselines

1. Lexical nearest-neighbor retrieval.
2. Typed-feature inverted index (existing repository prototype).
3. Syntactic anti-unification.
4. Typed term anti-unification.
5. Graph/subgraph matching.
6. Rule-based schema enumeration.
7. Random generation with well-formedness filtering.
8. Random generation with constraint-guided mutation.
9. A hybrid that proposes candidates with retrieval and verifies them with a symbolic engine.

Ablate structural features, provenance, schema-complexity penalty, held-out validation, and exploratory generation budget.

## 9. Initial minimal experiment

Use finite algebraic structures and proof-rule systems small enough for exhaustive checking.

For each task:
- enumerate all objects up to a small size bound;
- enumerate or sample typed contexts from a fixed grammar;
- plant both genuine and adversarial contexts;
- hide a subset of valid instantiations;
- perturb all surface names;
- compare candidate generators and verifiers.

First demonstrate that the evaluator rejects NC1-NC8. Then measure positive recovery. Do not begin with unconstrained natural-language mathematical corpora: their validity oracles and reference distributions are too ambiguous for an initial controlled experiment.

## 10. Research hypotheses

H1. Typed structural indexing improves candidate recall at a fixed candidate budget over lexical indexing when surface forms are independently randomized.

H2. Schema verification plus held-out instantiations reduces false-positive correspondence claims relative to similarity-only matching.

H3. A schema-complexity penalty alone does not prevent vacuous contexts; it must be combined with selectivity, nontrivial consequence, and anti-tailoring controls.

H4. A generator constrained only by coherence produces many valid but low-value structures; adding relation-seeking and consequence-seeking evaluation increases useful correspondence yield without eliminating the exploratory tail.

H5. Maintaining an explicit exploration budget increases discovery of novel coherent structures compared with greedy exploitation of known high-value operators.

All five are empirical hypotheses, not established conclusions.

## 11. Stop conditions and failure criteria

The proposed framework should be revised if:
- existing formalisms already capture all desired claims with no meaningful gap;
- the schema language cannot distinguish nontrivial constructions from tailored encodings;
- interestingness metrics are dominated by arbitrary reference distributions or encodings;
- generated-object novelty cannot be distinguished from syntactic mutation;
- verification costs make the proposed search intractable without useful approximation guarantees;
- the benchmark can be gamed while preserving high scores.

A successful initial result is modest: a small verifier correctly distinguishes common-foundation, tautological, permissive, partial, and genuine constructional correspondences, and a candidate generator recovers planted schemas under surface perturbation.
