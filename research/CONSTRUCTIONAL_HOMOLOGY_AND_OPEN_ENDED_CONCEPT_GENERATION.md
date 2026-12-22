# Constructional Homology, Substitution, and Open-Ended Concept Generation

**Status:** coordinator synthesis of a developing research hypothesis. This note records a conceptual direction, not an established general theory or theorem. Definitions below are provisional and intended to be criticized, refined, and tested.

## 1. Motivation: connection is more than association

The working problem is: given an information state, what does it mean to discover a connection between abstractions or mathematical objects that may already be known to be related?

Several weak answers are inadequate:

- Both objects are formalizable in the same foundational theory (for example, ZFC). This is usually too indiscriminate to reveal subject-specific structure.
- They share a word, superficial feature, or arbitrary selected pair of elements.
- A sufficiently unconstrained construction can be made to accept almost anything.
- A short description is not automatically explanatory: a simple question can have a simple answer while saying almost nothing.
- Similarity is not enough. The important issue is whether features can participate in corresponding constructions and whether the correspondence preserves something mathematically meaningful.

A promising hypothesis is that a connection can often be discovered by finding **homologous structural roles**: components of distinct objects that can occupy corresponding positions in a meaningful construction, with specified aspects of the construction preserved or related.

The word *homology* is used here provisionally in the broad sense of structural-role correspondence. It is not intended to identify this notion with homology in algebraic topology, nor to imply that common foundational origin by itself establishes a correspondence.

## 2. Construction contexts and substitution

A useful starting point is a mathematical context with one or more typed holes.

Write a context as

\[
C[\square_1,\ldots,\square_n].
\]

A context can encode a term, proof fragment, construction, diagram, algorithm, definition, or chain of inference. Its slots have types and side conditions. Substituting objects into the slots yields an instance.

For a one-hole context, let \(\operatorname{Adm}_C\) be the admissible substitutions and let \(\operatorname{Valid}(C[x])\) mean that the resulting construction is well-formed and meets its stated validity conditions. Then:

\[
A\ R_C\ B
\quad\Longleftrightarrow\quad
A,B\in\operatorname{Adm}_C
\ \text{and}\
\operatorname{Valid}(C[A])\land\operatorname{Valid}(C[B]).
\]

This is only a weak *co-instantiability* relation. It is not yet enough to establish an interesting connection. A vacuous context, an excessively permissive type, or a context tailored after seeing both inputs can make the condition trivial.

A stronger account records what is preserved. Let \(O_C(x)\) be the construction's output, possibly a structured object, proposition, proof, or behavior. A correspondence between instances may be represented by a map or relation \(\psi\) satisfying an appropriate compatibility condition. In the functional case:

\[
\psi(O_C(A))=O_{C'}(\phi(A)).
\]

More generally, the requirement may be a commuting diagram, a simulation relation, a bisimulation, a proof transformation, preservation of an invariant, or a specified implication between outputs. Equality is not required. Nor must every part of the input or output be preserved.

The key is to state explicitly:
1. which slots correspond;
2. which properties and operations are required for admissibility;
3. which steps of the construction are preserved;
4. which conclusions or behaviors correspond;
5. which aspects are allowed to differ.

## 3. From one coincidence to a structural schema

A single pair of successful substitutions can be accidental. A stronger discovery identifies a reusable schema and its conditions.

Represent a schema provisionally as

\[
\mathcal C=(V,E,\tau,\Sigma,\mathcal O),
\]

where:
- \(V\) are component positions or slots;
- \(E\) records dependencies, operations, and inferential links;
- \(\tau\) assigns types or structural signatures to slots;
- \(\Sigma\) gives axioms, side conditions, and validity obligations;
- \(\mathcal O\) specifies observable outputs or consequences.

An instantiation \(\theta\) assigns mathematical objects to the slots. It is valid when the typing and constraints are satisfied and the required construction is justified.

Two objects or domains are connected in a constructional sense when they admit instantiations of a common or corresponding schema, and a nontrivial part of its structure is preserved or translated between those instances.

This generalizes pairwise feature matching. The relevant unit may be a whole configuration of objects and operations, not one isolated feature. A theorem, proof, algorithm, or mathematical mechanism may be homologous across domains even when its surface notation and individual objects differ substantially.

## 4. What makes a substitution mathematically meaningful?

A useful hierarchy of claims:

1. **Syntactic substitutability:** the expression remains well-formed after replacement.
2. **Admissible instantiation:** the replacement satisfies the context's types and side conditions.
3. **Validity preservation:** the resulting construction or proof remains valid.
4. **Conclusion preservation:** corresponding instances establish the same form of conclusion.
5. **Structural preservation:** relevant operations, dependencies, invariants, or inferential steps are preserved.
6. **Systematic generalization:** a stated class of objects can instantiate the schema under explicit conditions.
7. **Transfer and consequence:** the correspondence allows results, methods, constraints, or constructions to move between instances.

These are not necessarily a strict hierarchy in every formal setting. For example, a relation may preserve a useful simulation behavior without preserving a theorem in exactly the same form. The point is to label the strength of the demonstrated correspondence rather than call every successful substitution equally strong.

A proof that uses only properties \(p,q,r\) of an object may be generalized to any object satisfying \(p,q,r\). Discovering the *actual requirements* of a construction is often more important than noticing that two examples both work.

## 5. Existing mathematical frameworks to compare

This proposal is not claimed to be new mathematics in isolation. It is a possible synthesis of familiar ideas, and should be tested against them.

- **Logical contexts and substitution:** typed terms, capture-avoiding substitution, admissible rules, and preservation of derivability.
- **Universal algebra:** structures specified by operations and equations; homomorphisms preserve selected operations.
- **Model theory:** interpretations, definability, elementary equivalence, and transfer of statements between structures.
- **Category theory:** morphisms, functors, natural transformations, universal properties, and commuting diagrams.
- **Parametricity:** uniform behavior across types or structures, often yielding “free” consequences from limited assumptions.
- **Program semantics:** contextual equivalence, refinement, simulation, and bisimulation.
- **Anti-unification and program synthesis:** finding a common generalization of expressions or programs. Syntactic anti-unification is too weak by itself because mathematical constructions may be structurally equivalent despite very different surface forms.
- **Analogical reasoning and structuralism:** correspondence between roles and relations rather than resemblance of isolated objects.

A research task is to determine whether a sufficiently general formalism already exists for the intended notion, what it omits, and whether a new synthesis is needed. Avoid relabeling a known framework without identifying a precise gap.

## 6. Shared foundations do not establish interesting homology

If objects \(A\) and \(B\) can both be encoded in ZFC, this demonstrates common formalizability, not a substantive relation between their internal mathematical structures.

A foundational context may be useful for metamathematical questions, consistency, formalization, or proof transport. It is not automatically uninteresting. Its value depends on what it establishes. But the fact that nearly all ordinary mathematics can be encoded in a common foundation has little discriminatory power for most domain-level connection questions.

Therefore distinguish:
- **substrate commonality:** both objects are expressible in a shared formal foundation;
- **role correspondence:** selected components occupy corresponding positions in a construction;
- **structural preservation:** operations, constraints, or invariants are preserved;
- **inferential transfer:** results or proof methods transfer;
- **explanatory/generative value:** the correspondence explains phenomena or opens new constructions and questions.

A shared substrate is not a substitute for demonstrating the latter forms of structure.

## 7. Interestingness: why raw length and raw compression fail

A motivating intuition is that replacing a very complex object with another very complex object inside a compact construction may be more surprising than replacing two tiny symbols. Descriptive complexity and minimum description length are natural tools to investigate.

However, raw character count is a poor proxy for mathematical complexity. A 10,000-character repetition can have a tiny description; an irregular object of the same length may have much higher algorithmic complexity.

Kolmogorov complexity \(K(x)\) is a theoretical ideal: shortest program length relative to a universal description language. It is uncomputable in general and invariant only up to an additive constant dependent on the universal machine. Practical approximations are representation- and compressor-dependent.

A naive ratio such as

\[
\frac{K(A)+K(B)}{K(C)}
\]

is not a defensible interestingness score. It can reward a trivial context that asks almost nothing of the objects. It can also be gamed by embedding the objects in a bespoke context.

Likewise, selectivity alone is inadequate. A context that accepts only the exact object named in its definition is highly selective but tautological. A context that accepts almost every mathematical object may be valid but uninformative.

A selectivity quantity such as

\[
-\log \Pr_{X\sim\mu}[\operatorname{Valid}(C[X])]
\]

is meaningful only relative to a specified reference distribution \(\mu\), object universe, encoding, and admissibility convention. There is no uniform counting measure over arbitrary infinite mathematical universes. Changing the reference class can reverse what appears surprising.

### 7.1 A more careful explanatory-compression question

Rather than asking only how short \(C\) is, ask how well a compact, independently specified schema accounts for the instances and their behavior.

One possible MDL-style comparison is:

\[
L(C)+\sum_i L(x_i\mid C,\text{role data})
\]

against an appropriate independent-description baseline such as

\[
\sum_i L(x_i).
\]

The difference estimates description savings under a declared coding scheme. But this is only useful if:
- the schema language and coding scheme are specified independently of the examples, or the search cost for selecting the schema is charged;
- the schema does not simply quote or encode the instances;
- residual descriptions include the information needed to identify each instantiation;
- validity and proof obligations are actually checked;
- the comparison uses an appropriate reference class and accounts for representation changes.

Compression is evidence of shared regularity under a coding model, not a universal measure of mathematical significance.

### 7.2 Optional analysis, not a required catalogue

The dimensions below can be useful when comparing candidates for a particular research purpose, but they are not mandatory measurements attached to every connection. The minimal working account is simpler: identify the structures or roles being related, state the correspondence, demonstrate its use in a meaningful construction, and record what has actually been preserved or transferred.

A connection need not receive a numerical score or a complete profile before it can be understood. Additional dimensions should be introduced when they answer a concrete question—for example, why one candidate is more useful for a task, how robust a proposed transfer is, or how much search effort a discovery required.

When such analysis is useful, possible dimensions include:

- **Novelty:** was the schema or correspondence already explicit in the learner's state?
- **Structural depth:** how many meaningful components, operations, and dependencies participate?
- **Selectivity:** how strongly do the conditions constrain admissible instances relative to a declared reference class?
- **Explanatory compression:** how much independent structure is accounted for without hiding exceptions or encoding the examples?
- **Inferential reach:** what nontrivial consequences become derivable?
- **Transfer power:** which theorems, methods, or constraints can be transported?
- **Generative reach:** how broad and mathematically coherent is the family of valid instantiations?
- **Robustness:** does the correspondence survive reasonable changes of representation and encoding?
- **Verification status:** are the mappings, side conditions, and conclusions proved, computed, conjectured, or merely analogized?
- **Cost:** what search, proof, computation, and human verification resources were required?

These dimensions can conflict. A narrow theorem may have high precision and low generative reach; a broad abstraction may have substantial reach but weak selectivity. The research should characterize trade-offs rather than assume one universally best connection.

## 8. Open-ended generation: learning must expand its conceptual vocabulary

Connection discovery alone is insufficient. A learner constrained to its current ontology and accepted categories may never consider a novel object or operation.

The pleccative-number meme is a useful motivating example of unconstrained conceptual invention: introduce a third sign/direction, then ask what formal rules could govern it. The idea need not be useful at the moment of invention. It becomes investigable once its objects, operations, and axioms are specified.

Do not treat a meme's proposed arithmetic as established mathematics. Any specific interpretation must define its operations and prove the desired properties. In particular, a multiplication rule among three sign-like labels does not by itself supply a coherent addition, an ordered field, or a number system with all familiar laws.

A generative learner should be able to propose new:
- objects, elements, and categories;
- operations and relations;
- axioms and constraints;
- dimensions and representational schemes;
- combinations of structures;
- generalizations and specializations;
- interpretations of existing formal systems;
- questions and conjectures.

Candidate generation operators include:
1. add/remove/alter an element or type;
2. add, modify, or remove an operation;
3. relax or strengthen an axiom;
4. change a relation (order, equivalence, topology, dependency);
5. add a dimension or new degree of freedom;
6. combine structures from different domains;
7. generalize a parameter or replace a concrete object by a family;
8. specialize to an unusual boundary case;
9. change representation or interpretation;
10. construct a counterfactual formal system.

Generation should not be restricted to local mutations of known concepts. It should include combinations and transformations whose results have no current label or accepted role. At the same time, generated candidates must be made precise enough to investigate.

## 9. Generation and relational discovery form a recursive loop

A proposed cycle:

\[
\text{current information}
\to
\text{new formal objects}
\to
\text{candidate construction schemas}
\to
\text{substitution and structural tests}
\to
\text{new consequences and questions}
\to
\text{revised information and generators}.
\]

More explicitly:

1. Generate candidate objects or formal systems, including some with no immediate application.
2. Check basic well-formedness and consistency relative to stated axioms where feasible.
3. Characterize their properties, operations, invariants, and constraints.
4. Search for contexts in which they can participate.
5. Search for existing objects that can instantiate corresponding contexts.
6. Test whether the apparent homology preserves meaningful structure.
7. Derive consequences, seek counterexamples, and attempt transfer.
8. Use the new correspondences to propose further objects, abstractions, and questions.
9. Update the generator based on which search operators produced valuable and verifiable discoveries.

This is not a strict pipeline. New objects can suggest a representation; a representation can reveal a relation; a relation can motivate a new object; a failed construction can expose a missing axiom or a useful boundary case.

## 10. Avoiding conservatism without rewarding arbitrary novelty

A learning algorithm should not rank ideas solely by similarity to known concepts or immediate utility. That would make the existing ontology a ceiling on future discovery.

Use several complementary generation modes:

- **Exploitative:** elaborate known useful structures and proven gaps.
- **Structural extrapolation:** extend patterns, dimensions, or operations.
- **Constraint perturbation:** deliberately change axioms and inspect consequences.
- **Combinatorial:** combine components across domains.
- **Counterfactual:** ask what follows under alternative formal assumptions.
- **Unmotivated exploration:** investigate coherent candidates without an application hypothesis.
- **Adversarial:** generate objects that challenge the current ontology, invariants, or presumed limits.

Evaluation should also be plural:
- formal coherence and consistency relative to declared axioms;
- mathematical richness and nontrivial consequences;
- unexpected constructional homologies;
- theorem transfer and generalization;
- ability to solve or reframe problems;
- useful applications when present;
- novelty relative to the learner's current information state;
- cost of formalization, proof, and investigation.

Use an exploration budget or explicit novelty-seeking policy so that exploitation of known categories does not consume all resources. Novelty is not evidence of truth or value, but lack of immediate utility is not evidence of worthlessness.

## 11. A provisional formal architecture

A learner's state should include more than a set of facts:

\[
S=(E,K,\mathcal M,\mathcal R,\mathcal G,H,B),
\]

where:
- \(E\): evidence, axioms, assumptions, and provenance;
- \(K\): explicit representations, derivations, and accessible justified claims;
- \(\mathcal M\): considered mathematical models and formal structures;
- \(\mathcal R\): representations, signatures, and relation/construction vocabularies;
- \(\mathcal G\): available generative transformations and learned generation policies;
- \(H\): candidate objects, schemas, conjectures, and rejected hypotheses;
- \(B\): resource budgets (time, computation, queries, proof effort, verification).

Actions include generation, representation change, extraction, deduction, proof search, computation, simulation, external retrieval, and empirical intervention. Each action has a distinct validity contract and state update. A simulation establishes consequences of its model, not truth of the model; a conjecture is not a theorem; a generated object is not automatically coherent or useful.

The meta-learner selects actions adaptively. Its objective should be task-relative and multi-dimensional, not a universal scalar called intelligence or interestingness.

## 12. Research questions and proposed tests

### Formal questions

1. Can constructional homology be defined in a general formal language encompassing logical contexts, proof transformations, algebraic homomorphisms, functors, simulations, and invariant-preserving maps?
2. What is the right notion of a construction schema when the two instances have different surface forms and even different intermediate steps?
3. Can the essential assumptions of a proof or construction be extracted, yielding a minimal or canonical admissibility signature?
4. When does co-instantiability become a substantive structural correspondence rather than a vacuous common context?
5. How should partial preservation, asymmetric transfer, and many-to-many correspondence be represented?
6. Can the family of valid instantiations of a schema be characterized, rather than only exhibiting two examples?

### Interestingness questions

7. Which reference distributions or complexity priors make selectivity meaningful for mathematical objects?
8. Can MDL-style explanatory compression be made robust to the choice of encoding and resistant to schema overfitting?
9. How can consequence, transfer, and generative reach be measured without confusing quantity with importance?
10. Can a connection's value be estimated before all its consequences are known, without suppressing discoveries whose significance is initially obscure?

### Generation questions

11. What formal operators generate novel objects and theories while preserving investigability?
12. How can a learner search beyond its current ontology rather than merely recombine existing labels?
13. How can generation be guided by structural opportunities without making immediate usefulness a hard prerequisite?
14. How can failed constructions and counterexamples improve the generator rather than simply be discarded?
15. What is the computational cost of searching spaces of schemas, substitutions, and formal systems, and which indexing/pruning methods preserve recall?

### Benchmark ideas

Build controlled tasks with:
- pairs of surface-dissimilar proofs that instantiate the same schema;
- surface-similar arguments whose logical mechanisms differ;
- trivial common-foundation links (e.g. mere formalizability in ZFC);
- contexts that are deliberately overgeneral or tailored to the examples;
- genuine transfer tasks where a theorem or method works in a new domain;
- higher-order connections requiring three or more components;
- generated formal systems with both coherent and inconsistent variants;
- unconventional but coherent objects with delayed or hidden usefulness;
- counterexamples where a proposed correspondence preserves some structure but not the property claimed;
- encoding perturbations to test representation robustness.

Measure candidate recall, false-link rate, proof/verification success, transfer success, novel consequence quality, schema generality, robustness, search cost, and performance under distribution shift. Include human review for significance judgments, while recording disagreement rather than pretending that “interestingness” has an objective universal label.

## 14. Simplified working objective: structural connection discovery

The current coordinator/user synthesis is developed in [Structural connection discovery between mathematical abstractions](STRUCTURAL_CONNECTION_DISCOVERY.md). The working objective is to discover and demonstrate meaningful structural correspondences between abstractions derived from a common axiomatic foundation.

The minimal picture is deliberately economical: a candidate connection identifies possible homologous structures or roles; an established connection demonstrates how their correspondence matters in a meaningful construction and states what is preserved, transformed, or lost. A common foundation is the search environment, not evidence of substantive connectivity.

The proposed search is coarse-to-fine: generate points of contact, compare roles at multiple levels, change representations or construct intermediate abstractions when direct comparison fails, test substitutions in meaningful contexts, and follow verified consequences. Symmetry is one useful heuristic among several. Failed candidates and precise obstructions are also informative.

The dimensions in §7.2 are optional analytical tools for particular research questions, not a required scorecard or part of the minimal definition. The theory should acquire additional complexity only when examples and experiments demonstrate a need for it.

## 13. Provisional synthesis

The strongest current hypothesis is:

> **Connection discovery is the identification or construction of a nontrivial structural correspondence between components, objects, or whole systems, demonstrated by their participation in common or corresponding constructions under explicit conditions. The significance of a connection lies not merely in shared foundations or compact description, but in the structure it preserves, the constraints it reveals, and the consequences, transfers, and further constructions it makes possible.**

A complementary hypothesis about learning is:

> **A capable learner must not only discover structure among represented objects; it must expand the space of objects, representations, operations, and questions it can consider, then investigate the new structures it generates.**

The two hypotheses are coupled. Generative capacity expands the domain of possible connections; relational discovery evaluates and organizes the generated possibilities; the resulting discoveries reshape future generation.

This is a research direction, not a settled definition. The next step is adversarial comparison with established formalisms and small executable benchmarks, not premature declaration of a universal theory.
