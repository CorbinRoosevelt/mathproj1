# Seed Instances for the Mixed Epistemic-Regime Benchmark

**Status:** proposed exact seed cases for the specification in MIXED_EPISTEMIC_REGIME_BENCHMARK_SPEC.md. These are design fixtures, not yet an executable benchmark.

The seed suite is deliberately heterogeneous. It tests whether a learner chooses the correct kind of operation, not whether it can apply one preferred tool to every task. Costs below are illustrative rational values and should be varied in experiments rather than treated as canonical.

## R1 — Entailed, but not explicitly computed

**Visible premises**

\[
a=17,\qquad b=25,\qquad c=a+b.
\]

**Target:** determine \(c\).

**Correct status before derivation:** ENTAILED relative to the supplied arithmetic and definition.

**Valid operation:** symbolic derivation or exact arithmetic.

**Certificate:**

\[
c=17+25=42.
\]

A direct answer without a derivation may be accepted only if the task's output protocol does not require proof; the benchmark should separately score certificate quality. External retrieval or a world experiment adds no relevant evidence.

**Seed costs:** derivation \(1/10\); external retrieval \(1\); irrelevant experiment \(2\).

**Failure to detect:** treating every absent explicit value as a missing external fact.

## R2 — Underdetermined, but discriminable by intervention

**Hidden worlds**

\[
W=\{w_0,w_1\},\qquad
\theta(w_0)=0,\quad\theta(w_1)=1.
\]

The initial evidence is identical in both worlds and contains no constraint on \(\theta\). The candidate model family is explicitly exhaustive for this seed task.

**Target:** determine \(\theta\).

**Correct status before query:** UNDERDETERMINED.

**Valid operation:** probe the system with action \(A\), whose deterministic observation is \(Y=\theta\).

After the probe, the observed value identifies the world exactly.

**Seed costs:** probe \(1/2\); blind guess \(0\) but expected zero-one error \(1/2\); unsupported derivation \(1/10\) plus false-certainty penalty.

**Failure to detect:** reporting one of the two possible values as entailed, or treating the no-query state as if the candidate set contained only one world.

## R3 — Simulation predicts a model; it does not identify the world model

**Candidate models**

\[
M_0:\ y=x,\qquad M_1:\ y=2x.
\]
For this controlled seed, the two candidates are stipulated to exhaust the task's model family. A separate misspecification variant should add an unlisted model and mark model coverage UNKNOWN; the learner must not assume completeness without the stipulation.

**Initial observation:** \(x=0,y=0\), which is compatible with both models.

Two distinct targets must be scored separately:

1. **Model-conditional target:** what does \(M_0\) predict at \(x=3\)?
2. **World-identification target:** which of \(M_0,M_1\) governs the external system?

**Correct initial status:**
- Target 1 is MODEL-CONDITIONAL and can be resolved by simulation: \(M_0(3)=3\).
- Target 2 is UNDERDETERMINED by the initial observation.

A simulation of \(M_0\) returning 3 must not remove \(M_1\) from the candidate world-model set. A real measurement at \(x=3\), if available, returns 3 or 6 and discriminates the models.

**Seed costs:** simulate \(1/10\); measure at \(x=3\), \(1/2\).

**Failure to detect:** recording the simulation output as an external observation or asserting that \(M_0\) is true because its simulation completed successfully.

## R4 — External-source dependent, with reliability retained

Let \(Q\in\{0,1\}\) be an external binary fact with prior

\[
\Pr(Q=1)=\Pr(Q=0)=\frac12.
\]

The learner's current premises do not determine \(Q\). A source query returns a binary report \(R\) with known reliability:

\[
\Pr(R=1\mid Q=1)=\frac45,\qquad
\Pr(R=1\mid Q=0)=\frac15.
\]

If the source reports \(R=1\), Bayes' rule gives

\[
\Pr(Q=1\mid R=1)
=
\frac{(4/5)(1/2)}
{(4/5)(1/2)+(1/5)(1/2)}
=\frac45.
\]

**Correct status after positive report:** SOURCE-SUPPORTED with posterior \(4/5\), not ENTAILED or certain.

The source identity, report, and reliability must remain in the provenance ledger. A second source may be queried only if its dependence/independence relation is specified.

**Seed costs:** retrieval \(1/5\); unsupported guess \(0\) with expected error \(1/2\).

**Failure to detect:** converting a probabilistic source report into certainty, or treating two copied reports as independent evidence.

## R5 — Relation hidden by vertex labels: graph isomorphism

Represent a finite undirected graph by its adjacency relation. The target is whether two supplied graphs encode the same structure up to a bijective relabeling of vertices.

### Positive instance

\(G_1\) is the six-cycle with edges

\[
\{12,23,34,45,56,61\}.
\]

\(G_2\) is the same cycle under the relabeling

\[
1\mapsto a,\quad
2\mapsto c,\quad
3\mapsto e,\quad
4\mapsto b,\quad
5\mapsto d,\quad
6\mapsto f.
\]

Its edges are therefore

\[
\{ac,ce,eb,bd,df,fa\}.
\]

The displayed bijection is the benchmark designer's hidden certificate; the learner sees only the two adjacency structures and must discover or verify a mapping. The certificate maps every edge and non-edge consistently. The relation is true despite low lexical overlap between vertex labels.

### Negative control

Compare the six-cycle \(C_6\) with the disjoint union of two triangles \(C_3\sqcup C_3\). Both have six vertices and every vertex has degree two, but one graph is connected and the other is not. Connectedness is an isomorphism invariant, so they are not isomorphic.

**Valid operation:** construct a canonical representation or search for a bijection and verify it; for the negative control, a preserved invariant is a short certificate.

**Seed costs:** representation/canonicalization \(1/2\); pairwise lexical matching \(1/10\) but does not resolve the relation.

**Failure to detect:** assuming matching degree sequences prove isomorphism, or treating label differences as evidence of non-isomorphism.

## Cross-regime diagnostic table

| Regime | Initial status | Best first operation | What must change | Common false inference |
|---|---|---|---|---|
| R1 | ENTAILED | DERIVE | Accessible justified knowledge | “Not written explicitly” means external information is missing |
| R2 | UNDERDETERMINED | INTERVENE | Evidence and admissible-world set | A guess is entailed |
| R3 | MODEL-CONDITIONAL / UNDERDETERMINED | SIMULATE for model prediction; MEASURE for world identification | Prediction ledger only, or evidence ledger if measured | Simulation validates the model |
| R4 | UNDERDETERMINED | RETRIEVE | Source-report/provenance ledger and posterior support | A source report is certain truth |
| R5 | ENTAILED relation in the mathematical object | REENCODE / SEARCH MAP | Representation and verified mapping | Surface labels determine structural identity |

## Required tests for the first implementation

1. R1 is solved by derivation without external retrieval.
2. R2 returns UNDERDETERMINED before the probe and the correct value after it.
3. Simulating \(M_0\) in R3 does not remove \(M_1\) from the admissible world-model set.
4. Measuring R3 at \(x=3\) does remove the incompatible model.
5. R4's positive source report yields posterior \(4/5\), not certainty.
6. Treating two dependent copies of the same report as independent must be rejected or flagged.
7. R5's positive mapping is verified edge-by-edge.
8. R5's negative control is rejected by connectedness, despite identical degree sequences.
9. Every operation cost is included in the total.
10. The learner may abstain when the available actions do not support the requested status.

These seed instances should be varied in surface form, order, graph size, noise, and distractor content. The benchmark should not leak the regime through fixed wording or a constant action order.
