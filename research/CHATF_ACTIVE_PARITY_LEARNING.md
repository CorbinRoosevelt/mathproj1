# ChatF: active parity learning, memorization, and model misspecification

**Purpose:** exact boundary test for active information acquisition versus passive sampling, memorization versus structural generalization, and inductive-bias failure.  
**Status:** all finite cases reproduced.

## Reproducible artifact

- Script: scripts/chatf_active_parity_learning.py
- Commit: d0bdb4e55328753eff79ae73ebf7e98bdf85f2d4
- Git blob SHA: b795e257d6d68479091d146f5c104c33adbf2fee
- Runtime: Python 3.13.5, standard library only.
- The exact fetched source bytes were Git-blob-hashed, matched, and executed in a fresh namespace with exit code 0.

## 1. Hidden task family and acquisition

The input domain is \(X=\{0,1\}^2\). The hidden target is a parity function indexed by a uniformly distributed parameter \(w=(w_1,w_2)\in\{0,1\}^2\):
\[
f_w(x_1,x_2)=w_1x_1\oplus w_2x_2.
\]
The four possible weights are \((0,0),(0,1),(1,0),(1,1)\).

A query at the basis point \(e_1=(1,0)\) returns \(w_1\), and a query at \(e_2=(0,1)\) returns \(w_2\). An active query design asks both basis points exactly once. It identifies w and therefore predicts every input in X correctly:
\[
\operatorname{Acc}_{\rm active}=1.
\]

For comparison, a passive design chooses each of two query points uniformly and independently from \(\{e_1,e_2\}\), with replacement:
- With probability 1/2 the queries are distinct and identify both parameters, giving accuracy 1.
- With probability 1/2 the same basis point is queried twice, leaving the other parameter unknown. Under the uniform posterior and zero-one loss, the Bayes predictor is correct on the two inputs where the unknown coordinate is zero and has accuracy 1/2 on the other two. Its domain-average accuracy is 3/4.

Thus:
\[
\operatorname{Acc}_{\rm passive}
=\frac12(1)+\frac12\left(\frac34\right)
=\frac78.
\]
The active query schedule improves accuracy by 1/8 on this declared parity family and query budget.

## 2. Memorization versus structural generalization

After the two basis queries, a pure memorizer caches the labels at e1 and e2 and predicts 0 on unqueried inputs. It is correct at e1,e2. It is also correct at 00 because every parity function has value 0 there. At 11, the true label is \(w_1\oplus w_2\), which is 1 for two of the four equally likely w values. Therefore:
\[
\operatorname{Acc}_{\rm memorizer}=\frac{3+1/2}{4}=\frac78.
\]

A learner that represents and identifies the parity rule uses the two queried coefficients to predict the unqueried point 11 as well. Under the correct hypothesis family:
\[
\operatorname{Acc}_{\rm structural}=1.
\]
This is a finite illustration of how a structural inductive bias can extrapolate beyond the literal observations.

## 3. Adversarial misspecification

Now change the true task family by adding an interaction term:
\[
g_w(x_1,x_2)
=w_1x_1\oplus w_2x_2\oplus(x_1x_2).
\]
The two basis queries still return w1 and w2, because \(x_1x_2=0\) at both e1 and e2. The parity learner therefore infers the same w and predicts at 11:
\[
\widehat g_w(1,1)=w_1\oplus w_2,
\]
while the true target is \(w_1\oplus w_2\oplus1\). It is wrong at 11 for every w and correct at the other three inputs:
\[
\operatorname{Acc}_{\rm structural,misspecified}=\frac34.
\]

The memorizer still caches the two basis labels and defaults to 0 elsewhere. At 00 it is correct; at 11 the interaction target is \(w_1\oplus w_2\oplus1\), which equals 0 for two of the four w values. Thus:
\[
\operatorname{Acc}_{\rm memorizer,misspecified}=\frac78.
\]
Under this misspecified target family, the simple memorizer outperforms the more elegant parity model, 7/8 versus 3/4.

This is not an argument against structural models. It shows that their generalization advantage is conditional on the model class containing the target structure. Querying the same basis points cannot detect the added interaction term; an additional query at 11 would be needed.

## 4. Exact output

The exact fetched script blob b795e257d6d68479091d146f5c104c33adbf2fee was verified and executed in a fresh Python 3.13.5 namespace, exit code 0:

~~~text
HYPOTHESES: ((0, 0), (0, 1), (1, 0), (1, 1))
INPUT_DOMAIN: ((0, 0), (0, 1), (1, 0), (1, 1))
ACTIVE_BASIS_QUERY_ACCURACY: 1
PASSIVE_RANDOM_BASIS_QUERY_ACCURACY: 7/8
MEMORIZER_ON_CORRECT_PARITY_FAMILY: 7/8
STRUCTURAL_LEARNER_ON_CORRECT_PARITY_FAMILY: 1
STRUCTURAL_LEARNER_ON_INTERACTION_MISSPECIFICATION: 3/4
MEMORIZER_ON_INTERACTION_MISSPECIFICATION: 7/8
ALL FINITE PARITY-LEARNING TESTS PASS
~~~

## 5. What it establishes and does not

**Established in this exact model:**
- a chosen query design can be more informative than random repeated sampling;
- a correct inductive structure can generalize beyond cached labels;
- the same structural model can lose to a memorizer when the target family violates its assumptions.

**Not established:** a general active-learning advantage; that parity is the right representation for real tasks; that memorization is generally robust; or that two queries are optimal under a cost-sensitive acquisition budget. The passive baseline is deliberately restricted to two random basis queries, and the structural learner knows the parity family in advance.

**Decision:** GO on explicit task-family toy models; NARROW any active-query or structural-generalization claim to its query budget and model assumptions. A useful next check is to add the interaction query at 11 and quantify how a learner should spend a third query to test its own inductive bias.
