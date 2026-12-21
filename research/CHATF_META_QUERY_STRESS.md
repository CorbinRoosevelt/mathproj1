# ChatF: cost and distribution-shift stress tests for Bayesian meta-query learning

**Parent model:** scripts/chatf_meta_query_policy.py  
**Status:** exact finite stress tests reproduced.

## Reproducible artifact

- Script: scripts/chatf_meta_query_stress.py
- Commit: 7f6f0145bf6b70bc5114caa264335f31e4454874
- Git blob SHA: 6c005d8f97fb2aba1a2204d350a7cc465dcca25f
- Runtime: Python 3.13.5, standard library only.
- Exact fetched bytes were locally blob-hashed, matched the Git SHA, and were executed in a fresh namespace with exit code 0. Every computation uses Fraction.

## 1. Calibration-cost threshold

The stationary model in CHATF_BAYESIAN_META_QUERY_POLICY.md gives expected held-out accuracy:
\[
A_{\rm adaptive}=\frac{327}{400},\qquad
A_{\rm fixed\,B}=\frac34.
\]
Its benefit before accounting for calibration cost is:
\[
\Delta=\frac{327}{400}-\frac34=\frac{27}{400}.
\]

The adaptive policy uses two calibration queries. If each has cost c measured in the same accuracy-equivalent utility units, the net advantage is
\[
\Delta_{\rm net}=\frac{27}{400}-2c.
\]
The exact break-even point is therefore
\[
c_*=\frac{27}{800}.
\]
For the explicit test cost \(c=1/20\), the net advantage is:
\[
\frac{27}{400}-\frac{2}{20}=-\frac{13}{400}.
\]
Thus a policy that improves held-out accuracy can still be worse after accounting for the resource cost of learning which query policy to use.

This cost conversion is a declared toy utility, not a universal way to price observations.

## 2. Regime shift after calibration

Now suppose the calibration period is under H_A, so A is 9/10 accurate and B is 3/5. The learner probes A twice and updates exactly as before. In the calibration environment:
- two successes occur with probability \(81/100\), and the policy chooses A;
- zero or one success occurs with total probability \(19/100\), and the policy chooses B.

Suppose the held-out environment then shifts to H_B, where A is only 3/5 accurate and B is 9/10. The adaptive policy's expected held-out accuracy becomes:
\[
\frac{81}{100}\frac35+\frac{19}{100}\frac9{10}
=\frac{657}{1000}.
\]
A fixed-B policy in the shifted environment achieves \(9/10\). The adaptive policy is now worse by:
\[
\frac{657}{1000}-\frac9{10}=-\frac{243}{1000}.
\]

This is an exact counterexample to carrying a learned query policy into a nonstationary environment without monitoring for regime change. The policy update was rational under the stationary calibration model, but the model ceased to describe the held-out environment.

## 3. Exact output

The fetched source blob 6c005d8f97fb2aba1a2204d350a7cc465dcca25f was verified and executed in a fresh Python 3.13.5 namespace, exit code 0:

~~~text
STATIONARY_GAIN_BEFORE_COST: 27/400
BREAK_EVEN_COST_PER_CALIBRATION: 27/800
NET_ADVANTAGE_AT_COST_1_20: -13/400
SHIFTED_ADAPTIVE_HELDOUT_ACCURACY: 657/1000
SHIFTED_FIXED_B_HELDOUT_ACCURACY: 9/10
SHIFTED_ADAPTIVE_GAP: -243/1000
ALL META-QUERY STRESS TESTS PASS
~~~

## 4. Interpretation and boundaries

The stress tests expose two assumptions that materially affect recursive policy improvement:
1. Calibration information is not free; costs can reverse a small expected gain.
2. The environment must remain sufficiently stable; a policy learned under one channel configuration can perform worse after a shift.

They do not establish an optimal recalibration schedule, a general change-point detector, or a universal meta-learning bound. They use the two-hypothesis channel model and an explicitly specified utility.

**Decision:** GO on finite stress-testing of policy updates; NARROW any positive claim to a declared cost and stationarity assumption. A next useful model would let the learner choose whether to spend a query on recalibration or exploitation, with a finite horizon and exact dynamic programming.
