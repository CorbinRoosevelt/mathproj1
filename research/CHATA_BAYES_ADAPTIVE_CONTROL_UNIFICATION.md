# ChatA: Bayes-adaptive control as a conditional unification of learning and action

**Status:** finite-hypothesis belief-state theorem and explicit scope.  
**Question:** under what assumptions can information acquisition, inference, task action, and adaptation of a query policy be represented as one control process?

## 1. Finite latent-environment model

Let \(\Theta\) be a finite set of possible environment models. The true but unknown model \(\theta\in\Theta\) is fixed during the horizon. Let \(X\) be a finite physical/task state space, \(A(x)\) the available actions, and \(Y\) the observation space.

For each \(\theta\), suppose the environment has a known controlled kernel
\[
P_\theta(x',y\mid x,a).
\]
Actions may include information-gathering queries, experiments, calibration, and ordinary task actions. Let the one-step reward \(r_\theta(x,a,x',y)\) include all resource costs, including query and computation costs where those are part of the objective.

The learner's history is
\[
h_t=(x_0,a_0,y_1,x_1,\ldots,a_{t-1},y_t,x_t).
\]
It maintains the posterior belief
\[
b_t(\theta)=\Pr(\theta\mid h_t).
\]

## 2. Belief state is sufficient

Given current physical state \(x\), belief \(b\), and action \(a\), define the predictive kernel
\[
\bar P(x',y\mid x,b,a)
=\sum_{\theta\in\Theta}b(\theta)P_\theta(x',y\mid x,a).
\]
Whenever the denominator is positive, Bayes' rule gives the next belief
\[
\tau(b,x,a,x',y)(\theta)
=
\frac{b(\theta)P_\theta(x',y\mid x,a)}
{\bar P(x',y\mid x,b,a)}.
\]
The expected one-step reward is
\[
\bar r(x,b,a)
=\sum_{\theta,x',y}b(\theta)P_\theta(x',y\mid x,a)
r_\theta(x,a,x',y).
\]

**Proposition (belief-state Markov property).** Under the stated model, conditional on the current pair \((x_t,b_t)\) and selected action \(a_t\), the joint distribution of \((x_{t+1},y_{t+1},b_{t+1})\) is independent of the earlier history. Thus \((x_t,b_t)\) is a sufficient controlled state for finite-horizon expected-reward optimization.

**Reason.** The predictive distribution is the mixture \(\bar P\), which depends on history only through the current posterior \(b_t\) and physical state \(x_t\). The posterior update is the deterministic map \(\tau\) of the current belief, action, and new transition/observation. Therefore the conditional law of the next belief-state is history-independent once \((x_t,b_t,a_t)\) is given. \(\square\)

For a finite horizon, an optimal policy can consequently be chosen as a function of \((x,b)\), not the entire raw history. Its Bellman recursion is
\[
V_t(x,b)=\max_{a\in A(x)}
\left[
\bar r(x,b,a)+
\sum_{x',y}\bar P(x',y\mid x,b,a)
V_{t+1}\bigl(x',\tau(b,x,a,x',y)\bigr)
\right],
\]
with a specified terminal value.

This is a genuine state reduction: histories that induce the same physical state and posterior have the same future decision problem.

## 3. Where the apparent levels go

Within this model:
- **Information acquisition** is an action \(a\) chosen by the learner.
- **Learning about the environment** is the posterior update \(b\mapsto\tau(b,\ldots)\).
- **Task action** is selected by the same Bellman optimization.
- **Learning which query/channel/policy is effective** is inference about components of \(\theta\), provided those possibilities are included in \(\Theta\).
- **Resource accounting** is included in \(r_\theta\).

So several activities often described as separate learning levels become one partially observed control problem on the belief state \((x,b)\). The posterior is not merely a record of learning; it is a sufficient state variable for future action selection under the model.

## 4. Connection to ChatF's exact channel-calibration model

Take \(\Theta=\{H_A,H_B\}\), where the two hypotheses specify which of channels A and B is more accurate. Let \(x\) be trivial. A calibration action chooses channel A and observes whether it was correct; an exploitation action chooses A or B and receives its corresponding accuracy reward.

Then \(b(H_A)=p\) is exactly ChatF's belief state. Calibration changes \(p\) by Bayes' rule, and the Bellman comparison between calibrating and exploiting is a special case of the recursion above. The two-stage formula in \`research/CHATF_CALIBRATE_OR_EXPLOIT_DP.md\` is therefore not an extra meta-level algorithm sitting outside the task process: it is an optimal control calculation on a belief state.

The value-of-information curve in \`research/CHATF_CALIBRATION_VALUE_CURVE.md\` is a closed-form solution of one such finite-horizon instance.

## 5. What this does and does not unify

**Established:** for a correctly specified finite latent-model family with a known prior, the posterior plus physical state is sufficient for finite-horizon Bayes-optimal control. Query choice, inference, and exploitation can be optimized within one Bellman system.

**Not established:**
- a task-independent prior or canonical hypothesis family;
- a universal optimal learner across arbitrary environments;
- robustness when the true environment lies outside the prior's support;
- automatic discovery of a richer hypothesis language when the current \(\Theta\) is misspecified;
- optimality under arbitrary nonstationarity, unbounded horizons, or computational constraints;
- a fixed point or convergence of the belief/control dynamics.

The unification is conditional on choosing the latent model class and prior. If the model class excludes a relevant interaction, the posterior cannot recover it merely by updating more carefully. ChatF's parity-misspecification example is a finite warning: basis observations cannot identify an omitted interaction term until the learner expands its hypothesis family or chooses a diagnostic query.

## 6. Structural interpretation

This is stronger than tuple packaging but weaker than a foundational collapse.

- Tuple packaging says that several states can be stored together.
- Belief-state sufficiency says that, under a specified probabilistic model, the entire relevant history can be compressed to a posterior and physical state without changing the optimal control problem.
- A deeper theory would explain when the model family, prior, observation channels, and objective themselves can be derived from a common structure rather than supplied as primitives.

The last point remains open and is the real bridge to the user's original question about whether a general learning principle could emerge from deeper mathematics.

**Decision:** GO on Bayes-adaptive control as a concrete conditional unification; NARROW every claim to a specified model family, prior, reward, and horizon. Do not present it as a universal theory of learning.


## 5A. Can the hypothesis include the learning procedure itself?

Yes, conditionally. Enlarge the latent variable from an environment parameter \(\theta\) to a joint hypothesis
\[
\omega=(\theta,\lambda),
\]
where \(\lambda\) indexes a candidate information-acquisition/update procedure. If the observation and transition kernels under each \(\omega\) are specified, the posterior \(b_t(\omega)\) tracks uncertainty about both the world and the learner's procedure. Choosing actions by the same Bellman recursion can then adapt the procedure as evidence arrives.

This gives a precise finite-class way for meta-learning to be absorbed into ordinary belief-state control: the object being inferred includes the learning rule itself. A further meta-level can be included by letting \(\omega\) index candidate meta-update rules, and so on, provided the joint hypothesis family is specified.

But the regress has not been eliminated for free. The joint hypothesis space and prior are now doing the work. If the actual procedure or environment lies outside the support of the prior, posterior updating alone cannot invent it. If the learner is allowed to generate an unbounded new hypothesis language, the finite-state theorem no longer applies as stated; that language-generation process must itself be modelled and evaluated. This is a conditional closure under a chosen model family, not a proof that every possible level of learning is already represented.

