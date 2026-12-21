# Indexed Higher-Order Relation Composition — Exact Prototype

**Status:** exact finite prototype for one class of compositional connections; the composition grammar is supplied.

## 1. Question

Can a learner discover higher-order relations by joining compatible roles in typed facts, without comparing every ordered pair of facts?

The implementation is research/higher_order_relation_join.py. It preserves the two premises and their provenance in each derived candidate.

## 2. Operation

A fact is a typed triple \((s,p,o)\) with provenance. A supplied composition rule such as

\[
\text{PARENT}\circ\text{PARENT}\Rightarrow\text{GRANDPARENT}
\]

allows a two-step path \((a,\text{PARENT},b)\), \((b,\text{PARENT},c)\) to generate the candidate \((a,\text{GRANDPARENT},c)\).

The indexed implementation builds a posting list keyed by subject, then for each first fact joins only against facts whose subject equals the first fact's object. It records the two premises as the derivation witness. The naive baseline checks every ordered pair.

If there are \(E\) facts and \(J\) compatible join pairs, the **join core** uses expected \(O(E+J)\) time and \(O(E)\) index storage, while the naive baseline checks \(E^2\) pairs. The implementation sorts facts and outputs for deterministic results, adding \(O(E\log E+J\log J)\) overhead. \(J\) can itself be quadratic when the relation graph has high-degree hubs; the indexed method is output-sensitive, not a universal subquadratic guarantee.

## 3. Exact sparse example

Construct 1,000 facts:

- 20 disjoint two-edge parent paths \(A_i\to B_i\to C_i\);
- 960 isolated parent edges with no compatible second edge.

Results:

| Method | Pair checks | Index lookups | Derived candidates |
|---|---:|---:|---:|
| Naive ordered all-pairs | 1,000,000 | 0 | 20 |
| Indexed subject join | 20 compatible pairs | 1,000 | 20 |

Both methods return exactly the same 20 grandparent candidates, each with its two source facts and provenance.

## 4. Hub stress case

Construct 40 facts around one hub:

- 20 incoming parent edges \(P_i\to H\);
- 20 outgoing parent edges \(H\to C_j\).

The join produces \(20\times20=400\) grandparent candidates and performs 400 compatible-pair checks. The output itself is quadratic in the two hub degrees. No index can avoid the cost of enumerating all 400 candidates if all are required.

## 5. Interpretation and limitations

The experiment demonstrates that typed role joins can avoid irrelevant pair comparisons when join keys are selective. It also shows that hubs can create genuine combinatorial output.

It does **not** demonstrate that:

- the learner can infer the composition rule from raw information;
- all important relations can be expressed as two-hop path compositions;
- the generated relation is true in the external world;
- the grammar is complete;
- the method is subquadratic on arbitrary graphs.

The composition grammar is supplied, and a generated relation is justified only relative to that declared rule and the two premises. Provenance is retained so a later validator can inspect the chain.

The prototype complements the typed feature index: inverted indexes generate candidate pairs from shared signatures, while typed joins generate higher-order candidates from complementary roles. Both depend on the adequacy of the representation and relation grammar.

## 6. Next experiments

1. Learn or propose composition rules rather than supplying them.
2. Add negative rules, type constraints, temporal scopes, and exceptions.
3. Measure join explosion under skewed degree distributions.
4. Compare bounded relation grammars with unconstrained graph-path enumeration.
5. Require independent tests for causal or empirical claims rather than treating formal composition as world validation.
