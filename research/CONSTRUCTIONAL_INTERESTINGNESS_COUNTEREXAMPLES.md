# Counterexamples for Measuring Constructional Interestingness

**Status:** conceptual and mathematical audit. The examples are deliberately simple; they are designed to falsify naive scores before those scores are used in a learner.

## 1. Why the raw substitution-size intuition needs qualification

A large object substituted into a short context can be suggestive, but object length is not itself evidence of a deep connection.

Let \(A\) and \(B\) be long descriptions. Several cases must be separated:

- The descriptions are long because of redundant notation or repetition.
- The objects have high intrinsic descriptive complexity.
- The context genuinely uses substantial internal structure of both objects.
- The context ignores almost all of each object and merely accepts them as arbitrary inputs.
- The context embeds the complete descriptions of \(A\) and \(B\), making the apparent commonality tautological.

Only the third case directly supports the intuition of a deep constructional correspondence, and even then consequence and transfer must be examined.

## 2. Counterexample: shared foundational encoding

Let \(U\) be a universal formal foundation and let \(e_A,e_B\) be encodings of two mathematical objects.

The context

\[
C_U[x] := \text{“there exists a valid encoding of }x\text{ in }U\text{”}
\]

may accept a vast range of ordinary mathematical objects. It can be short and both \(A\) and \(B\) can be very complex.

But the context may say nothing about the internal structures that distinguish \(A\) and \(B\). Its acceptance is a consequence of the breadth of the foundational representation scheme.

Conclusion: high input complexity plus short common context does not imply a significant connection.

## 3. Counterexample: the tailored singleton predicate

For a fixed object \(A\), define:

\[
C_A[x] := (x=A).
\]

This context accepts exactly one object. Relative to a reference distribution \(\mu\), its selectivity is:

\[
S_\mu(C_A)=-\log \mu(A).
\]

If \(A\) is rare, this can be arbitrarily large. Yet the context has no explanatory value: it simply names the target.

For two objects, use:

\[
C_{A,B}[x,y] := (x=A)\land(y=B).
\]

This can be made maximally selective while encoding the answer. Selectivity without an anti-tailoring or description-cost control is therefore not a useful interestingness measure.

## 4. Counterexample: universal permissive context

Let:

\[
C_\top[x] := \text{true}.
\]

This context accepts every object, is maximally broad, and can have a tiny description. It provides no discriminative information and no nontrivial consequence.

Thus neither maximal breadth nor minimal context complexity is sufficient.

## 5. Counterexample: syntactic overlap without semantic preservation

Consider two expressions that share the same syntax tree shape but interpret an operation symbol differently. One may use ordinary addition, while the other uses a non-associative binary operation.

A syntactic matcher can report a perfect match, while a construction that relies on associativity is valid in only one structure.

Therefore the schema must declare operation semantics and proof obligations. Matching syntax is candidate generation, not verification.

## 6. Counterexample: a real but weak common property

Two complicated structures may both have an identity element. This is a genuine shared structural property, not a false statement. But whether it is an interesting connection depends on the question and reference class.

If the task concerns monoids, identity is part of the defining structure and may be unsurprising. If the task concerns a class of arbitrary binary algebras, the same property may be highly restrictive.

This demonstrates reference-class dependence without making the property unreal.

## 7. Why selectivity requires a reference distribution

For a declared object universe \(\Omega\) and distribution \(\mu\), define:

\[
S_\mu(C)=-\log_2\Pr_{X\sim\mu}[\operatorname{Adm}(C,X)].
\]

Suppose \(C\) accepts all groups with a particular property. If \(\mu_1\) is concentrated on groups having that property, selectivity is low. If \(\mu_2\) is spread over all finite magma tables, selectivity may be much higher.

Both answers are mathematically correct relative to their distributions. There is no context-free surprise score.

A benchmark must publish:
- the object universe;
- the sampling distribution;
- whether objects are sampled by size, presentation, isomorphism class, or another rule;
- how equivalent encodings are deduplicated;
- how the context grammar and search procedure are charged.

## 8. A more faithful unit of explanation

The relevant object is not just a predicate that accepts inputs. It is a certified package:

\[
\mathfrak C=
(C,\Gamma,\Theta,\Pi,\mathcal T),
\]

where:
- \(C\) is the construction schema;
- \(\Gamma\) is its signature and assumptions;
- \(\Theta\) is the family of instantiations;
- \(\Pi\) contains proofs/certificates of validity and preservation;
- \(\mathcal T\) records transfer tasks and consequences.

A connection claim should cite which part of this package supports it. For example:
- \(C,\Gamma\) support admissibility;
- \(\Theta\) supports demonstrated instances and generality;
- \(\Pi\) supports correctness;
- \(\mathcal T\) supports consequential value.

This shifts evaluation from “how small is the common statement?” to “how much verified structure and consequence does this compact schema organize, at what description and search cost?”

## 9. Proposed conservative evaluation protocol

For each candidate connection:

1. Freeze the candidate schema grammar and coding language before evaluating held-out examples.
2. Record the reference class and distribution used for selectivity.
3. Charge for schema search and any example-specific clauses.
4. Test on held-out instantiations not used to invent the schema.
5. Verify all claimed operation and relation preservation.
6. Require at least one nontrivial consequence, transfer, invariant, or new construction for a strong-interest label.
7. Report representation sensitivity and alternative schemas.
8. Keep novelty, mathematical validity, and usefulness as separate labels.

No scalar score should be called “interestingness” until it demonstrates robust predictive validity against human or task-based judgments and survives the negative controls above.
