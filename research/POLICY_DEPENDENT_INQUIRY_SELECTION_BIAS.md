# Policy-dependent inquiry sampling: an exact selection-bias counterexample

**Status:** exact two-stratum counterexample and executable rational-arithmetic audit, 2026-12-21.  
**Artifact:** `research/scripts/epistemic_inquiry_selection_bias.py`.  
**Claim level:** exact finite counterexample; no general estimator theorem is claimed.

## 1. Why this matters

The learner's inquiry policy determines which experiences it gets to observe. If it probes some kinds of tasks more often than others, the route types in its collected data need not reflect the task population. A pooled estimate of route prevalence can therefore be wrong for the policy decision it is being used to make.

This is not merely ordinary finite-sample noise. It persists in the infinite-data limit whenever selection changes the mixture of task strata.

## 2. Exact two-stratum construction

There are two observable task strata, (A) and (B), equally common:
[
P(A)=P(B)=	frac12.
]
The temporary-route prevalences differ:
[
P(Tmid A)=	frac9{10},qquad P(Tmid B)=	frac1{10}.
]
The population prevalence is therefore
[
p_{m pop}=	frac12cdot	frac9{10}+	frac12cdot	frac1{10}
=oxed{	frac12}.
]

Suppose the current search policy probes stratum (A) with probability (9/10), but probes stratum (B) with probability (1/10). Among selected/probed tasks,
[
P(Tmid	ext{selected})
=rac{
	frac12cdot	frac9{10}cdot	frac9{10}
+	frac12cdot	frac1{10}cdot	frac1{10}
}{
	frac12cdot	frac9{10}+	frac12cdot	frac1{10}
}
=oxed{	frac{41}{50}=0.82}.
]
Thus the selected sample suggests a temporary-route prevalence of (0.82), although the population prevalence is (0.5).

## 3. The bias reverses the global method decision

From the preceding exact inquiry model:
[
C_{m direct}=	frac{12}{5},qquad
C_{m probe}(p)=	frac{14}{5}-	frac7{10}p,
]
and global probing is preferred only when (p>4/7).

The selected-sample estimate (41/50) exceeds (4/7), so a naive pooled learner selects global probing. But the true population prevalence is (1/2), giving
[
C_{m probe}(	frac12)=	frac{49}{20}=2.45
>	frac{12}{5}=2.4=C_{m direct}.
]
The method selected from the biased pooled sample is worse than direct search on the actual task population.

The stratum itself is observed, however. If the learner estimates and uses conditional prevalences, it should probe in (A) and search directly in (B):
[
C_{m stratified}
=	frac12 C_{m probe}(	frac9{10})
+	frac12 C_{m direct}
=oxed{	frac{457}{200}=2.285}.
]
This is better than either global policy. The lesson is not “always correct selection bias by one weighting formula”; it is that the estimand must match the decision. If task strata matter to the optimal action, preserve and use them rather than pool them away.

## 4. Positivity and what cannot be learned

Now suppose the learner never probes stratum (B). Its selection probability there is zero. The observed selected data then reveal (P(Tmid A)) but contain no information about (P(Tmid B)).

For example, both environments
[
(P(Tmid A),P(Tmid B))=(	frac9{10},	frac1{10})
quad	ext{and}quad
(	frac9{10},	frac{99}{100})
]
produce the same selected-route distribution when (B) is never sampled, but have different population prevalences. No amount of data from the selected sample distinguishes them.

This is a positivity/overlap failure: counterfactual performance in an unvisited stratum is not identified from the selected observations alone. Some exploration, external structural assumptions, or other source of information is needed.

## 5. Implications for learning how to learn

A learner's method state affects its evidence stream. Therefore:
- the empirical distribution of observed experiences is policy-dependent;
- naive estimates of population properties can be selection-biased;
- a method that exploits its current beliefs may stop gathering evidence that could falsify them;
- stratification helps when relevant task features are observed and there is overlap;
- randomized exploration or justified causal models may be needed when the policy selects on latent variables or prior outcomes.

This adds a further feedback loop to the learning framework:
[
	ext{method}	o	ext{selected experience}	o
	ext{estimated environment}	o	ext{updated method}.
]
The loop can reinforce a mistaken model. A capable learner therefore needs not only search and stopping methods, but also methods for monitoring how its own search policy shapes the evidence on which it updates.

## 6. Reproducibility

Run:
```bash
python research/scripts/epistemic_inquiry_selection_bias.py
```

The script uses exact `Fraction` arithmetic and checks:
- population prevalence (1/2) versus selected prevalence (41/50);
- reversal of the global direct/probe choice under naive pooling;
- the better stratum-conditional policy cost (457/200);
- failure of identification when one stratum has zero selection probability.

The script was executed successfully in a local Python environment; all assertions passed.

## 7. Next mathematical target

Replace the two fixed strata with a sequential setting in which the learner's current beliefs determine its next query and the resulting observations affect future selection. Compare:
1. pooled Bayesian updating under the selected-data likelihood;
2. conditional updating given observed task strata;
3. randomized exploration with a known propensity;
4. a structural causal model for policy-dependent acquisition.

The goal is to identify assumptions under which the learner can consistently estimate the value of an alternative inquiry policy, rather than only the outcomes of the policy it already follows.
