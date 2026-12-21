# Almost-sure oracle consistency for countable meta-policy classes

**Status:** derived from the countable-class Hoeffding oracle inequality; standard statistical consequence, not a novelty claim.  
**Question:** when does a single data-dependent meta-selection procedure asymptotically approach the best candidate in a countable class?

## 1. Setup

Let \(\Phi\) be countable with a fixed prior \(\pi(\phi)>0\) and \(\sum_{\phi\in\Phi}\pi(\phi)=1\). Tasks \(\tau_1,\tau_2,\ldots\) are iid from one fixed distribution \(\mu\). Each complete meta-policy has measurable bounded loss \(Z(\phi,\tau)\in[0,1]\), including acquisition and computation costs. Write
\[
R(\phi)=\mathbb E_\mu Z(\phi,\tau),\qquad
\widehat R_m(\phi)=\frac1m\sum_{j=1}^m Z(\phi,\tau_j).
\]

Let \(\eta_m>0\) be a deterministic optimization tolerance with \(\eta_m\to0\). For confidence parameter \(\delta\in(0,1)\), set
\[
\delta_m=\frac{\delta}{m(m+1)},\qquad
\epsilon_m(\phi)=
\sqrt{\frac{\log(2/(\delta_m\pi(\phi)))}{2m}}.
\]
At sample size m, assume a measurable \(\eta_m\)-approximate minimizer \(\widehat\phi_m\) is selected, with
\[
J_m(\phi)=\widehat R_m(\phi)+2\epsilon_m(\phi),
\]
and
\[
J_m(\widehat\phi_m)\le\inf_{\phi\in\Phi}J_m(\phi)+\eta_m.
\]
Because \(\Phi\) is countable, a measurable approximate selection can be defined by enumeration and a fixed tie-breaking order. This is a statistical existence statement, not a claim that the search is computable.
meaning
\[
J_m(\widehat\phi_m)\le\inf_{\phi\in\Phi}J_m(\phi)+\eta_m.
\]

## 2. Theorem

With probability one,
\[
\boxed{
\lim_{m\to\infty}R(\widehat\phi_m)
=\inf_{\phi\in\Phi}R(\phi).
}
\]
This is consistency relative to the fixed task distribution and the supplied countable class. The infimum need not be attained by any one candidate.

## 3. Proof

For fixed m and \(\phi\), Hoeffding gives
\[
\Pr\left(
|R(\phi)-\widehat R_m(\phi)|>\epsilon_m(\phi)
\right)
\le \delta_m\pi(\phi).
\]
Union-bound over all candidates and all positive integers m:
\[
\Pr(\text{any deviation event})
\le\sum_{m=1}^\infty\sum_{\phi\in\Phi}\delta_m\pi(\phi)
=\sum_{m=1}^\infty\frac{\delta}{m(m+1)}
=\delta.
\]
Hence with probability at least \(1-\delta\), every candidate and every sample size simultaneously satisfy the deviation bound.

On this event, for every comparator \(\phi\),
\[
\begin{aligned}
R(\widehat\phi_m)
&\le\widehat R_m(\widehat\phi_m)+\epsilon_m(\widehat\phi_m)\\
&\le J_m(\widehat\phi_m)\\
&\le J_m(\phi)+\eta_m\\
&\le R(\phi)+3\epsilon_m(\phi)+\eta_m.
\end{aligned}
\]
Taking the infimum over \(\phi\),
\[
R(\widehat\phi_m)
\le\inf_{\phi\in\Phi}
\{R(\phi)+3\epsilon_m(\phi)\}+\eta_m.
\]
For each fixed \(\phi\), \(\epsilon_m(\phi)\to0\), since its numerator grows only logarithmically in m. Therefore
\[
\limsup_m R(\widehat\phi_m)
\le\inf_{\phi\in\Phi}R(\phi).
\]
The reverse inequality \(R(\widehat\phi_m)\ge\inf_{\phi\in\Phi}R(\phi)\) holds by definition, so convergence follows on this event. Since the argument holds with probability at least \(1-\delta\) for every \(\delta>0\), the convergence event has probability one. \(\square\)

## 4. Interpretation for recursive learning

The countable class may consist of arbitrary finite programs that implement:
- an object-level learner;
- an information-acquisition policy;
- an updater or stopping rule;
- a meta-learner that changes those procedures;
- further recursively specified meta-levels.

If all these are encoded as candidate programs with positive prior mass and bounded resource-inclusive loss, the theorem says that penalized empirical selection can asymptotically approach the best expected task risk in that class. It does not require the infimum-risk program to be known in advance or even to exist.

## 5. Exact limitations

This is **not** a universal best learner across all possible task distributions. The task distribution \(\mu\) is fixed. It is not a guarantee for distribution shift, non-iid task sequences, persistent cross-episode state, or a changing external evaluator. It does not prove that the approximate minimizer can be found computably; \(\eta_m\)-optimization is an algorithmic requirement, not a consequence of the statistical bound. The theorem also does not account for the cost of the outer search/selection algorithm unless that cost is explicitly added to the evaluated meta-level loss. If the program language omits the best procedure, consistency is only relative to the misspecified class.

The theorem also does not show strict improvement at every finite m. It is an asymptotic oracle statement; finite-sample guarantees retain the explicit complexity penalty.

## 6. What “average-best” can mean mathematically

For a specified \(\mu\), loss, resource budget, and countable candidate class, the infimum \(\inf_{\phi\in\Phi}R(\phi)\) is a precise average-best benchmark. The theorem supplies an asymptotically consistent selection rule, assuming the penalized optimization can be performed to vanishing error.

Changing \(\mu\), the loss, resource budget, or candidate class changes the benchmark. Thus this is a rigorous answer to a *conditional* average-best question, not evidence for a distribution-free or task-independent ideal learner.
