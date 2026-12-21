# Coordinator synthesis: learning, recursive improvement, and the limits of universalization

**Date:** 2026-12-21 UTC  
**Status:** synthesis of current verified repository work; not a claim that the programme's central question is solved.

## 1. The object of study has at least three layers

The current evidence supports keeping three notions separate.

1. **Evidence-responsive adaptation (descriptive):** a system's persistent state or future dispositions change causally in response to information.
2. **Validated learning gain (normative):** under a declared task distribution, loss, horizon, and resource budget, the adapted system has lower independently evaluated expected loss.
3. **Learning-to-learn:** the system changes its information-acquisition, update, stopping, or procedure-selection rule, and the change itself is evaluated on fresh tasks or under a valid adaptive-data guarantee.

A system can adapt without improving; improve a benchmark without improving deployment; or improve one task distribution while worsening under another. ChatC's task-prior reversal and benchmark/deployment construction, and ChatF's adaptive holdout-reuse example, are exact counterexamples to unqualified internal-score claims.

## 2. Information acquisition belongs inside the learner

A learning procedure is not just an update map applied to a fixed dataset. It can choose queries, pay information/computation costs, receive observations from policy-specific kernels, update internal memory, and make decisions. The acquisition policy therefore affects both what the learner knows and the future trajectory it induces.

The partial-feedback note gives the one-round importance-weighted estimator
\[
\widehat\mu_t(i)=
\frac{\mathbf 1\{I_t=i\}L_t(I_t)}{p_t(i)}
\]
and proves conditional unbiasedness for a candidate's one-round expected loss under its own observation kernel, provided selection probabilities are known and positive and the environment is non-anticipating. Its variance scales at most as \(1/p_t(i)\).

This result has a deliberately narrow target. It does not reconstruct unobserved counterfactual histories or provide trajectory-level regret when a policy's actions change future states.

## 3. The comparator must match the persistence structure

Four distinct objectives now appear in the repo:

- **One-step conditional arm risk:** compare policies at a common current context/state, integrating over each policy's current observation channel.
- **Reset-episode trajectory risk:** run one complete stateful learner for an episode, then reset all state relevant to future losses. The episode trajectory cost is one bandit-arm outcome.
- **Mixed-policy within-episode value:** switch candidates while persistent environment/learner state is carried forward. The next candidate inherits the state created by earlier choices.
- **Dynamic-control value:** optimize a time-varying/history-dependent policy over the full controlled process.

Two exact examples demonstrate that these rankings can differ. In the deterministic two-state example, at the common initial state A has loss 0 and B has loss \(2/5\); over two rounds, always-A costs 1 while always-B costs \(4/5\), and a dynamic policy B then A costs \(2/5\). In the information-resource example, a one-use perfect sensor has immediate loss \(1/20\) versus \(1/4\) for a persistent noisy sensor, but over two rounds the fixed policies cost \(3/5\) and \(1/2\), while using the perfect sensor exactly once costs \(3/10\). Thus even “trajectory value” is incomplete until the comparator class is specified.

The episode-reset reduction is the clean bridge to ordinary bandits: one candidate controls the whole episode, all relevant state resets between episodes, and the comparator is the best fixed complete candidate across episodes. The explicit EXP3 note proves the standard expected \(O(\sqrt{KT\log K})\) regret bound in this reset/oblivious-loss setting. Persistent cross-episode state requires a controlled-process model.

## 4. What recursive levels can be unified, and what that does not mean

If a finite or computably generated hierarchy of learners, updaters, acquisition rules, and meta-updaters has a bounded executable description, a universal interpreter can represent the complete stack as one program. This is an encoding result. It does not prove the hierarchy is semantically redundant, computationally small, convergent, or optimal.

A fixed universal prefix language with a code prior \(P(p)=2^{-|p|}\) supports a PAC-Bayes bound for a program synthesized after seeing the evaluation sample:
\[
R(p_S)\le\widehat R_S(p_S)+
\sqrt{\frac{|p_S|\log2+\log(1/\delta)}{2m}}.
\]
“New relative to the current shortlist” is therefore allowed if the output is a program in the predeclared language. A countable hyper-prior similarly permits data-dependent selection among a predeclared family of languages. The external code, prior, task distribution, and evaluator remain fixed.
 A further invariance calculation shows that, when two universal prefix machines describe the same computable policy class, their code-length penalties differ by at most an additive compiler constant, so the asymptotic infimum-risk benchmark is machine-independent. Strict machine-specific runtime caps can still alter the resource-valid class.

For a countable full-support program class, bounded iid task losses, and a measurable penalized selector whose optimization error vanishes, the selected risk converges almost surely to the infimum risk within that class. This is a conditional average-best theorem: it is relative to one task distribution and one supplied program language. It does not imply a distribution-free ideal learner, and it does not imply the penalized search is computable or affordable.

## 5. Established results versus the actual open problem

The finite/countable Hoeffding bounds, PAC-Bayes bounds, exponential-weights regret bound, importance-weighted bandit identity, belief-state sufficiency, and finite-horizon Bellman recursion used in the current artifacts are standard mathematical tools. Their careful application clarifies assumptions but should not be presented as novel theorems.

The remaining research bottlenecks are more specific:

1. **Persistent partial feedback:** derive useful regret/generalization guarantees when candidate learning policies alter state occupancy and observation histories, rather than merely producing exogenous arm losses.
2. **Endogenous policy-class generation:** handle a candidate language or synthesis mechanism that itself changes, without quietly treating it as fixed inside an unacknowledged outer language.
3. **Outer evaluation/prior problem:** justify the task distribution, evaluator, and complexity prior without circularly assuming a higher-level evaluator/prior that already supplies the desired answer.
4. **Resource-aware computability:** distinguish statistical existence of a near-optimal selector from a computable procedure that finds it within a finite resource budget.

## 6. Current decision

- **GO:** continue exact finite controlled-process models and independent adversarial audits; seek a nontrivial stateful partial-feedback theorem with an explicit trajectory comparator.
- **NARROW:** describe countable-program consistency as asymptotic optimality relative to a fixed computable class and task distribution.
- **REJECT:** claims of a universal best learner, a collapse of all meta-levels, or external improvement based solely on a learner's own rising score.
- **PRESERVE:** the user's earlier structural-compression/self-description hypotheses as possible future connections, not as assumptions governing this learning programme.

The immediate mathematical question is now: **what is the weakest controlled-process and feedback structure under which a learner can improve its own acquisition/update policy while retaining a non-vacuous, externally testable trajectory-level guarantee?**
