# Noisy dead-end feedback: exact Bayesian retry thresholds

**Status:** exact finite extension of the epistemic inquiry model, 2026-12-21.  
**Artifact:** `research/scripts/epistemic_inquiry_noisy_feedback.py`.  
**Claim level:** exact Bayes decision calculation in the stated model.

## 1. Question

The noiseless model gave two perfectly diagnostic failure types:
- `BLOCKED`: the route is temporarily unproductive and may work after a prerequisite;
- `EXHAUSTED`: the route is genuinely impossible.

Real inquiry rarely supplies perfectly typed feedback. A failed search may be misread; an apparent dead end may be temporary; a promising route may be illusory. We now allow the signal to be wrong and derive the retry rule.

The hidden route is temporary (T) with prior probability (p), or impossible (I) with probability (1-p). The probe returns (B) (blocked) or (E) (exhausted), with symmetric error rate
[
0leepsilonle	frac12,
]
so
[
P(Bmid T)=P(Emid I)=1-epsilon,qquad
P(Emid T)=P(Bmid I)=epsilon.
]

The probe costs (2/5), acquiring the prerequisite bit costs (1), retrying costs (3/10), and a failed retry still requires the direct query at cost (1). Final integration/generation/verification costs (2/5). Direct acquisition without probing costs (12/5) in total.

## 2. Posterior decision rule

After signal (sin{B,E}), write
[
q_s=P(Tmid s).
]
There are two choices for acquiring the remaining fact:

- **Retry:** expected incremental cost (3/10+(1-q_s)cdot1=13/10-q_s).
- **Abandon and query directly:** incremental cost (1).

Therefore
[
oxed{	ext{retry after }siff q_s>	frac3{10}.}
]
At equality, the actions tie; the script chooses abandon as a deterministic tie-break.

Bayes' rule gives
[
q_B=rac{p(1-epsilon)}
{p(1-epsilon)+(1-p)epsilon},
qquad
q_E=rac{pepsilon}
{pepsilon+(1-p)(1-epsilon)}.
]

Solving (q_s>3/10) gives two exact prevalence thresholds:
[
oxed{p_B^*(epsilon)=rac{3epsilon}{7-4epsilon}},
qquad
oxed{p_E^*(epsilon)=rac{3(1-epsilon)}{3+4epsilon}}.
]
For (0leepsilonle1/2), (p_B^*le p_E^*). Thus:
- if (ple p_B^*), retry after neither signal;
- if (p_B^*<ple p_E^*), retry after (B) only;
- if (p>p_E^*), retry after either signal.

At zero-probability signals the conditional posterior is undefined and the signal is never observed; the executable code treats its decision as irrelevant and records no retry.

## 3. Exact expected-cost expression

Let
[
w_s=P(s),qquad i_s=P(I,s).
]
The probability-weighted cost of resolving the remaining fact after signal (s) is
[
min{w_s,	frac3{10}w_s+i_s}.
]
The first term corresponds to abandoning and querying directly; the second corresponds to retrying and paying for a direct query only if the route is impossible.

Consequently the Bayes-optimal noisy-probe policy has expected total cost
[
oxed{
C_{m noisy}(p,epsilon)=
	frac95+
sum_{sin{B,E}}
min{P(s),	frac3{10}P(s)+P(I,s)}.
}
]
The (9/5) term is probe (2/5), prerequisite query (1), and final stages (2/5).

This expression makes the two errors explicit:
- **false abandonment:** (T) occurs but the signal leads to abandon; the learner pays for direct acquisition and misses the cheaper route;
- **wasted continuation:** (I) occurs but the signal leads to retry; the learner pays the retry cost and still must query directly.

## 4. Boundary checks and examples

- At (epsilon=0), the formula reduces to the noiseless calibrated policy (14/5-(7/10)p).
- At (epsilon=1/2), the signal is uninformative: both signals have posterior (q_s=p), so retry after either iff (p>3/10). The total cost is (14/5) for (ple3/10), and (31/10-p) for (p>3/10).
- At (p=1/2,epsilon=1/10), the policy retries only after (B), with expected total cost (5/2), worse than direct acquisition (12/5). The probe is not worth its cost at this prevalence and noise level.
- At (p=9/10,epsilon=1/10), the policy retries after either signal and costs (11/5), better than direct acquisition.

These cases show that a useful learner needs both calibrated beliefs about the environment and a decision rule that accounts for the cost of gathering information. More accurate diagnosis does not automatically justify probing: the diagnostic itself has a cost.

## 5. Reproducibility

Run:
```bash
python research/scripts/epistemic_inquiry_noisy_feedback.py
```

The script uses exact `Fraction` arithmetic and checks:
- the posterior retry decisions against both analytic prevalence thresholds;
- the perfect-feedback limit;
- the uninformative-feedback limit;
- examples exhibiting false-abandonment/wasted-retry tradeoffs.

The script was executed successfully in a local Python environment; all assertions passed.

## 6. Research implication

Dead-end recognition is not a binary faculty of “knowing when to stop.” It is a sequential inference-and-control problem:
1. infer what kind of failure occurred;
2. estimate whether another attempt can succeed;
3. compare the expected benefit with the cost of retrying and the cost of abandoning;
4. update the method from later outcomes.

This gives a concrete subproblem for the broader theory of learning how to learn. The next extension is to let the learner's own search policy affect which route types it encounters. Then the observed route prevalence may be selection-biased, and naive Bayesian updating of (p) may no longer be calibrated to the policy's counterfactual alternatives.
