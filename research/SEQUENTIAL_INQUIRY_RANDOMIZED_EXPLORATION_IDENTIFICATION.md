# Sequential inquiry, randomized exploration, and policy-value identification

**Status:** exact finite identification model, 2026-12-21.  
**Artifact:** `research/scripts/epistemic_inquiry_sequential_identification.py`.  
**Claim level:** exact expectations and a positivity counterexample under an explicitly randomized design.

## 1. Three distributions that must not be conflated

Let (X) denote an observed task stratum, (T) the potential route type, and (Ain{0,1}) indicate whether the learner probes the route. The learner observes (T) only when (A=1). Three distinct objects matter:

1. **Population task law:** (P(X,T)), which describes the tasks the learner is meant to handle.
2. **Selected observation law:** (P(X,Tmid A=1)), which describes the route types in the learner's acquired probe data.
3. **Counterfactual policy-value law:** the distribution of outcomes and costs that would result under a specified alternative inquiry policy.

The selected law is generally not the population law. The counterfactual law is not obtained by simply treating selected observations as representative.

## 2. Exact two-stratum population

Use the same two strata as the preceding selection-bias counterexample:
[
P(A)=P(B)=	frac12,quad
P(Tmid A)=	frac9{10},quad
P(Tmid B)=	frac1{10}.
]
Thus
[
P(T)=oxed{	frac12}.
]

The learner randomizes whether to probe with known stratum-specific propensities
[
e(A)=P(A_{m probe}=1mid X=A)=	frac9{10},qquad
e(B)=	frac1{10}.
]
Assume the randomization is independent of the potential route type conditional on observed (X). This is the key design condition: within each stratum, selection is randomized rather than depending on the unobserved route type.

The selected-sample prevalence is
[
P(Tmid A_{m probe}=1)
=rac{sum_xP(x)e(x)P(Tmid x)}
{sum_xP(x)e(x)}
=oxed{	frac{41}{50}},
]
not (1/2). The exact script enumerates the joint observation law, including unprobed tasks with missing route type.

## 3. Known-propensity recovery

Define the inverse-propensity weighted (Horvitz–Thompson) prevalence statistic
[
widehat p_{m HT}=rac{A_{m probe}T}{e(X)}.
]
For one task, its expectation under the randomized design is
[
egin{aligned}
mathbb E[widehat p_{m HT}]
&=sum_xP(x),
mathbb E!left[
rac{A_{m probe}T}{e(x)}middle|X=x
ight]\
&=sum_xP(x),
rac{e(x)P(T=1mid x)}{e(x)}\
&=sum_xP(x)P(T=1mid x)\
&=oxed{P(T=1)=	frac12}.
end{aligned}
]
This is an exact expectation identity, not a claim that every finite realized sample gives the exact population rate. A sample average of these terms is unbiased under the design; consistency additionally requires suitable repeated-sampling and moment conditions.

The example therefore distinguishes a biased unweighted selected-sample rate (41/50) from a design-corrected expectation (1/2).

## 4. Conditional policy values

If the stratum is observed and both propensities are positive, the conditional route rates can be estimated within each stratum. The earlier exact cost model says probe when (p_x>4/7), otherwise query directly. Hence:
- stratum (A): probe, since (9/10>4/7);
- stratum (B): direct query, since (1/10<4/7).

The expected cost of this conditional policy is
[
	frac12left(	frac{14}{5}-	frac7{10}cdot	frac9{10}ight)
+	frac12cdot	frac{12}{5}
=oxed{	frac{457}{200}=2.285}.
]
The result is better than either global fixed method. The policy value is calculated under the population stratum weights, not the selected sample's stratum mix.

## 5. Positivity: a hard limit, not a variance inconvenience

If (e(B)=0), no B-stratum route outcomes are observed. Consider two populations:
[
(P(Tmid A),P(Tmid B))=(	frac9{10},	frac1{10})
]
and
[
(P(Tmid A),P(Tmid B))=(	frac9{10},	frac{99}{100}).
]
They induce the same selected observation law because only A is probed, but their population prevalences differ ((1/2) versus (189/200)). Thus the missing B-stratum potential outcomes are not identified by selected data, regardless of sample size.

Known propensity weighting cannot repair a zero propensity: division by zero reflects a genuine absence of overlap. Identification then requires additional exploration, external information, or structural assumptions that constrain the unobserved stratum.

## 6. What this establishes

Under the stated randomized-within-stratum design:
- the selected-observation distribution can differ sharply from the population distribution;
- known positive propensities recover the population prevalence in expectation;
- conditional estimates support task-stratum-specific inquiry choices;
- zero-probability selection prevents nonparametric identification of the unobserved stratum.

It does **not** establish that randomization is always feasible, that strata capture every confounder, or that inverse-propensity methods solve arbitrary adaptive selection. In a genuinely sequential learner, propensities may depend on the full observed history. Then identification needs sequential exchangeability, positivity at each relevant history, correctly logged action probabilities, and appropriate treatment of policy-induced changes in future states.

## 7. Reproducibility and next step

Run:
```bash
python research/scripts/epistemic_inquiry_sequential_identification.py
```

The exact-rational script checks the population/selected distinction, the propensity-weighted expectation, conditional policy cost, and the zero-overlap counterexample. Its core calculations were executed independently in-session with exact rational arithmetic; all assertions passed.

The next model should make the task sequence itself adaptive: each query changes the learner's state, the next action depends on that state, and future task/route distributions may depend on earlier choices. The target is a sequential identification statement with explicit history-dependent propensities, not an unqualified appeal to inverse-propensity weighting.
