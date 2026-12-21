# Universal-machine invariance of the asymptotic meta-learning benchmark

**Status:** standard Kolmogorov invariance theorem combined with the countable-class oracle bound; a precise partial answer to language dependence.  
**Question:** does choosing a different universal coding language change the asymptotic “best computable learner” benchmark?

## 1. Setup

Fix one external task distribution \(\mu\), one evaluation protocol, one bounded resource-accounted loss \(Z(\phi,\tau)\in[0,1]\), and one common semantics mapping executable programs to complete meta-policies.

Let U and V be universal prefix machines. For a computable meta-policy \(\phi\), define its shortest description lengths
\[
K_U(\phi)=\min\{|p|:U(p)\text{ denotes }\phi\},\qquad
K_V(\phi)=\min\{|q|:V(q)\text{ denotes }\phi\}.
\]
Assume both machines describe the same class \(\Phi_{\mathrm{comp}}\) of resource-valid computable meta-policies. For each machine, choose one shortest valid codeword per policy. These codewords form a subset of the prefix-free program domain, so Kraft's inequality gives \(\sum_{\phi\in\Phi_{\mathrm{comp}}}2^{-K_U(\phi)}\le1\) (and similarly for V); any leftover mass can be assigned to a dummy policy. Thus the code-length penalties correspond to valid countable-class priors.

The prefix-machine invariance theorem gives constants \(c_{UV},c_{VU}\), independent of \(\phi\), such that
\[
K_U(\phi)\le K_V(\phi)+c_{UV},\qquad
K_V(\phi)\le K_U(\phi)+c_{VU}.
\]
Let \(C=\max(c_{UV},c_{VU})\). Then
\[
|K_U(\phi)-K_V(\phi)|\le C
\quad\text{for every }\phi\in\Phi_{\mathrm{comp}}.
\]

## 2. Uniform comparison of code-length penalties

For a confidence schedule \(\delta_m\in(0,1)\), define the oracle penalty
\[
b_m^U(\phi)=
3\sqrt{\frac{K_U(\phi)\log2+\log(2/\delta_m)}{2m}},
\]
and similarly \(b_m^V\).

Using \(|\sqrt{x}-\sqrt{y}|\le\sqrt{|x-y|}\) for nonnegative x,y,
\[
\boxed{
\sup_{\phi\in\Phi_{\mathrm{comp}}}
|b_m^U(\phi)-b_m^V(\phi)|
\le 3\sqrt{\frac{C\log2}{2m}}.
}
\]
The difference between the two universal-machine complexity penalties is therefore uniformly \(O(m^{-1/2})\).

## 3. Consequence for the oracle benchmark

The countable-class oracle inequality gives, for a penalized selector under U,
\[
R(\widehat\phi_m^U)
\le
\inf_{\phi\in\Phi_{\mathrm{comp}}}
\{R(\phi)+b_m^U(\phi)\}+\eta_m,
\]
and analogously for V. The two right-hand-side oracle expressions differ by at most
\[
3\sqrt{\frac{C\log2}{2m}}.
\]
Consequently, for fixed \(\mu\), evaluator, loss, and computable policy class, both universal machines have the same asymptotic oracle benchmark:
\[
\inf_{\phi\in\Phi_{\mathrm{comp}}}R(\phi).
\]
The almost-sure consistency theorem therefore has the same limiting risk benchmark under either machine, assuming the corresponding measurable penalized optimization errors vanish.

## 4. What this resolves and what it does not

**Resolved:** the choice between two universal prefix machines does not change the asymptotic infimum-risk benchmark over the common computable policy class. It changes finite-sample description penalties by an additive compiler constant, whose effect vanishes at rate \(m^{-1/2}\) in this bound.

**Not resolved:**
- the task distribution \(\mu\), loss, horizon, evaluator, and resource cap are still external;
- the computable-policy restriction excludes noncomputable learners;
- the additive constants can be substantial at realistic finite sample sizes;
- the theorem does not make penalized program search computable or efficient; strict machine-specific runtime/memory caps can also break equality of the resource-valid policy classes unless the compiler/simulation overhead is budgeted or the common class is defined extensionally;
- a machine that changes the semantics of the task/evaluator is not merely a different universal coding of the same policy class.

This is therefore a genuine but limited reduction of the outer-language problem. It shows that the *universal-machine convention* is asymptotically inessential once the computable policy semantics are fixed. It does not establish a task-independent prior or an evaluator-free notion of learning quality.

## 5. Research implication

The remaining outer assumptions should be separated rather than bundled together as “the prior”:
1. **Coding convention:** universal-machine choice, asymptotically invariant up to additive constants.
2. **Policy class:** all computable/resource-valid procedures, a substantive expressivity and computability choice.
3. **Task distribution and evaluator:** define what counts as success; not removed by coding invariance.
4. **Optimization mechanism:** determines whether the statistical oracle can actually be approached within finite computation.

This separation narrows the foundational question. The universal coding language itself need not be canonical for asymptotic comparison over computable learners, but the external task/evaluation semantics remain indispensable.
