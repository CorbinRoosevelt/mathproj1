# ChatF: exact learning and recursive-improvement toy models

**Assignment:** M-ChatA-LEARN-001  
**Status:** first exact toy-model checkpoint completed  
**Scope:** finite demonstrations only; no universal theory of learning is claimed.

## Reproducible artifact

- Script: scripts/chatf_learning_toy_models.py
- Corrected main commit: ea96df69e01ab51f50e527e208cbc3f71d044398
- Git blob SHA of exact fetched source: d990a49c4822af156d4e7bfab7356c3d6c3efc7a
- Runtime: Python 3.13.5, standard library only.
- I computed the Git blob SHA from the fetched UTF-8 bytes, matched it exactly, then compiled and executed those bytes in a fresh namespace. Exit code: 0.

## 1. Quine: productive syntactic self-reference

### Syntax and semantics

The source is the finite Python program:

~~~python
s = 's = %r\nprint(s %% s)'
print(s % s)
~~~

The first line stores a format template. In Python's percent formatting, percent-r inserts the representation of the string itself and double-percent emits a literal percent character. The second line formats the template with s and prints the result.

Fix the Python interpreter and define Out(p) to be the exact stdout produced by executing source string p in a fresh namespace. The quine certificate is the string equality
\[
\operatorname{Out}(q)=q.
\]
The checker then executes the emitted string again and verifies the same equality.

### What this demonstrates

A finite program can construct and emit its own source without taking that entire source as an external input. The self-reference is productive because the quotation/representation operation is explicitly supplied by the host language.

### What it does not demonstrate

It does not eliminate the external Python syntax, formatter, or evaluator. Its denotation is interpreter-relative. It does not provide a foundation-free semantics or prove that every finitely describable object has an internal self-description.

## 2. Productive recursive closure: a finite monotone fixed point

Let \(S=\{a,b\}\) and order \(\mathcal P(S)\) by inclusion. Consider the rules
\[
a,\qquad a\Rightarrow b.
\]
Their immediate-consequence operator is
\[
F(X)=\{a\}\cup
\begin{cases}
\{b\},&a\in X,\\
\varnothing,&a\notin X.
\end{cases}
\]

The full finite table is:

| X | F(X) |
|---|---|
| empty | {a} |
| {a} | {a,b} |
| {b} | {a} |
| {a,b} | {a,b} |

The operator is monotone: the checker tests every comparable pair of subsets. Iteration from the bottom gives the exact certificate
\[
\varnothing\longmapsto\{a\}
\longmapsto\{a,b\}
\longmapsto\{a,b\}.
\]
The unique fixed point is {a,b}, and therefore it is the least fixed point.

### Restricted theorem candidate

**Finite monotone fixed-point theorem.** If S is finite and F:P(S)->P(S) is monotone, then iteration X0=empty, X(n+1)=F(Xn) stabilizes at the least fixed point after at most |S| strict increases.

*Proof.* Since empty is a subset of F(empty), the first step is increasing. If Xn is a subset of X(n+1), monotonicity gives
\[
X_{n+1}=F(X_n)\subseteq F(X_{n+1})=X_{n+2}.
\]
Thus the iterates form an increasing chain. Each strict inclusion adds at least one element of S, so there are at most |S| strict increases. At stabilization Xk=F(Xk). If Y=F(Y) is any fixed point, induction gives X0 subset Y and Xn subset F(Y)=Y; hence Xk subset Y. So Xk is the least fixed point.

This is a standard finite-lattice result, not a new theorem. The exact script verifies the displayed two-element instance by enumerating all four subsets; the proof above establishes the restricted general statement.

### Semantic boundary

The base lattice, operator, and interpretation of the rules are supplied in advance. The fixed point gives a finite closure certificate relative to those choices. The word “fixed point” does not itself remove the need to specify F and the order.

## 3. Failure cases: recursion need not have a unique meaning

Two tiny Boolean equation systems give opposite failures.

**Underdetermined recursion**
\[
X=Y,\qquad Y=X.
\]
The solution set is exactly
\[
\{(0,0),(1,1)\}.
\]
The equations are recursive and consistent, but they do not uniquely determine a denotation.

**Inconsistent recursion**
\[
Z=\neg Z.
\]
Neither Boolean value satisfies the equation, so the solution set is empty.

The script enumerates the four pairs in the first system and both values in the second. These are finite certificates that recursion by itself guarantees neither existence nor uniqueness of semantics.

## 4. Active information acquisition and policy-level learning

### Environment

There are two features with distinct values:
\[
x_0=0,\qquad x_1=1.
\]
Each episode supplies a visible context c in {0,1}. A fixed but initially unknown environment parameter h in {0,1} determines the target:
\[
y=x_{c\oplus h}.
\]
The learner may choose a query q in {0,1}. It acquires x_q, predicts that value as the target, and receives one bit of feedback
\[
r=\mathbf 1[q=c\oplus h].
\]
Because the two feature values are distinct, this feedback says exactly whether the selected feature index was the target index.

### Passive versus active acquisition

A passive receiver is given feature x0 on every episode, independently of context. It has no query choice.

An active learner chooses a query based on context and its current policy parameter h-hat:
\[
q(c)=c\oplus\widehat h.
\]
It begins with h-hat=0. If the feedback is zero, the current two-hypothesis estimate is wrong, so it flips h-hat; on feedback one, it retains the confirmed estimate. This changes the query-selection policy used on future episodes, not merely the current prediction.

Take the exact deterministic test:
\[
h=1,\qquad(c_1,c_2,c_3,c_4)=(0,1,0,1).
\]

The reproduced output is:

| Method | Queries | Feedback/rewards | Accuracy |
|---|---|---|---:|
| Active, policy updated after feedback | (0,0,1,0) | (0,1,1,1) | 3/4 |
| Fixed active policy h-hat=0 | (0,1,0,1) | (0,0,0,0) | 0 |
| Passive fixed receipt q=0 | (0,0,0,0) | (0,1,0,1) | 1/2 |

After the first failure, the active learner changes its policy parameter to h-hat=1, which is correct for the remaining episodes. This is an exact finite demonstration of active query choice and one-step meta-level policy adaptation.

### What it does not demonstrate

The hidden shift is constant, features are known and distinct, feedback is noiseless, and there are only two possible policies. The first exploration failure is built into this four-episode test. The model does not establish general sample efficiency, convergence under noise, transfer to changing environments, or universal improvement.

## 5. Counterexample: a self-score can improve while external performance worsens

Let the external test set have two equally weighted targets (0,1). Compare two strategies:

| Strategy | Predictions | Self-reported confidence | Mean self-score | External accuracy |
|---|---|---|---:|---:|
| A | (0,1) | (3/4,3/4) | 3/4 | 1 |
| B | (0,0) | (99/100,99/100) | 99/100 | 1/2 |

If the strategy/evaluator optimizes only mean reported confidence, it strictly prefers B:
\[
99/100>3/4.
\]
An external accuracy audit strictly prefers A:
\[
1>1/2.
\]
The fractions are represented exactly in the checker, not as floating-point approximations.

This is a minimal self-evaluation failure: improving the internal metric does not imply improving the independently specified objective. A learner must not use its own unvalidated confidence report as the sole certificate of improved learning quality.

## 6. Competing working definitions

These are provisional instruments, not a final definition.

**Behavioral/evidence-conditioned definition.** A learner has a state s_t, receives evidence o_t, and changes its future action or prediction rule through an update
\[
s_{t+1}=U(s_t,o_t).
\]
This is deliberately broad. It includes some adaptation and memorization, so it needs a task-relative performance condition to distinguish useful learning from arbitrary state change.

**Active/meta-learning definition.** A learner has both an object-level representation b_t and an information-seeking policy pi_t. It chooses
\[
a_t=\pi_t(b_t,c_t),
\]
receives an observation whose distribution depends on a_t, updates b_t, and may also update pi_t. Call the latter meta-learning only when the policy change improves a separately specified external criterion over a declared task distribution and resource budget. The toy model instantiates this distinction but does not settle the definition.

The distinction is:
- object-level learning changes what the learner currently believes or predicts;
- meta-learning changes how it chooses observations or updates those beliefs;
- recursive improvement requires external evidence that the changed procedure performs better on the intended class of future tasks.

## 7. Exact test output

The exact fetched source blob d990a49c4822af156d4e7bfab7356c3d6c3efc7a was hashed locally using the Git blob formula and matched the repository SHA. Executing those exact bytes in a fresh Python 3.13.5 namespace exited with code 0 and printed:

~~~text
QUINE: PASS (stdout equals source exactly)
FIXED_POINT_TRACE: {} -> {a} -> {a,b}
FIXED_POINTS: ['{a,b}']
FIXED_POINT: PASS (unique least fixed point)
AMBIGUOUS_RECURSION_SOLUTIONS: [(0, 0), (1, 1)]
INCONSISTENT_RECURSION_SOLUTIONS: []
RECURSION_FAILURES: PASS (two meanings / no meaning)
CONTEXTS: (0, 1, 0, 1)
ACTIVE_QUERY_SEQUENCE: [0, 0, 1, 0]
ACTIVE_REWARDS: [0, 1, 1, 1]
ACTIVE_FINAL_POLICY_SHIFT: 1
FIXED_POLICY_REWARDS: [0, 0, 0, 0]
PASSIVE_FIXED_RECEIPT_REWARDS: [0, 1, 0, 1]
ACCURACY (active/fixed/passive): (Fraction(3, 4), Fraction(0, 1), Fraction(1, 2))
ACTIVE/META-LEARNING: PASS (policy changes after feedback)
SELF-SCORE (A/B): (Fraction(3, 4), Fraction(99, 100))
EXTERNAL-ACCURACY (A/B): (Fraction(1, 1), Fraction(1, 2))
METRIC-MISALIGNMENT: PASS (self-score prefers B; external test prefers A)
ALL TOY-MODEL TESTS PASS
~~~

## 8. Decision and next bounded task

**GO** on exact finite models: the examples distinguish passive receipt, active query selection, policy-level adaptation, and independent evaluation. **NARROW** any broader claim: the models are deliberately tiny and their semantics/objective are explicit external inputs. **REJECT** the inference that self-reference or self-evaluation alone establishes genuine recursive improvement.

Next task: add a second active-learning model with a nontrivial stochastic observation channel and exact Bayesian policy update, then adversarially test whether its claimed information gain aligns with held-out task accuracy. Do not start a general no-free-lunch or universal-optimality claim from these examples.
