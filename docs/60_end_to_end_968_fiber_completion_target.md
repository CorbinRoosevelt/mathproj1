# 60. End-to-end completion target: prove the 968-fiber elimination, not merely the tail lemma

Date: 2026-12-08

## Scope correction

The target of this audit is a complete proof of Cipollini's **bounded residual-fiber theorem**: every one of the 968 residual master-tuple fibers in the stated search range is eliminated, completing the claimed bounded result (with the paper's bound \(m\le100\)).

This is **not** a proof of the unrestricted Perfect Cuboid conjecture for arbitrary size. That distinction must remain explicit in all summaries.

The all-order coefficient-tail estimate is a supporting lemma. Proving it would close one important analytic dependency, but would not by itself prove the 968-fiber theorem.

## The actual end-to-end theorem target

The proof must establish a chain of implications with no missing coverage:

\[
\text{hypothetical perfect cuboid in the stated range}
\Longrightarrow
\text{admissible master tuple}
\Longrightarrow
\text{one of the 968 residual fibers}
\Longrightarrow
\text{a state satisfying that fiber's necessary conditions}
\Longrightarrow
\bot.
\]

The exact definitions and direction of every map must be checked. In particular, a forward map from a cuboid to a fiber point is sufficient for exclusion; a converse or surjectivity claim must not be added unless actually needed and proved.

## Completion obligations

A total proof audit has at least the following independent obligations.

### A. Input range and fiber enumeration

- Prove that the finite input range and master-tuple parametrization cover every object in the theorem's scope.
- Verify that the 968 residual fibers are exactly the cases left after the preceding reductions.
- Check uniqueness/disjointness where the argument relies on it, and coverage where fibers may overlap.
- Preserve exceptional tuples, degenerate parameters, sign choices, and boundary cases.

### B. Reduction to fiber conditions

- Verify each necessary square condition and each rational map from a hypothetical cuboid/master tuple to its fiber.
- Check denominator nonvanishing and positivity restrictions.
- Prove that every hypothetical cuboid maps into the region actually excluded by the later argument.
- Do not mistake a classification of all rational points on an auxiliary curve for the required implication unless the maps in both directions have been established.

### C. Exhaustive partition of the 968 fibers

- Recover the complete partition of the 968 fibers among the paper's proof mechanisms.
- For each class, record the exact theorem/lemma, its hypotheses, and the certificate or calculation that discharges it.
- Verify the partition is exhaustive and no fiber is omitted or assigned incompatible data.
- Distinguish rank-zero/isogeny descent, central-value arguments, genus-three/CM bridges, direct genus-five methods, Proposition-5 height/Kummer variants, the eight rank-one replacements, and exceptional algebraic cases. Do not assume that two rows using a common label have identical proof inputs.

### D. Arithmetic and geometric certificates

Where used, independently check:
- curve and quotient models, maps, torsion, and rational points;
- rank upper bounds and the exact hypotheses of descent software;
- subgroup independence, finite odd index, and the finite 2-primary images actually needed;
- component-group data and raw-to-minimal model changes;
- Kummer classes, local square tests, and their joint compatibility.

A reported rank, empty list, or certificate status is not self-authenticating. The checker, inputs, assumptions, and output binding must be traceable.

### E. Local target-set completeness

For each local sieve:
- cover every valuation region, including negative valuations and infinite tails;
- cover every residue class and every accepted chart;
- retain undecided square tests and unresolved terminal nodes;
- prove any pruning condition is necessary;
- account for exceptional primes, branch points, infinity, and boundary points;
- prove the terminal procedure is exhaustive, not merely depth-bounded.

### F. Analytic height and finite-precision correctness

Where a p-adic height sieve is used:
- prove the exact all-order coefficient estimate for the actual rho function and all charts used;
- verify scalar valuations, centers, local models, and substitutions;
- separate all-order tail control from finite-degree coefficient precision;
- verify the precision budget through every operation;
- prove the terminal polynomial/disk tests exclude the full analytic function on each disk.

This is where the current tail/chart audit sits. It is a dependency of the total proof, not the total proof itself.

### G. Global compatibility and final contradiction

- Construct the global state set with all local constraints imposed on the same rational point/state, not by intersecting unrelated projections.
- Verify Kummer, component, height, and other necessary conditions are synchronized.
- Prove the final state set is empty for each fiber.
- Trace the contradiction back through the reduction chain to the hypothetical cuboid.

### H. Final theorem audit

Produce a single coverage ledger with one row per residual fiber and fields:
- fiber identifier;
- proof family/variant;
- reduction map and necessary conditions;
- arithmetic certificate references;
- local/global sieve references;
- exceptional/boundary coverage;
- final empty-state or contradiction certificate;
- independent verification status;
- unresolved assumptions.

Then mechanically check that every one of the 968 identifiers appears exactly as required and every row has a closed proof obligation. A complete proof is not obtained by proving one shared lemma while leaving the row coverage implicit.

## Current progress and limitations

Established from the primary paper source:
- the all-accepted-chart tail estimate is load-bearing for the 44 Proposition-5 variants;
- the paper has a further eight rank-one height/Kummer cases;
- two of the displayed 46 cases use a purely algebraic higher 2-isogeny rank-zero target;
- the remaining 74 are partitioned among several distinct methods, including rank-zero descents, central-L-value cases, genus-three/CM cases, the eight rank-one cases, and two exceptional methods.

User-supplied but not directly inspected in the companion package:
- detailed proof summary and reported certificates for the eight unconditional rank-one replacement fibers.

Independently checked at the structural/algebraic level:
- genus-five cover and forward master-tuple map;
- quotient-map and Kummer-coordinate algebra;
- the odd-index subgroup implication for finite 2-primary quotients;
- formal-series chart-transition criteria recorded in docs/54;
- branch-chart torsion/non-torsion center split recorded in docs/59.

Still unresolved at source/certificate level:
- companion proof of the all-order bound and its exact scope;
- row-by-row mapping of all 44 Proposition-5 variants;
- exact certificate verification for the eight supplied rank-one cases;
- full certificate-level audit of the other 916 residual fibers;
- one end-to-end 968-row coverage ledger and its independent completeness check.

The phrase “all 968 fibers eliminated” is the theorem's claim, not the current independent audit status. We must not report it as independently proved until the row-level obligations above are discharged.

## Research priority rule

Choose the next task by its effect on the end-to-end chain, not by how technically interesting it is in isolation. A lemma that no longer blocks a missing implication is deprioritized. A simple enumeration or one-line missing hypothesis can outrank a sophisticated local expansion if it threatens global coverage.

At every milestone ask:
1. Which arrow in the end-to-end implication chain is currently least secure?
2. What is the smallest independently checkable artifact that would strengthen that arrow?
3. Does the proposed task close a row, a family of rows, or only a supporting lemma?
4. What remains after it succeeds?

## Epistemic status

This is a proof-completion specification and progress ledger, not a proof of the bounded theorem. Its purpose is to keep the project aimed at the complete 968-fiber elimination rather than allowing a supporting analytic lemma to become a surrogate goal.
