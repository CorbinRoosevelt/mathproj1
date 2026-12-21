# Exact finite inquiry environment: search, integration, stopping, and method selection

**Status:** exact coordinator model and executable arithmetic audit, 2026-12-21.  
**Artifact:** `research/scripts/epistemic_inquiry_toy_model.py`.  
**Claim level:** finite model calculation; not a general theorem about learners or an empirical claim.

## 1. Purpose

The epistemic-method account asks whether learning can change not only domain representations but the procedures used to find, connect, test, and evaluate information. This note builds a deliberately small environment in which those operations are visible and resource-accounted.

The model is designed to expose four distinct operations:
1. **Search:** choose between a fixed direct query and a route whose value depends on its hidden type.
2. **Dead-end recognition:** distinguish a temporarily blocked route from a genuinely exhausted route.
3. **Linking:** combine two acquired binary facts into a typed XOR relation.
4. **Idea generation and verification:** generate the set of hypotheses consistent with the evidence, then verify the selected hypothesis.

The exact environment is small enough for exhaustive checking. Its purpose is to make the causal and decision structure inspectable before scaling to richer settings.

## 2. Task and evidence model

Each task has a hidden target
[
z=(z_0,z_1)in{0,1}^2,
]
uniform over the four possible targets. The learner must identify both bits.

There is also a hidden route type:
- (R=T) (temporary): a shortcut is initially blocked by a prerequisite, but becomes productive after the learner acquires bit (z_1);
- (R=I) (impossible): the shortcut is exhausted and remains unproductive.

The route probe is deliberately diagnostic:
[
operatorname{probe}(R)=
egin{cases}
	exttt{BLOCKED},&R=T,\
	exttt{EXHAUSTED},&R=I.
end{cases}
]
The route probe costs (2/5). Querying either primitive bit directly costs (1). After bit (z_1) is known, retrying a temporary route reveals (z_0) at cost (3/10). The impossible route never reveals a bit.

After acquiring both bits, the learner:
- links them using (z_0mathbin{mathrm{XOR}}z_1), cost (1/10);
- generates all target hypotheses consistent with the acquired facts, cost (1/10);
- verifies its unique remaining hypothesis, cost (1/5).

All costs are exact rational numbers. The route-type prevalence is
[
p=Pr(R=T).
]
The task prior over (z) is uniform and independent of route type.

## 3. Compared inquiry methods

### Direct fixed search

Query both bits directly. This always solves the task and costs
[
C_D=1+1+	frac1{10}+	frac1{10}+	frac15
=	frac{12}{5}=2.4.
]

### Calibrated probe policy

1. Probe the route.
2. Acquire (z_1).
3. If the feedback was 	exttt{BLOCKED}, retry the route and acquire (z_0).
4. If the feedback was 	exttt{EXHAUSTED}, abandon that route and query (z_0) directly.
5. Link the facts, generate the consistent hypothesis set, and verify.

Its conditional costs are:
[
C_{Pmid T}=	frac25+1+	frac3{10}+	frac1{10}+	frac1{10}+	frac15
=	frac{21}{10}=2.1,
]
[
C_{Pmid I}=	frac25+1+1+	frac1{10}+	frac1{10}+	frac15
=	frac{14}{5}=2.8.
]
Therefore
[
oxed{mathbb E[C_P]=p	frac{21}{10}+(1-p)	frac{14}{5}
=	frac{14}{5}-	frac7{10}p.}
]

Comparing this with direct search gives the exact decision threshold:
[
mathbb E[C_P]<C_D
iff 	frac{14}{5}-	frac7{10}p<	frac{12}{5}
iff oxed{p>	frac47.}
]
At (p=4/7), the two methods tie. Thus even a perfectly calibrated method should not always probe: the right inquiry strategy depends on the task distribution and resource costs.

### Two deliberately defective stopping methods

- **Retry every failure:** after acquiring (z_1), retry the route regardless of whether the probe said 	exttt{BLOCKED} or 	exttt{EXHAUSTED}. It wastes (3/10) on every impossible route. Its expected cost is (31/10-p).
- **Abandon every failure:** treat both feedback types as permanent dead ends and query (z_0) directly. Its cost is (14/5), regardless of (p).

The distinction between these methods is not raw persistence versus caution. It is whether the learner extracts and correctly uses the *type* of negative feedback.

## 4. Exact result table

| Temporary-route prevalence (p) | Direct | Calibrated probe | Retry every failure |
|---:|---:|---:|---:|
| (0) | (12/5) | (14/5) | (31/10) |
| (1/2) | (12/5) | (49/20) | (13/5) |
| (4/7) | (12/5) | (12/5) | (177/70) |
| (1) | (12/5) | (21/10) | (21/10) |

The executable script enumerates all four targets, both route types, and all four policies. It checks that:
- both facts are always recovered;
- the XOR relation is correct;
- the generated consistent hypothesis set is a singleton;
- the verified hypothesis equals the hidden target;
- the exact expected-cost formulas and threshold hold.

Run:
```bash
python research/scripts/epistemic_inquiry_toy_model.py
```

The script uses only the Python standard library and exact `Fraction` arithmetic. The calculation was independently checked in-session with exact rational arithmetic; the script itself is the reproducibility artifact.

## 5. Method learning and prior shift

Suppose the learner does not know (p). With a Beta(1,1) prior and observed route outcomes, after (s) temporary and (f) impossible routes its posterior mean is
[
widehat p=rac{s+1}{s+f+2}.
]
A simple meta-policy chooses the calibrated probe when (widehat p>4/7), and direct search otherwise. The script implements this selection rule.

This exhibits a genuine method-level update: experience changes the policy used to choose future inquiries. But it also exposes a limitation. If training tasks make (p) close to one, the learner selects probing. If deployment shifts to (p=0), probing costs (14/5), while direct search costs (12/5). The learned method is not universally superior; its value is distribution-relative.

This is a minimal instance of the broader recursive loop:
[
	ext{task experience}	o	ext{estimate route prevalence}
	o	ext{change search policy}	o	ext{change future evidence and cost}.
]

## 6. What this model establishes—and what it does not

**Established by exact calculation in this model**
- Search policy choice can be optimized against expected information-acquisition cost.
- The *type* of failure matters: a blocked route and an exhausted route warrant different future actions.
- Linking and hypothesis generation can be represented as explicit stages between acquisition and verification.
- A simple experience-updated meta-policy can learn a search preference.
- The preferred method has a precise task-prior threshold and can lose under prior shift.

**Not established**
- That the chosen costs or route feedback structure describe real learners.
- That all dead ends are diagnostically labelled; in realistic settings feedback may be noisy, censored, or ambiguous.
- That XOR linking captures semantic integration or causal reasoning.
- That a singleton hypothesis class implies explanatory understanding.
- That Beta-mean thresholding is optimal under arbitrary priors, nonstationarity, or policy-dependent task generation.
- That this finite model captures open-ended idea generation or creativity.

The model gives a controlled baseline. A next extension should make route feedback noisy and partially observed, allow the learner to generate its own candidate routes, and include a held-out task family to test whether method learning transfers.

## 7. Next bounded experiments

1. **Noisy dead-end signals:** let 	exttt{BLOCKED}/	exttt{EXHAUSTED} be misclassified with probability (epsilon); derive the optimal retry threshold and the cost of false abandonment versus wasted continuation.
2. **Learned relation schemas:** introduce several candidate typed links, only some valid for a given task family; let counterexamples update link-selection confidence.
3. **Bounded idea grammar:** generate hypotheses from a finite grammar, with a verifier returning counterexamples or partial constraints; compare proposal diversity and validation cost.
4. **Policy-dependent sampling:** let the selected search policy alter which route types are encountered; determine when naive prevalence estimates become selection-biased.
5. **Distribution shift:** train the method policy on one route prevalence and evaluate on another, with an explicit adaptation budget.

The first extension—noisy feedback and the optimal dead-end decision—is the most direct next mathematical step because it turns the clean feedback distinction into a genuine inference-and-control problem.
