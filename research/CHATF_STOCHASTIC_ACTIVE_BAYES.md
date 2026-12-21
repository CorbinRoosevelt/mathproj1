# ChatF: stochastic active queries with exact Bayesian updates

**Assignment:** follow-on toy model under M-ChatA-LEARN-001  
**Status:** exact finite Bayesian model reproduced  
**Scope:** two hidden bits, two rational observation channels, one target variable.

## Reproducible artifact

- Script: scripts/chatf_stochastic_active_bayes.py
- Commit: 7a538698bc4587f797544bdb733f5abf0363bbb7
- Git blob SHA: f2839d21f1831d82bf83f5ad678da5c43f1146a3
- Runtime: Python 3.13.5, standard library only.
- The exact fetched bytes were blob-hashed locally, matched the repository blob, and were compiled/executed in a fresh namespace. Exit code: 0.

## 1. Model

The hidden state is \(\theta=(T,N)\), where T and N are independent fair bits:
\[
\Pr(T=t,N=n)=\frac14,\qquad t,n\in\{0,1\}.
\]
The task is to predict T. The learner may choose one of two experiments.

**Experiment A** returns \(O_A=(N,S_A)\): it reveals the nuisance bit N exactly and returns a noisy signal of T with accuracy \(3/5\):
\[
\Pr(S_A=T\mid T,N,A)=\frac35,\qquad
\Pr(S_A\ne T\mid T,N,A)=\frac25.
\]

**Experiment B** returns \(O_B=S_B\): it gives a more accurate noisy signal of T, but reveals nothing about N:
\[
\Pr(S_B=T\mid T,N,B)=\frac9{10},\qquad
\Pr(S_B\ne T\mid T,N,B)=\frac1{10}.
\]
All channel randomness is conditionally independent given the hidden state and selected action.

The script enumerates all four states and all observations. Joint probabilities, posteriors, and expected Bayes accuracy are represented with exact Fraction arithmetic.

## 2. Exact posterior updates

For A, the observation reveals N, and:
\[
\Pr(T=S_A\mid O_A)=\frac35,\qquad
\Pr(T\ne S_A\mid O_A)=\frac25.
\]
The checker enumerates all four possible observations:

| Observation (N, signal) | P(T=0 | observation) | Revealed N |
|---|---:|---:|
| (0,0) | 3/5 | 0 |
| (0,1) | 2/5 | 0 |
| (1,0) | 3/5 | 1 |
| (1,1) | 2/5 | 1 |

For B:
\[
\Pr(T=S_B\mid O_B)=\frac9{10},\qquad
\Pr(T\ne S_B\mid O_B)=\frac1{10},
\]
while N retains its prior:
\[
\Pr(N=0\mid O_B)=\Pr(N=1\mid O_B)=\frac12.
\]

| Signal | P(T=0 | signal) | P(N=0 | signal) |
|---|---:|---:|
| 0 | 9/10 | 1/2 |
| 1 | 1/10 | 1/2 |

The code verifies the normalisation of each joint distribution and every posterior row exactly.

### Repeated Bayesian update

For two independent B-signals (1,1), Bayes' rule gives:
\[
\Pr(T=1\mid 1,1)=\frac{81}{82},\qquad
\Pr(T=0\mid 1,1)=\frac1{82}.
\]
For (1,1,0), it gives:
\[
\Pr(T=1\mid 1,1,0)=\frac9{10},\qquad
\Pr(T=0\mid 1,1,0)=\frac1{10}.
\]
These exact updates are checked by multiplying rational likelihoods and renormalizing.

## 3. Information gain and held-out task accuracy disagree

The prior entropy of the full hidden state is
\[
H(T,N)=2\text{ bits}.
\]
Write \(H_b(p)=-p\log_2p-(1-p)\log_2(1-p)\).

For A, N is revealed exactly, while T remains uncertain with crossover probability \(2/5\). Thus
\[
I((T,N);O_A)=2-H_b(2/5)>1,
\]
because \(H_b(2/5)<1\).

For B, N remains an independent fair bit, and the posterior uncertainty in T is \(H_b(1/10)\). Thus
\[
I((T,N);O_B)=2-\left(1+H_b(1/10)\right)
=1-H_b(1/10)<1,
\]
because \(H_b(1/10)>0\).

Therefore a policy maximizing information gain about the *entire latent state* strictly chooses A.

But the target is only T. The expected Bayes accuracy after an observation is the expectation of the largest posterior probability of T. The exact calculation gives:
\[
\operatorname{Acc}_T(A)=\frac35,\qquad
\operatorname{Acc}_T(B)=\frac9{10}.
\]
A policy maximizing held-out accuracy on the task target strictly chooses B.

The distinction is not a contradiction: A acquires more information about the pair (T,N) because it reveals N, but N is irrelevant to the target. Mutual information is meaningful only after specifying which random variable matters. A global information-gain objective can prefer irrelevant information.

## 4. Exact program output

The exact fetched source blob f2839d21f1831d82bf83f5ad678da5c43f1146a3 was matched locally and executed in a fresh Python 3.13.5 namespace, exit code 0. Full stdout:

~~~text
PRIOR: P(T=t,N=n)=1/4 for each (t,n)
ACTION_A: reveal_N_exactly; report_T_correct_prob=3/5
ACTION_B: report_T_correct_prob=9/10; N_unobserved
POSTERIOR_A (obs=(N,signal); P(T=0|obs); revealed_N): [((0, 0), Fraction(3, 5), 0), ((0, 1), Fraction(2, 5), 0), ((1, 0), Fraction(3, 5), 1), ((1, 1), Fraction(2, 5), 1)]
POSTERIOR_B (signal; P(T=0|signal); P(N=0|signal)): [(0, Fraction(9, 10), Fraction(1, 2)), (1, Fraction(1, 10), Fraction(1, 2))]
BAYES_ACCURACY_FOR_TARGET_T: (Fraction(3, 5), Fraction(9, 10))
FULL_STATE_INFORMATION_GAIN_A: 2 - H_b(2/5) > 1
FULL_STATE_INFORMATION_GAIN_B: 1 - H_b(1/10) < 1
QUERY_BY_FULL_STATE_INFORMATION_GAIN: A
QUERY_BY_TARGET_ACCURACY: B
REPEATED_B_SIGNALS_11_POSTERIOR_T: (Fraction(1, 82), Fraction(81, 82))
REPEATED_B_SIGNALS_110_POSTERIOR_T: (Fraction(1, 10), Fraction(9, 10))
ALL BAYESIAN ACTIVE-QUERY TESTS PASS
~~~

## 5. Interpretation and limits

This toy model demonstrates:
- active query choice changes which information is acquired;
- exact Bayesian updating can be checked in a finite model;
- information gain about a full hidden state can disagree with accuracy on a specified target;
- the target/objective must be explicit before “better information acquisition” is well-defined.

It does **not** show that mutual information is generally a poor query criterion. It does not include query costs, model misspecification, unknown channel parameters, nonstationary environments, or a large hypothesis class. It does not prove a general learning or meta-learning theorem.

**Decision:** GO on this exact finite counterexample as a useful objective-alignment test; NARROW any generalisation beyond its declared state, channels, and target. The next useful extension is to make the query policy itself update its model of channel reliability across episodes, with exact Beta-Bernoulli or finite-hypothesis Bayesian updates, and test it on a held-out environment.
