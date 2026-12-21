# Connection Discovery and Relevant Information Acquisition

**Status:** research hypothesis and programme design, not a universal optimality theorem.

## 1. Two distinct questions

There are two central operations in intellectual development:

1. Given an information set, how can a system recognize important relationships within it as efficiently as possible?
2. Given an information set, how can it acquire additional information that is relevant to improving, testing, or extending that set?

The first is the primary problem in this programme. The second should often be conditioned on the first: a candidate connection exposes missing premises, discriminating tests, boundary cases, and unresolved mechanisms. Search then becomes directed by the structure of the current understanding rather than by topical similarity alone.

Neither operation is reducible to prediction. Connection discovery includes conceptual reframing, analogy, causal/mechanistic inference, contradiction detection, mathematical unification, and the invention of new explanatory structures. Information acquisition includes finding evidence, counterexamples, definitions, methods, and observations that change what can responsibly be inferred or done.

## 2. What counts as a connection?

A connection is a proposed relation between two or more information-bearing objects, representations, processes, or claims. Useful relation families include:

- **Identity/equivalence:** two descriptions encode the same object, quantity, or behavior under a stated mapping.
- **Implication/dependence:** one claim, condition, or mechanism entails or constrains another.
- **Causal/mechanistic:** changing one factor changes another through a specified pathway.
- **Structural analogy:** distinct domains instantiate a common relational pattern, with a mapping that preserves relevant structure.
- **Composition:** several facts or mechanisms jointly produce a consequence not present in any one alone.
- **Constraint/complement:** one fact restricts, completes, or makes another interpretable.
- **Conflict:** claims cannot jointly hold under their stated assumptions.
- **Boundary/exception:** a case reveals the domain within which a relation is valid.
- **Operational correspondence:** a formal property explains an observed practical behavior, cost, or failure mode.

A superficial similarity is only a candidate generator. A connection earns confidence through explicit mapping, evidence, derivation, or a successful discriminating test.

## 3. Why all-pairs comparison is usually the wrong default

For (n) items, exhaustive pair comparison considers (n(n-1)/2) pairs, before considering triples or larger compositions. It wastes effort on pairs with no plausible relation and misses higher-order relations that are not visible pairwise.

The better target is not “compare everything.” It is “construct a representation that makes promising relations discoverable, then test only the candidates that matter.”

This does not establish one universally fastest algorithm. The best method depends on the representation, domain, noise, scale, cost of false positives, and whether relations are already known or must themselves be invented.

## 4. A proposed efficient connection-discovery loop

### 4.1 Parse claims into relational structure

Represent each information item, where feasible, using a compact record:

- entities, quantities, and variables;
- properties and states;
- conditions and scope;
- mechanisms, operations, and dependencies;
- assumptions and definitions;
- evidence and provenance;
- consequences and unresolved questions.

Preserve the original source and wording. The structured representation is an index, not a replacement for the source.

### 4.2 Build multiple complementary indexes

Do not rely on a single similarity measure. Maintain several views:

1. lexical/conceptual index for shared terms and meanings;
2. entity and property index;
3. relation/mechanism index;
4. mathematical-form index (equations, invariants, dimensions, constraints, symmetries);
5. causal/dependency graph;
6. provenance and evidence index;
7. unresolved-question and contradiction index.

Embeddings or semantic retrieval can accelerate candidate generation, but similarity is not evidence that a relation is true. A relation index can also be incomplete or biased by the ontology used to build it.

### 4.3 Generate candidates by more than resemblance

Candidate generation should include:

- shared predicates, mechanisms, constraints, or mathematical forms;
- complementary premises whose conjunction yields a new result;
- apparently inconsistent claims with potentially different assumptions or scopes;
- repeated patterns across different domains;
- common failure modes and boundary conditions;
- missing links in a causal or explanatory chain;
- higher-order combinations where no pair alone is informative.

A key research problem is how to discover the relation vocabulary itself rather than assuming it is supplied in advance.

### 4.4 Diagnose the candidate's epistemic status

Before deciding to “look for more information,” ask what is already true of the proposed relation relative to the current evidence and model:

- Is it already explicit but unlinked?
- Is it entailed but not yet derived?
- Does a change of representation expose it without adding evidence?
- Is it only a conjecture or an abductive explanation?
- Do admissible models disagree, making it underdetermined?
- Does it concern a model's predicted behavior, or the external system's actual behavior?
- Does it depend on a source, measurement, or premise outside the current evidence?

This diagnosis determines the valid next operation. A theorem prover or exact calculation may settle an entailed relation; a representation change may make an invariant visible; a simulation can calculate a model-conditional consequence; an intervention can discriminate external models; and literature search can acquire an external premise. These are not interchangeable tests. In particular, a simulation cannot be used as an observation that validates the model it simulates.

The same proposed connection can move through several statuses: generated as a conjecture, shown to follow from assumptions, tested against a counterexample, and later revised when the model class proves incomplete. Preserve that history rather than overwriting the original candidate with its latest status.

### 4.5 Rank by expected intellectual consequence

A candidate connection should receive priority when validating it could:

- explain many otherwise separate observations;
- derive consequences not used to construct it;
- reduce unexplained structure without hiding important exceptions;
- transfer to a genuinely new setting;
- resolve a contradiction or reveal incompatible assumptions;
- improve a practical diagnosis or intervention;
- expose a high-value missing fact or test.

A provisional priority score can combine expected explanatory reach, novelty, testability, transfer potential, practical consequence, uncertainty, and verification cost. This is a decision aid, not a universal scalar measure of connection quality.

### 4.6 Test and update the representation

For each high-priority candidate:

1. state the relation precisely;
2. specify the mapping and its domain;
3. derive at least one consequence not used to propose it;
4. seek a counterexample or discriminating case;
5. check provenance and alternative explanations;
6. record confidence and unresolved assumptions;
7. revise the information representation if the relation exposes a better set of concepts or variables.

The loop should permit rejection. A system that only accumulates links will produce an increasingly dense but unreliable network.

### 4.7 A sparse candidate-generation strategy and its limits

If there are \(N\) information items, naive all-pairs comparison creates \(N(N-1)/2\) candidate pairs before higher-order relations are considered. A first efficiency hypothesis is to use typed inverted indexes to generate a sparse candidate set.

For each item \(i\), let \(F_i^{(k)}\) be its features under index type \(k\), such as mechanism, variable-role, mathematical signature, entity/property, constraint, or provenance. For a feature \(f\), let \(P_f\) be the posting list of items carrying it. Candidate pairs can be generated as

\[
C=\bigcup_f\{\{i,j\}:i,j\in P_f,\ i<j\}.
\]

The raw number of pair occurrences is bounded by

\[
M=\sum_f { |P_f| \choose 2},
\]

before duplicate pairs are removed. When features are selective and posting lists are sparse, \(M\) can be far smaller than \(N(N-1)/2\). In the worst case, a feature shared by nearly every item still creates quadratic work. Common-feature downweighting, posting-list caps, and sampling can reduce cost, but aggressive pruning can also erase a genuine shared mechanism. Maintain multiple indexes and measure candidate recall rather than assuming sparsity is free. If a posting of size k contains the only available signal and all pairs are symmetric, any generator guaranteeing recall 1 over arbitrary positive-pair placement must enumerate all binom(k,2) pairs; additional structure is needed to break that symmetry.

Higher-order connections can be generated by bounded relational joins or motif templates over typed features. Their cost depends on join selectivity and can grow rapidly with arity. An exact one-step composition prototype is documented in [Indexed Higher-Order Relation Composition](HIGHER_ORDER_RELATION_JOIN_EXPERIMENT.md); it contrasts sparse joins with a hub whose output itself is quadratic. A practical first system should use a finite, revisable grammar of low-arity compositions, then expand it when validated discoveries reveal a missing pattern.

The proposed computational architecture is therefore:

1. parse and preserve the source items;
2. construct complementary typed indexes;
3. generate a high-recall sparse candidate set from selective postings and bounded joins;
4. rank candidates by expected explanatory consequence and verification cost;
5. diagnose each candidate's epistemic status;
6. choose a valid derivation, transformation, computation, simulation, intervention, retrieval, or falsification operation;
7. retain validated and rejected candidates with provenance, then update the indexes and relation grammar.

This is a scaling hypothesis, not an established complexity improvement for arbitrary information sets. A benchmark must compare all-pairs, semantic-nearest-neighbor, typed-index, and hybrid candidate generation at matched compute budgets, reporting both recall of important hidden relations and cost per validated discovery. An exact synthetic prototype with a planted broad-mechanism failure mode is documented in [Typed Relation Index — Exact Prototype Experiment](TYPED_RELATION_INDEX_EXPERIMENT.md); it tests candidate volume/recall only, with features supplied rather than learned. The feature-extraction uncertainty is separately analyzed in [Typed Relation Index — Exact Feature-Extraction Noise Model](TYPED_RELATION_INDEX_FEATURE_NOISE.md), which contrasts union and intersection across independent representations.

## 5. Relevant information acquisition and latent expansion

Once a candidate connection or explanatory gap is explicit, formulate the next search as a question that could change a belief, model, or action.

High-value search targets often include:

- a missing premise needed for a derivation;
- an observation on which competing hypotheses disagree;
- a counterexample to a proposed generalization;
- a boundary case that identifies the scope of a rule;
- a measurement of an unknown parameter;
- an alternative mechanism that could explain the same observation;
- a practical implementation detail that could invalidate an idealized account;
- a source that can establish provenance or resolve a disputed claim.

Search priority should reflect expected change in the relevant understanding or decision, not just expected reduction in abstract uncertainty. A fact can reduce uncertainty but be irrelevant to the current problem; another fact can have modest information gain yet decisively distinguish two important models.

Search must also account for source reliability, access cost, latency, observation/censoring, and the risk that the query process itself changes what is observed.

### 5.1 External evidence acquisition is only one kind of expansion

Not every gap calls for a new source or observation. Sometimes the next operation is internal derivation, exact computation, proof search, numerical exploration, simulation, or representation change. These can expose consequences already implicit in the current premises or model, improving the learner's accessible knowledge without adding a new world-evidence premise.

It is useful to distinguish:

- **Evidence acquisition:** add a new observation, source report, measurement, or externally supplied premise, with provenance and uncertainty.
- **Latent consequence discovery:** derive or compute a consequence already fixed by the current premises/model.
- **Representational expansion:** change variables, abstraction, coordinates, or relation vocabulary so that a previously inaccessible structure becomes expressible or discoverable.
- **Hypothesis expansion:** add candidate explanations or models that may account for current observations; this expands the search space, not the evidence.

These operations can be interleaved. The next action should be selected only after diagnosing which kind of gap is present. The broader taxonomy, state separation, and exact examples are developed in [Latent Discovery and Epistemic Action Selection](LATENT_DISCOVERY_AND_EPISTEMIC_ACTION_SELECTION.md).

## 6. The proposed coupling

A compact cycle is:

[
	ext{information}
	o 	ext{representation}
	o 	ext{candidate relations}
	o 	ext{tests}
	o 	ext{revised relations}
	o 	ext{targeted questions}
	o 	ext{new information}.
]

The cycle is recursive. New information can alter the representation and relation vocabulary; a new connection can expose an entirely new research direction. Thus connection discovery is not a one-time graph-building stage. It is an ongoing process of reorganizing what is known.

The most important efficiency gain may come from this coupling: use current structure to decide what to seek, and use acquired evidence to improve the structure that guides the next search.

## 7. A more explicit objective

Let (I) be the current information state, (R) a candidate relation, (q) a possible inquiry, and (B) a resource budget. A useful research objective is not simply to maximize the number of edges in a knowledge graph. It is to choose a sequence of relation tests and inquiries that maximizes the expected improvement in a declared capability profile under budget (B).

That profile may include explanatory coverage, validated novelty, structural transfer, practical diagnosis, calibration, and robustness. The profile should remain multidimensional until evidence supports a principled aggregation.

For a query (q), one possible decision-theoretic quantity is:

[
operatorname{Value}(qmid I)
=
mathbb E!left[
U(I_{q})-U(I)
mid I,q
ight]
-operatorname{Cost}(q),
]

where (U) must be declared for the task and should reward improved understanding or capability, not merely a benchmark score. This expression is a framework for specifying a problem, not a claim that (U) is already known or universally measurable.

## 8. Experiments needed

A useful benchmark should compare methods on controlled information sets where the underlying relational structure is known to the experimenter but not disclosed to the learner.

Candidate experimental families:

1. **Pairwise versus indexed discovery:** compare exhaustive pair comparison with typed indexes and relation-directed retrieval as the information set grows.
2. **Surface similarity versus structural analogy:** construct domains with high lexical similarity but different mechanisms, and low lexical similarity but shared structure.
3. **Higher-order composition:** include cases where the important consequence requires three or more facts and pairwise association is uninformative.
4. **Contradiction and scope:** include claims that appear inconsistent but become compatible after assumptions, units, or domains are made explicit.
5. **Ontology revision:** include cases where the supplied categories conceal the relation and a new variable or representation is needed.
6. **Connection-directed search:** compare generic topic search with searches generated from explicit gaps and competing hypotheses.
7. **Counterexample-directed search:** test whether seeking boundary cases improves relation validation and reduces false generalization.
8. **Practical/fundamental cross-check:** require both deriving operational consequences from a mechanism and revising the mechanism when observed behavior conflicts with it.
9. **Resource scaling:** measure quality against time, queries, tokens, computation, and human verification effort.
10. **Adversarial distractors:** add plausible but irrelevant facts, spurious correlations, duplicated claims, and unreliable sources.

Report precision and recall of validated relations, time-to-first-important-connection, explanatory coverage, novel consequence quality, transfer, false-link rate, search cost, and performance under distribution shift. Do not reduce the benchmark to one prediction score.

## 9. Main open questions

1. What is the smallest useful relational representation that preserves enough structure for discovery without imposing a rigid ontology?
2. Which candidate-generation strategies give the best recall per unit cost?
3. How can a learner invent new relation types rather than only classify relations from a predefined vocabulary?
4. How can it recognize when a connection is genuinely explanatory rather than merely correlated or rhetorically attractive?
5. What makes a connection valuable across domains, and how can transfer be tested without rewarding superficial analogy?
6. How should higher-order relations be discovered without combinatorial explosion?
7. Can one derive principled stopping rules for connection search?
8. How should relation discovery and information acquisition be jointly optimized when queries are costly or observations are censored?
9. How can practical anomalies guide revisions to fundamental models without overfitting to isolated cases?
10. Which common mathematical principles—compression, invariance, causal intervention, compositionality, search, and feedback—actually unify these operations, and where do they fail to?

## 10. Current working thesis

The primary bottleneck in intellectual capability may often be neither storage nor raw information acquisition, but the ability to discover, validate, and reorganize relationships among what is already available.

A strong learner should not merely find more facts. It should repeatedly discover what follows from the facts, what does not follow, what is missing, which relationships survive testing, and which new questions become worth asking.

This thesis is provisional. The next step is to build controlled tasks that distinguish genuine relation discovery from semantic matching, memorized associations, and unverified link generation.
