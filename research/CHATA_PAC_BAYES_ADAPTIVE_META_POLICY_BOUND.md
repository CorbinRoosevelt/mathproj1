# ChatA: data-dependent posteriors over meta-policies — a PAC-Bayes bound

**Status:** proved one-sided PAC-Bayes generalization bound for data-dependent distributions over a fixed countable policy class.  
**Question:** can the learner adapt its distribution over candidate learning procedures using observed tasks, without invalidating the evaluation guarantee?

## 1. Setup

Let \(\Phi\) be a countable class of candidate meta-policies. A candidate specifies the complete procedure: task-level prediction/action, information acquisition, internal updating, stopping, and resource use. Let \(\tau_1,\ldots,\tau_m\) be iid tasks from a fixed distribution \(\mu\). For each \(\phi\in\Phi\), let \(Z(\phi,\tau)\in[0,1]\) be its bounded task loss, including query and computation costs after suitable normalization.

Write
\[
R(\phi)=\mathbb E_{\tau\sim\mu}Z(\phi,\tau),\qquad
\widehat R_S(\phi)=\frac1m\sum_{i=1}^m Z(\phi,\tau_i).
\]
Choose a prior distribution \(P\) on \(\Phi\) before observing the sample. After seeing the sample \(S\), the meta-learner may choose any posterior distribution \(Q_S\) on \(\Phi\), including a data-dependent one. Assume \(Q_S\ll P\); otherwise its KL divergence is infinite and the bound is vacuous.

For a distribution \(Q\), abbreviate
\[
R(Q)=\mathbb E_{\phi\sim Q}R(\phi),\qquad
\widehat R_S(Q)=\mathbb E_{\phi\sim Q}\widehat R_S(\phi).
\]

## 2. PAC-Bayes-Hoeffding theorem

**Theorem.** For every fixed prior \(P\) and every \(\delta\in(0,1)\), with probability at least \(1-\delta\) over the iid sample \(S\), simultaneously for every posterior distribution \(Q\) (even one selected after observing \(S\)),
\[
\boxed{
R(Q)\le \widehat R_S(Q)
+\sqrt{\frac{\mathrm{KL}(Q\Vert P)+\log(1/\delta)}{2m}}
}.
\]

This form is a one-sided expected-loss bound. It does not require the posterior to be fixed independently of the evaluation sample; the price for adapting it is the KL divergence from the precommitted prior.

### Proof

For each fixed \(\phi\), Hoeffding's lemma and independence of the tasks imply, for every \(\lambda>0\),
\[
\mathbb E_S\exp\{\lambda(R(\phi)-\widehat R_S(\phi))\}
\le \exp\left(\frac{\lambda^2}{8m}\right).
\]
Integrate over the prior and apply Tonelli:
\[
\mathbb E_S\mathbb E_{\phi\sim P}
\exp\{\lambda(R(\phi)-\widehat R_S(\phi))\}
\le e^{\lambda^2/(8m)}.
\]
Markov's inequality gives, with probability at least \(1-\delta\),
\[
\mathbb E_{\phi\sim P}
e^{\lambda(R(\phi)-\widehat R_S(\phi))}
\le \frac{e^{\lambda^2/(8m)}}{\delta}.
\]
On this single event, the change-of-measure (Donsker–Varadhan) inequality gives simultaneously for every \(Q\ll P\):
\[
\lambda\bigl(R(Q)-\widehat R_S(Q)\bigr)
\le \mathrm{KL}(Q\Vert P)
+\log\mathbb E_{\phi\sim P}e^{\lambda(R(\phi)-\widehat R_S(\phi))}.
\]
Therefore
\[
R(Q)-\widehat R_S(Q)
\le \frac{\mathrm{KL}(Q\Vert P)+\log(1/\delta)}{\lambda}
+\frac{\lambda}{8m}.
\]
Optimizing the right-hand side over \(\lambda>0\) yields the stated square-root bound. \(\square\)

## 3. What this adds to the countable-class result

The preceding countable-class note used a fixed complexity prior to penalize each individual candidate and select a penalized empirical minimizer. The present theorem allows the learner to form a *distribution* over procedures after seeing the data. It can concentrate probability on procedures that performed well on observed tasks, while paying for how far that posterior moved from its precommitted prior.

For a point mass \(Q=\delta_\phi\), the KL term is \(\log(1/P(\phi))\), recovering an individual Occam-style complexity penalty. For a diffuse posterior, the KL term measures the information the sample-driven selection has injected into the choice of policy.

The guarantee concerns the posterior mixture's expected task loss. If deployment samples a procedure once from \(Q\), its expected risk is exactly \(R(Q)\). It does not claim every sampled procedure is individually good.

## 4. Recursive learning interpretation

A candidate \(\phi\) may itself implement many internal levels:
- object-level hypothesis updating;
- selection of information-gathering actions;
- adaptation of the acquisition policy;
- adaptation of the updater or stopping rule;
- further meta-adaptation of those procedures.

The theorem is agnostic to that internal architecture. It controls the complete externally evaluated loss of the sampled procedure. Thus a data-dependent meta-learner can adapt its distribution over recursively structured learners, provided all candidates belong to a class fixed in advance and the task-level loss is bounded.

This is a stronger formal answer to one part of the user's original question: a learner can improve *which learning procedure it deploys* based on experience, while retaining a finite-sample generalization guarantee. But the guarantee is relative to a supplied prior and policy language. It does not explain how the prior, language, or candidate-generating mechanism arises from nothing.

## 5. Crucial limitations and experimental implications

1. **The prior is external.** If the prior is selected after seeing the same sample, the proof does not apply as stated. One can use a separate prior-design sample, a hierarchical prior fixed before evaluation, or account for prior selection in a larger model.
2. **The class is fixed.** A posterior can reweight candidates but cannot assign positive mass to a procedure outside the support of \(P\). Generating new procedures requires a predeclared encompassing language or a separate valid analysis.
3. **Tasks must be iid from the deployment distribution.** Distribution shift is not repaired by PAC-Bayes. A separate robustness assumption/bound is required.
4. **Loss must be bounded.** Unbounded compute or query use must be capped, normalized, or handled with a different tail assumption. Costs omitted from the loss are not controlled.
5. **This is not a strict-improvement theorem by itself.** It says the selected mixture generalizes relative to its empirical performance plus a complexity penalty. To prove improvement over an incumbent, compare the incumbent and posterior on the same fresh-task risk scale and require the margin to exceed the bound (or derive a paired-difference bound).
6. **The posterior can overfit less, not magically avoid all overfitting.** A highly concentrated posterior on a sample-favored complex procedure pays a large KL penalty.

## 6. A testable next proposition

Let \(Q_S\) minimize
\[
\widehat R_S(Q)+\sqrt{\frac{\mathrm{KL}(Q\Vert P)+\log(1/\delta)}{2m}}
\]
over a specified posterior family. The theorem immediately certifies its population risk relative to this objective's empirical component. The next nontrivial work is to analyze computationally constrained approximate minimizers and sequential task arrival, where the learner updates \(Q_t\) over time and may also modify the policy language.

A useful exact experiment should compare:
- fixed single-policy selection;
- posterior reweighting over a fixed policy class;
- online expansion of the policy class;
- evaluation on fresh tasks versus reused tasks.

This will expose exactly which form of recursive adaptation the fixed-class guarantee covers and where new theory is needed.

**Novelty boundary:** the proof is a standard PAC-Bayes-Hoeffding change-of-measure argument, not claimed as new. The research contribution here is to state its precise scope for recursively structured, cost-accounted meta-policies and identify the policy-generation gap. A literature audit is required before novelty claims.


## 7. Program synthesis inside a fixed universal language

A data-dependent synthesizer may output a program that was not on the researcher's explicit shortlist. This is still covered if all outputs belong to a fixed prefix-free universal language chosen before evaluation. With prior mass (P(p)=2^{-|p|}) on valid codewords (and leftover Kraft mass assigned to a dummy policy), the point-posterior choice (Q_S=\delta_{p_S}) gives
[
R(p_S)\le\widehat R_S(p_S)
+\sqrt{\frac{|p_S|\log2+\log(1/\delta)}{2m}}.
]
See `research/CHATA_PROGRAM_SYNTHESIS_PAC_BAYES_CODE_LENGTH.md` for the full statement and boundaries. The fixed-class assumption therefore does not forbid new programs relative to a working shortlist; it forbids moving outside the predeclared language/prior/evaluator. This is a standard code-length corollary, not a new PAC-Bayes result.
