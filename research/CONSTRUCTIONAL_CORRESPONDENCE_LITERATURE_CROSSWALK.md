# Literature Crosswalk: Constructional Correspondence, Analogy, Parametricity, and MDL

**Status:** preliminary source-grounded orientation, not a complete literature review. This note identifies established neighboring ideas and clarifies what the current project hypothesis must add or avoid claiming.

## 1. Main conclusion

The proposed idea is not an entirely unoccupied mathematical territory. Several established fields formalize important pieces:

- symbolic analogy models map structures between source and target domains and transfer statements;
- term anti-unification computes common generalizations by substitution;
- homomorphisms and functors preserve selected structure;
- parametricity derives uniformity and relational transfer from polymorphic typing;
- proof assistants formalize contexts, substitution, and proof transport;
- minimum description length balances model description against residual data fit to resist overfitting.

The project should therefore not claim to have invented structural correspondence, substitution-based connection, or explanatory compression. The potentially distinctive research question is how to integrate **open-ended formal-object generation, schema discovery, explicit preservation/transfer verification, anti-vacuity controls, and adaptive search** into one learning process.

## 2. Symbolic analogy and transfer

A useful open-access entry point is:

- *Towards a category theory approach to analogy: Analyzing re-representation and acquisition of numerical knowledge* (2017), https://pmc.ncbi.nlm.nih.gov/articles/PMC5589272/

The article describes symbolic analogy in terms of formal domain representations, an analogical map between source and target elements, and analogical transfer of knowledge. It also explores a categorical treatment of re-representation.

Relevance:
- supports the distinction between identifying a mapping and using it to transfer knowledge;
- treats re-representation as important, not just surface matching;
- provides a close neighbor to the source-object/target-object part of the proposal.

Open question for this project:
- Can the analogy map be generated from construction schemas with proof obligations, and can the system also invent new formal objects rather than only map already represented source and target domains?

### Primary references worth preserving

- G. D. Plotkin, *A Further Note on Inductive Generalization*: https://homepages.inf.ed.ac.uk/gdp/publications/MI6_further_note.pdf
- *Anti-unification and Generalization: A Survey* (IJCAI 2023): https://ijcai.org/proceedings/2023/736
- *Higher-Order Pattern Anti-Unification in Linear Time*: https://pmc.ncbi.nlm.nih.gov/articles/PMC6109779/

The IJCAI survey is particularly useful because it places first-order syntactic generalization in a broader family of generalization problems. The higher-order work matters because a common construction may require abstracting over operations/functions, not only replacing object-level constants with variables.

## 3. Anti-unification and common generalization

Anti-unification finds a least general generalization of terms or expressions: a common pattern from which examples can be obtained by substitution. This is close to the user's motivating example of replacing components in a statement or construction.

But syntactic anti-unification alone is insufficient:
- it may find common textual structure that has no mathematical significance;
- mathematically equivalent constructions can have very different syntax;
- type constraints, side conditions, proof dependencies, and semantic preservation need to be represented;
- a least general syntactic generalization need not be the most explanatory or useful schema.

Research question:
Can we define a typed, semantics-aware, proof-aware generalization problem, and what is its computational complexity? Can it produce a schema together with certificates of admissibility and preservation?

A useful baseline should implement ordinary syntactic anti-unification, then compare it with typed/semantic schema matching.

## 4. Homomorphisms, functors, and commuting diagrams

A homomorphism preserves specified operations between algebraic structures. A functor preserves identities and composition between categories. Natural transformations express compatible transformations between functors. Commuting diagrams express equality of paths or compatibility of constructions.

These notions already formalize many forms of “the same construction works in both places.”

Important distinctions:
- A homomorphism need not be an isomorphism.
- A functor need not be full or faithful.
- A map may preserve one operation but not all structure.
- A useful correspondence can be partial or asymmetric.
- A commuting diagram proves a particular compatibility claim, not unrestricted equivalence.

Thus the project should use preservation profiles rather than one generic label such as “same structure.”

Potential formal target:
A typed schema is a diagram or program in a signature. An instance maps schema positions into a target structure. A correspondence between instances is acceptable when specified operations and relations are preserved and the required diagrams commute. The exact preservation requirements are part of the claim.

### Primary reference

- John C. Reynolds, *Types, Abstraction and Parametric Polymorphism* (1983): https://people.mpi-sws.org/~dreyer/ats/papers/reynolds.pdf

Reynolds explicitly motivates generalizing homomorphic functions to relations in order to handle higher-order abstraction. This is conceptually close to the project's deliberate shift from identity/equality to relational preservation across substitutions.

## 5. Parametricity and relational interpretations

Parametricity is especially relevant because it explains why a term or program must behave uniformly across types/relations under suitable type-theoretic assumptions. Rather than checking arbitrary substitutions independently, one can derive relational properties from the polymorphic form of a definition.

A recent proof-transfer example:
- *Trocq: Proof Transfer for Free, With or Without Univalence* (2024), https://link.springer.com/chapter/10.1007/978-3-031-57262-3_10

The paper discusses parametricity translations and proof transfer. It is evidence that the combination of relational interpretation and proof translation is an active, concrete technical area.

Research implications:
- Search for constructions whose behavior is uniform under a class of substitutions.
- Derive transfer properties from schema form where possible, rather than enumerate every instance.
- Distinguish a theorem proved parametrically from a finite collection of tested substitutions.
- Investigate whether generated objects can be given relations that make them instances of existing parametric schemas.

Potential caution:
Parametricity is not a universal theory of all mathematical analogy. Its guarantees depend on the type theory, logical relation, and assumptions in the system.

### Useful orientation

- Simulation and bisimulation overview: https://www.pls-lab.org/Simulation_and_Bisimulation

This source gives the transition-system condition: each transition on one side must be matched by a corresponding transition on the other, with successor states remaining related. This is a good formal model for behavioral preservation, especially when a construction is a multi-step process rather than a single function.

## 6. Contextual equivalence, simulation, and bisimulation

In programming-language semantics, two programs or states can be compared by how they behave in contexts. Contextual equivalence asks whether no allowed context can distinguish them; simulation and bisimulation compare behavior step by step.

This suggests an important distinction for our theory:

- **Existential common context:** there exists a meaningful construction in which both objects participate.
- **Universal contextual equivalence:** all contexts in a declared class observe the objects as equivalent.
- **Simulation/transfer:** one object can reproduce or preserve selected behavior of another, potentially asymmetrically.

These are very different strengths. The current connection-discovery target is usually existential and construction-specific, not full contextual equivalence. The context class must be declared to avoid making a universal claim from one successful example.

## 7. Minimum description length and anti-overfitting

Core references:

- J. Rissanen, *Minimum Description Length* (Scholarpedia, 2008): https://www.scholarpedia.org/article/Minimum_description_length
- P. Grünwald, *Model Selection Based on Minimum Description Length* (2000): https://doi.org/10.1006/jmps.1999.1280
- P. Grünwald, *The Minimum Description Length Principle* (book and later survey materials): https://homepages.cwi.nl/~pdg/book/

MDL balances model complexity and the cost of encoding data given the model. This is directly relevant to the danger of a context tailored to observed objects: a model that merely memorizes examples should pay a high description cost or fail on held-out data.

However, ordinary MDL does not automatically measure mathematical depth or significance. Its result depends on the model class, coding scheme, data, and inferential objective. A short code can encode a trivial question; a restrictive model can be tailored to examples; a high-compression pattern may have little theorem-transfer value.

Therefore use MDL as one diagnostic:
- schema description length;
- residual cost for instances;
- cost of selecting the schema from a search grammar;
- held-out instantiation performance;
- sensitivity to equivalent encodings.

Do not call this a universal interestingness measure.

## 8. A sharper research gap

The current synthesis should be evaluated against the following proposed architecture:

1. **Generate:** create candidate formal objects, operations, axioms, representations, and questions, including exploratory candidates without known utility.
2. **Represent:** infer typed signatures, relations, operations, constraints, and provenance.
3. **Generalize:** search for candidate construction schemas across existing and generated objects.
4. **Map:** construct explicit correspondences between slots, components, operations, and outputs.
5. **Verify:** prove or test admissibility, validity, preservation, and transfer; find counterexamples.
6. **Evaluate:** report novelty, selectivity relative to a reference class, structural depth, transfer, generative reach, robustness, verification status, and cost.
7. **Adapt:** learn which generators, representations, and search operators yield useful discoveries under resource constraints.

This architecture may still be a synthesis of known ideas. Its research value would come from precise integration, new algorithms, guarantees, or empirical performance—not from renaming its components.

## 9. Sources and claims boundary

The sources above support only the specific neighboring concepts described. They do not establish that the full proposed architecture is novel, optimal, or mathematically unified.

The next literature pass should inspect primary sources on:
- Plotkin-style logical relations and Reynolds parametricity;
- anti-unification and least general generalization;
- category-theoretic models of analogy and representation change;
- contextual equivalence and bisimulation;
- proof transfer and formal theorem translation;
- MDL, stochastic complexity, and multiple-comparison/search-cost corrections;
- automated conjecture generation and theory formation.

A future novelty claim requires a systematic comparison against these literatures and should identify an exact technical gap.
