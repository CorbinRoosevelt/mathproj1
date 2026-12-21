# ChatA: exact positive and negative tests for finite behavioral collapse

## 1. Purpose

The previous note gave the behavioral-congruence criterion. This note tests it on two exact models with opposite outcomes:

- an unbounded raw history that collapses to exactly two behavioral states;
- an ordinary Bayesian learner with a two-parameter sufficient statistic but infinitely many pairwise distinguishable reachable information states.

The contrast isolates the property we actually need: not merely a short update formula or a low-dimensional statistic, but finite behavioral index.

## 2. Positive example: growing binary history collapses to parity

Let the raw history be any finite binary string h in {0,1}*. At each step the learner chooses a in {0,1}, receives a fair bit o in {0,1}, appends it to h, and receives reward
\[
r(h,a)=\mathbf 1\{\operatorname{parity}(h)=a\}.
\]
The next history is h'=ho. Define
\[
h\sim h'\quad\Longleftrightarrow\quad
\operatorname{parity}(h)=\operatorname{parity}(h').
\]

This relation has exactly two classes. For equivalent histories:
- the action set is the same, {0,1};
- for each action, the immediate reward is the same;
- each next observation has probability 1/2;
- appending the same bit sends both histories to the same parity class.

Thus ~ is an exact controlled behavioral congruence. The quotient state is one bit p, with transition p'=p XOR o and reward 1{p=a}. The raw history grows without bound, but all evaluated behavior is represented by a two-state controlled process. The optimal stationary rule is a=p.

This example is intentionally transparent. It demonstrates a genuine finite collapse, but does not yet derive parity as a natural invariant of a realistic learning problem.

## 3. Negative example: Beta-Bernoulli learning has infinitely many behavioral states

Let an unknown parameter θ be drawn from Beta(α,β), with α,β positive integers. Conditional on θ, observations X_1,X_2,... are iid Bernoulli(θ). The learner's information state after s successes and f failures is
\[
z_{s,f}=(\alpha+s,\beta+f).
\]
The posterior remains in the Beta family, so this is a two-dimensional sufficient statistic with a fixed update rule.

However, every distinct pair (a,b) of positive integer parameters gives a distinct future observation law. In fact, **one or two future observations suffice to distinguish any two such states**.

Let Y_1,Y_2 be the next two observations. Under Beta(a,b),
\[
m_1=\Pr(Y_1=1)=\mathbb E[\theta]=\frac{a}{a+b},
\]
and
\[
m_2=\Pr(Y_1=1,Y_2=1)
=\mathbb E[\theta^2]
=\frac{a(a+1)}{(a+b)(a+b+1)}.
\]
The pair (m_1,m_2) uniquely determines (a,b). Indeed, writing S=a+b and m=m_1, the variance v=m_2-m^2 satisfies
\[
v=\frac{m(1-m)}{S+1},
\qquad
S=\frac{m(1-m)}{v}-1,
\]
after which a=mS and b=(1-m)S. Hence if two Beta parameter pairs differ, either the probability of one future success differs or the probability of two consecutive future successes differs.

Starting from any fixed positive-integer prior, every pair of nonnegative counts (s,f) is reachable with positive probability. There are infinitely many such pairs, and distinct pairs yield distinct posterior parameter pairs. Since every pair of distinct reachable states is behaviorally distinguishable by an admissible future observation trace, no finite exact behavioral quotient exists for this model when the complete future observation law is part of the behavior being preserved.

This is a strong obstruction: the posterior is finite-dimensional, its update is stationary and simple, but its exact behavioral quotient is infinite.

## 4. Exact computational audit

The script scripts/chata_finite_collapse_invariance_examples.py uses only Python's standard library and rational arithmetic. It:
- checks the parity model's two-class transition/reward structure;
- enumerates the 64 Beta parameter pairs with 1≤a,b≤8;
- verifies every distinct pair is separated by the exact probability of one or two consecutive successes.

The finite check is a sanity test, not the proof. The algebra above proves the claim for all positive integer parameter pairs. The script is deliberately exact: no floating-point tolerance is involved.

## 5. What the contrast tells us

1. **Sufficient statistic is not enough.** It can compress history to a fixed-dimensional statistic whose reachable range is still infinite.
2. **Predictive equivalence is the right semantic test.** The Beta states cannot be merged if the quotient must preserve all future observation laws.
3. **The objective determines the quotient.** If the learner's only task were a particular one-step binary decision, many Beta states might induce the same optimal action. That weaker quotient would not preserve the full future observation process and could change when the task or horizon changes.
4. **Exactness may be too strong for practical learning.** Approximate behavioral quotients may be finite under bounded horizons, restricted test classes, or tolerance ε. Such a result must state the approximation metric and accumulated error bound; it is not an exact collapse.
5. **A promising source of finiteness is finite predictive type.** We need structural assumptions under which all reachable information states induce only finitely many controlled future laws, or under which infinitely many laws can be safely merged relative to a declared task family.

## 6. Revised theorem target

A sharper target is:

> Characterize classes of controlled learning processes for which the set of reachable information states has finitely many controlled predictive types, and give effective conditions for constructing the coarsest exact finite quotient.

The immediate next step is to move beyond examples: identify structural assumptions (finite latent predictive state, finite automorphism orbits, finite-rank update closure, or a finite algebra of future tests) that guarantee finite controlled predictive type. Test each assumption against the Beta-Bernoulli obstruction. Do not assume that finite-dimensionality, conjugacy, stationarity, or computable updates imply finite index.
