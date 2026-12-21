# Persistent-state counterexample: one-round arm risk is not trajectory value

**Status:** exact two-step counterexample; all arithmetic rational.  
**Script:** scripts/chata_persistent_state_bandit_counterexample.py  
**Purpose:** identify the precise point where the one-round partial-feedback reduction ceases to represent a stateful learning process.

## Model

There is a shared persistent environment state \(x_t\in\{0,1\}\), initially \(x_1=0\). State 0 is healthy and state 1 is degraded. The horizon is two rounds.

Two complete candidate policies are available:

- Policy A takes an aggressive acquisition action. It incurs zero loss in a healthy state, but irreversibly changes the state to 1.
- Policy B takes a conservative acquisition action. It preserves the state. Its loss is \(2/5\) in state 0 and 1 in state 1.

The transition and loss functions are therefore
\[
T_A(x)=1,\qquad
c_A(x)=\begin{cases}0&x=0\\1&x=1,\end{cases}
\]
\[
T_B(x)=x,\qquad
c_B(x)=\begin{cases}2/5&x=0\\1&x=1.\end{cases}
\]

These are deterministic policies, so no probabilistic estimation issue is involved.

## Exact results

At the common initial state, the one-round losses rank A as better:
\[
c_A(0)=0 < 2/5=c_B(0).
\]

But compare complete two-round deployments:

| Deployment | State sequence | Loss sequence | Total |
|---|---|---|---:|
| Always A | \(0,1,1\) | \(0,1\) | \(1\) |
| Always B | \(0,0,0\) | \(2/5,2/5\) | \(4/5\) |

Thus the one-step ranking reverses at the trajectory level: A looks strictly better at the initial state, but B has lower total horizon loss.

A mixed history makes the counterfactual issue explicit. If A is deployed first, the state becomes 1. Deploying B second then incurs loss 1. If B had been deployed from the initial state on both rounds, its second-round loss would have been \(2/5\). The loss of B on round two depends on which policy controlled the earlier history.

## Reproduction

Run:
\[
\texttt{python scripts/chata\_persistent\_state\_bandit\_counterexample.py}
\]

Expected exact output:
\`\`\`
enumerated sensor trajectory expectations: [Fraction(3, 5), Fraction(1, 2), Fraction(3, 10), Fraction(3, 10)]
sensor Bellman terminal values and initial Qs: {0: Fraction(1, 4), 1: Fraction(1, 20)} 3/10 3/10
Bellman terminal values: {0: Fraction(0, 1), 1: Fraction(1, 1)}
first-step Q values (A, B), optimal value: 1 2/5 2/5
one-use perfect sensor vs persistent noisy sensor: 1/20 1/4
sensor fixed-A/fixed-B totals: ([Fraction(1, 20), Fraction(11, 20)], Fraction(3, 5)) ([Fraction(1, 4), Fraction(1, 4)], Fraction(1, 2))
sensor mixed A-B/B-A totals: ([Fraction(1, 20), Fraction(1, 4)], Fraction(3, 10)) ([Fraction(1, 4), Fraction(1, 20)], Fraction(3, 10))
one-step loss at common initial state: 0 2/5
always-A states/losses/total: ([0, 1, 1], [Fraction(0, 1), Fraction(1, 1)], Fraction(1, 1))
always-B states/losses/total: ([0, 0, 0], [Fraction(2, 5), Fraction(2, 5)], Fraction(4, 5))
switch A then B losses: 0 1
B second loss after fresh B history: 2/5
PASS: one-step arm-risk ranking reverses under persistent trajectory effects
\`\`\`

## What this does and does not show

This is a counterexample to treating a common-initial-state, one-round arm-risk ranking as a proxy for finite-horizon policy value when actions alter persistent state.

It does **not** refute bandit regret theorems under their proper assumptions. A stateful controlled process can still be studied, but the comparator must be a policy's value under its induced trajectory, and the feedback/occupancy model must account for the fact that deployment changes future states. A fixed loss vector \((\ell_t(i))_i\) independent of the selected arm is not the right primitive here.

The example also shows why switching among policies cannot generally be evaluated by concatenating their standalone trajectory losses: the state inherited by the next policy is produced by the preceding policy.

## Comparator-class refinement: the finite-horizon Bellman optimum

There is a further distinction worth recording. The best *fixed* policy among {A,B} is B, with total \(4/5\). But if the comparator is allowed to choose a different action at each time, the finite-horizon Bellman optimum is \(2/5\): choose B on the first round to preserve state 0, then choose A on the terminal round, when its state degradation has no within-horizon cost.

For terminal time, the optimal values are \(V_2(0)=0\) and \(V_2(1)=1\). At the initial state,
\[
Q_1(0,A)=0+V_2(1)=1,\qquad
Q_1(0,B)=2/5+V_2(0)=2/5.
\]
Hence \(V_1(0)=2/5\), attained by B then A.

This is not a contradiction. It shows that even after defining trajectory loss, one must state the comparator class: best fixed candidate meta-policy, best time-varying policy, or best policy in a larger history-dependent class. They are different optimization problems. The script verifies this Bellman calculation exactly as well.

## Research consequence

The next formal target should be a finite controlled process with:
1. a shared state and explicit transition kernel \(P(x'\mid x,a)\);
2. candidate learning policies mapping histories/states to acquisition and decision actions;
3. observations generated by policy-dependent kernels;
4. trajectory-level resource-inclusive loss;
5. a declared comparator (best fixed policy from the common initial distribution, or best adaptive policy);
6. feedback specifying what can be observed about unselected policies.

Only after these are fixed does a regret or meta-improvement theorem have a well-defined target. The partial-feedback importance-weighting identity remains valid for a one-round conditional arm-risk objective, but it does not by itself provide trajectory-level regret.


## Policy-dependent observation-kernel example: a one-use perfect sensor

The previous deterministic construction isolates persistent-state effects. This second exact model makes the information-acquisition mechanism explicit.

Each round has a fresh hidden bit \(\theta_t\sim\mathrm{Bernoulli}(1/2)\). The learner chooses one of two sensors and predicts \(\theta_t\) from its observation. There is a resource state \(r_t\in\{0,1\}\), initially 1, and each query costs \(1/20\).

- **Sensor A:** if \(r_t=1\), it reveals \(\theta_t\) perfectly; if \(r_t=0\), it returns an independent fair bit. It consumes the resource, setting \(r_{t+1}=0\).
- **Sensor B:** it returns a signal correct with probability \(4/5\), independent of r, and preserves the resource.

Thus the expected one-round total losses (query cost plus classification error) at the common initial state are
\[
\mu_A(1)=1/20,\qquad \mu_B(1)=1/20+1/5=1/4.
\]
A is the better immediate choice. Over two rounds, however:
\[
J(AA)=1/20+11/20=3/5,\qquad
J(BB)=1/4+1/4=1/2.
\]
The fixed B policy beats fixed A. A mixed policy uses the perfect sensor exactly once:
\[
J(AB)=J(BA)=1/20+1/4=3/10.
\]
This makes the comparator distinction concrete in an information-acquisition setting: best fixed sensor has value \(1/2\), while a time-varying policy that schedules the scarce perfect query has value \(3/10\).

The script computes these expectations exactly with rational arithmetic and independently enumerates all hidden-bit and signal outcomes to verify the same totals. The model is deliberately simple: fresh independent target bits, a one-use resource, and two explicitly specified observation channels. It is not a general theorem about optimal query schedules.


The exact dynamic-programming values for the sensor model are also immediate. At the final round,
\[
V_2(0)=\min\{11/20,1/4\}=1/4,\qquad
V_2(1)=\min\{1/20,1/4\}=1/20.
\]
At the initial resource state,
\[
Q_1(1,A)=1/20+V_2(0)=3/10,\qquad
Q_1(1,B)=1/4+V_2(1)=3/10.
\]
Thus either order is optimal, with value \(3/10\). The dynamic program explicitly prices the option value of preserving the one-use information resource.
