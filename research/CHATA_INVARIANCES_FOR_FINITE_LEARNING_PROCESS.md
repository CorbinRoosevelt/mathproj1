# ChatA: invariances for finite description of an information-invariant learner

**Question.** Which invariances would make a single learning process finitely describable, rather than merely stationary?

## 1. The target is a finite behavioral quotient

A fixed program is not by itself a finite collapse: its information state may contain an unbounded data set, an arbitrary posterior, a growing hypothesis language, or an unbounded model description. We need to identify which distinctions in that state can never matter to any future learning decision or evaluated outcome.

Let the controlled information process have state space Z, admissible actions A(z), and, after action a, a joint kernel
\[
P(do,dz'\mid z,a)
\]
for the next observable outcome o and next information state z'. Let r(z,a,o,z') be the one-step evaluated reward (or negative cost). The exact object to compress is not raw information, but the information state modulo *future behavioral indistinguishability*.

An equivalence relation ~ on Z is an exact controlled behavioral congruence if, whenever z~w:

1. **Action compatibility:** A(z)=A(w), or there is a specified action correspondence preserving the meaning and cost of actions.
2. **Reward/output compatibility:** for each admissible action, the joint distribution of immediate evaluated output and reward agrees at z and w.
3. **Transition compatibility:** for every equivalence class C, the probability of landing in C agrees:
\[
P(Z'\in C, O\in B\mid z,a)
=
P(Z'\in C, O\in B\mid w,a)
\]
for every measurable output set B and every admissible a.
4. **Resource compatibility:** remaining budgets, time/horizon variables, and any other quantities entering feasibility or evaluation are either equal or included in the equivalence test.

For finite or suitably measurable state/action/output models, these are the familiar probabilistic-bisimulation/lumpability conditions. They ensure that the quotient process is well-defined and that every policy on the quotient has the same observable reward/trace law as its lifted policy on the original process. If only optimal value is to be preserved, weaker value-equivalence relations may suffice, but they need separate proof and may depend on the objective.

## 2. The finite-collapse criterion

**Proposition (finite behavioral quotient).** Suppose there is an exact controlled behavioral congruence ~ on the reachable information states Z_reach, and it has finitely many equivalence classes. Suppose also that:
- the quotient action and output alphabets have finite descriptions;
- quotient transition probabilities and reward/cost parameters are finitely describable in the chosen exact number/parameter language;
- the initial quotient state (or initial distribution) is finitely describable.

Then the learner's externally evaluated behavior is represented exactly by a finite-state controlled process. Any stationary acquisition/update/decision rule that factors through the quotient is finitely describable as a rule on the quotient states.

**Proof sketch.** Define quotient states [z]. Action compatibility makes the quotient action interface well-defined. Transition compatibility makes the joint law of next quotient state and observable output independent of the representative z. Reward compatibility makes expected reward/cost well-defined. Thus the quotient kernels and reward function are well-defined. The finite-index and finite-parameter assumptions give a finite description of this quotient controlled process. A rule constant on equivalence classes descends to it. Conversely, a quotient rule lifts by applying it to [z]. Induction on finite histories gives equality of the joint laws of evaluated outputs and quotient states; hence all finite-horizon behavior, and discounted infinite-horizon values when bounded, are preserved. \(\square\)

This is a criterion, not yet a discovery: the difficult task is to derive a finite-index congruence from the semantics of learning, rather than define one by fiat. Finite index alone is also insufficient for *finite description* if its transition probabilities or rewards are arbitrary noncomputable reals.

## 3. Candidate invariances to introduce — and what each buys

The following are candidate generators of equivalence. They should be tested separately before being combined.

### I. Time-translation / stationarity

The same transition, acquisition, and evaluation laws apply at every step. Absolute time is removed from the state unless it affects the objective, resources, or environment. If a finite horizon or deadline matters, remaining time must stay in the state; it cannot be quotiented away.

**Benefit:** removes the unbounded step counter in genuinely time-homogeneous problems.

### II. Permutation and renaming invariance

Permuting exchangeable observations, renaming latent hypotheses, or consistently relabeling internal symbols should not change predictions or decisions, except for the corresponding relabeling of outputs/actions.

**Benefit:** replaces order-sensitive histories and arbitrary labels by orbit representatives, counts, or sufficient statistics.

**Warning:** observations are exchangeable only under an appropriate model. Sequence order, causal structure, recency, or adaptive sampling can make permutations behaviorally relevant.

### III. Sufficient-statistic invariance

Two histories are identified when they induce the same conditional law of all future observations and evaluated outcomes under every admissible future intervention. A statistic T(h) is sufficient for this purpose if the conditional future law depends on h only through T(h).

**Benefit:** discards raw history while retaining exactly the predictive information needed for control.

**Warning:** ordinary parameter sufficiency for passive prediction need not be sufficient for active learning when actions change the observation process or persistent environment state.

### IV. Predictive / behavioral equivalence

Two information states are identified when no admissible future experiment-and-decision policy can distinguish them through the complete evaluated trace law. This is the semantic target; the local bisimulation conditions above are a tractable sufficient test.

**Benefit:** removes distinctions that are syntactically present but operationally inert.

**Warning:** equivalence quantified over all future policies can be difficult or undecidable to test. A computable finite quotient needs an effective characterization, not just an extensional definition.

### V. Symmetry under a group or representation map

A group may act on information states, actions, and outputs. If the dynamics and evaluation are equivariant, states in the same orbit can be candidates for quotienting. More generally, a refinement map R from a detailed representation to a coarse one should commute with acquisition, updating, and decisions:
\[
R_*P(\cdot\mid z,a)=P_R(\cdot\mid Rz,\bar a),
\]
with compatible action/output maps.

**Benefit:** identifies coordinate choices, encodings, and level labels that carry no behavioral content.

**Warning:** an interior symmetry can fail at a base boundary, under nonuniform resource costs, or when outputs expose the supposedly irrelevant coordinate. The earlier one-sided level-shift audit remains a concrete warning.

### VI. Closure under internal model/code growth

A learner may add hypotheses, programs, or abstractions without changing the outer process only if the evolving object is data in the information state and the fixed interpreter/update/evaluation semantics already specify how such objects are used.

**Benefit:** potentially turns an unbounded meta-learning hierarchy into one fixed interpreter with evolving internal descriptions.

**Warning:** this does not make the state space finite. A universal interpreter can finitely specify an unbounded computation while its runtime state remains unbounded. To obtain a finite quotient, code growth must itself be behaviorally compressible (for example, only finitely many predictive/evaluative types), or the claim must be weakened from finite-state to finite-program description.

## 4. A useful hierarchy of claims

Do not conflate these outcomes:

1. **Stationary rule:** one time-independent program operates on a changing state.
2. **Finite program:** the rule has a finite syntactic description, but its state/memory may grow without bound.
3. **Finite sufficient representation:** the rule depends on a finite-dimensional or finitely encoded statistic; that statistic may still take infinitely many values.
4. **Finite behavioral quotient:** only finitely many behaviorally distinct information states are reachable.
5. **Finite exact model:** in addition to (4), quotient parameters, initial condition, action/output interfaces, and evaluator have finite exact descriptions.

The user's proposed collapse appears to aim at (4) or (5), not merely (1). A finite program alone is too weak.

## 5. Two exact diagnostic examples

### Example A: arbitrary history collapses to a finite state

Let the hidden parameter be θ in {0,1}, with a fixed finite observation alphabet, and suppose the controlled environment's future law and reward depend on the past only through a finite-valued statistic T(h) (for example, a parity bit), with the update of T determined by the next action and observation. If actions, outputs, and rewards also depend only on T, then histories with the same T are a behavioral congruence. The quotient has at most |range(T)| states.

This is a real finite collapse: the raw history can grow forever, but the process never needs to distinguish histories beyond T. It is not enough that T predicts θ well; it must preserve the full controlled future law and objective.

### Example B: a posterior is not automatically finitely compressible

For a Bernoulli parameter θ with a Beta(α,β) prior and conditionally iid observations, the posterior is Beta(α+s, β+n−s). The pair (s,n−s), or (α+s,β+n−s), is a finite-dimensional sufficient statistic, but it has infinitely many possible values. Thus finite-dimensionality and a fixed update formula do not imply a finite behavioral quotient. If future optimal actions depend on the posterior threshold, infinitely many belief states may remain behaviorally distinct.

This example blocks a tempting but invalid inference: “Bayesian sufficient statistic” does not by itself mean “finite collapse.”

## 6. Necessary obstruction: incompatible future behavior

If there are infinitely many reachable states that can be pairwise separated by some admissible future experiment or evaluated decision, then no exact finite behavioral quotient exists. In particular, if for every finite partition there are two states in one cell with different joint output/reward/next-cell laws under some action, that partition is not a congruence.

This suggests a practical search strategy:
- construct candidate invariants (time, permutation, sufficient statistic, symmetry);
- form the induced equivalence classes;
- test action, output/reward, and quotient-transition compatibility;
- refine any class that fails;
- determine whether refinement stabilizes after finitely many splits or requires infinitely many.

For finite-state systems, partition refinement is algorithmic. For infinite information-state spaces, termination is itself a substantive theorem or a computationally bounded conjecture.

## 7. Research programme and falsifiable theorem target

The central theorem target is now:

> **Finite-collapse theorem for learning processes.** Find natural, checkable conditions on an information acquisition/update/decision process that guarantee a finite-index behavioral congruence on all reachable information states, with effectively finitely describable quotient parameters.

The first tractable subclass should be finite latent model families with active information acquisition and persistent state. Do not assume a finite posterior space: derive whether the posterior can be quotiented by its effect on all future controlled behavior.

The first computational experiment should generate small finite controlled hidden-state models, compute reachable belief states exactly where possible, and test whether the coarsest exact behavioral partition is finite/stabilizing. Then deliberately add an action whose observation law depends on a posterior threshold to see when the quotient fragments into infinitely many classes.

**Decision:** GO. Make behavioral congruence the primary compression mechanism. Treat time stationarity, permutation/renaming, sufficient statistics, and level-shift symmetry as possible generators of that congruence—not as independent proof of collapse. The decisive invariant is preservation of the complete future controlled evaluation law.
