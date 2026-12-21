# ChatF: exact calibration value over the full regime-persistence range

**Parent model:** two-stage calibrate-or-exploit Bellman decision  
**Status:** exact symbolic curve and rational grid reproduced.

## Reproducible artifact

- Script: scripts/chatf_calibration_value_curve.py
- Commit: 7162ed9249635a3e62a821b39ff7b598478e6b84
- Git blob SHA: 0f6c50df4e7828f718428d1116e8afd244a1e01c
- Runtime: Python 3.13.5, standard library only.
- Exact fetched bytes were locally Git-blob-hashed, matched the repository SHA, and executed in a fresh namespace with exit code 0.

## 1. Model

This continues the two-channel model:
- Under H_A, query A accuracy is 9/10 and B accuracy 3/5.
- Under H_B, query A accuracy is 3/5 and B accuracy 9/10.
- Initial belief is p=P(H_A)=1/2.
- One calibration query uses A and receives labelled correctness feedback.
- The hidden regime then switches H_A <-> H_B with probability rho.
- One final exploitation query is chosen to maximize posterior expected accuracy.
- Calibration cost is c.

The calibration observation has success probability 3/4 and Bayesian posteriors:
\[
p_s=P(H_A\mid success)=3/5,\qquad
p_f=P(H_A\mid failure)=1/5.
\]
After the symmetric regime transition, a belief p becomes
\[
T_\rho(p)=\rho+(1-2\rho)p.
\]
Thus:
\[
p_s'=\frac35-\frac15\rho,\qquad
p_f'=\frac15+\frac35\rho.
\]

## 2. Exact value-of-information curve

For current belief p, exploitation accuracies are:
\[
A(p)=\frac35+\frac3{10}p,\qquad
B(p)=\frac9{10}-\frac3{10}p.
\]
Their difference is \(A(p)-B(p)=\frac35(p-\frac12)\), so A is optimal above one-half and B below one-half.

For \(0\le\rho<1/2\), the success branch remains above one-half and the failure branch below one-half. For \(1/2<\rho\le1\), the ordering reverses: the success branch now favors B and failure favors A. At rho=1/2 both transitioned beliefs are exactly one-half, so the calibration signal tells the learner nothing about the final regime.

A direct substitution into the one-step Bellman value gives the closed form:
\[
V_{\mathrm{future}}(\rho)
=\frac34+\frac9{200}|1-2\rho|.
\]
Immediate exploitation at the symmetric prior is \(3/4\). Therefore the exact gross value of calibration is
\[
\boxed{VOI(\rho)=\frac9{200}|1-2\rho|.}
\]
The learner should calibrate exactly when
\[
c<\frac9{200}|1-2\rho|,
\]
and exploit immediately when the inequality is reversed. At equality, the learner is indifferent.

This result is symmetric around rho=1/2:
- A persistent regime (rho near 0) makes yesterday's evidence useful.
- A regime that almost always flips (rho near 1) also makes evidence useful, but the learner must reverse which channel it selects after each observation.
- A regime that flips with probability 1/2 erases all predictive value of the calibration observation.

## 3. Worked cost and decision region

For calibration cost \(c=1/40\), the break-even condition is:
\[
\frac9{200}|1-2\rho|>\frac1{40}
\iff |1-2\rho|>\frac59.
\]
Therefore:
\[
\text{CALIBRATE if }\rho<\frac29
\quad\text{or}\quad
\rho>\frac79;
\]
\[
\text{EXPLOIT if }\frac29<\rho<\frac79.
\]
At rho=2/9 or 7/9 the two actions tie.

The exact script checks rho values \(0,1/10,\ldots,1\), including:
- rho=0: value of information 9/200, choose A after success and B after failure, calibrate.
- rho=1/5: value 27/1000, calibrate.
- rho=3/10: value 9/500, exploit.
- rho=1/2: value 0, both branches indifferent, exploit.
- rho=7/10: value 9/500, exploit.
- rho=4/5: value 27/1000, calibrate.
- rho=1: value 9/200, choose B after success and A after failure, calibrate.

## 4. Exact output

The exact fetched source blob 0f6c50df4e7828f718428d1116e8afd244a1e01c was verified and executed in a fresh Python 3.13.5 namespace, exit code 0:

~~~text
COST_PER_CALIBRATION: 1/40
RHO | P_AFTER_SUCCESS | P_AFTER_FAILURE | FUTURE_VALUE | VALUE_OF_INFO | ACTIONS | DECISION
0 3/5 1/5 159/200 9/200 A/B CALIBRATE
1/10 29/50 13/50 393/500 9/250 A/B CALIBRATE
1/5 14/25 8/25 777/1000 27/1000 A/B CALIBRATE
3/10 27/50 19/50 96/125 9/500 A/B EXPLOIT
2/5 13/25 11/25 759/1000 9/1000 A/B EXPLOIT
1/2 1/2 1/2 3/4 0 TIE/TIE EXPLOIT
3/5 12/25 14/25 759/1000 9/1000 B/A EXPLOIT
7/10 23/50 31/50 96/125 9/500 B/A EXPLOIT
4/5 11/25 17/25 777/1000 27/1000 B/A CALIBRATE
9/10 21/50 37/50 393/500 9/250 B/A CALIBRATE
1 2/5 4/5 159/200 9/200 B/A CALIBRATE
EXACT_VALUE_FORMULA: 3/4 + (9/200)*abs(1-2*rho)
BREAK_EVEN_CALIBRATION_COST: (9/200)*abs(1-2*rho)
ALL CALIBRATION-CURVE TESTS PASS
~~~

## 5. Interpretation and limitations

This gives a closed-form finite-horizon answer to when calibration is worth the cost in this symmetric two-regime model. It reveals an important distinction between persistence and predictability: a high flip probability does not necessarily make calibration worthless; a *known* high flip probability makes prior evidence useful after reversing its interpretation. Exactly 50% switching destroys that information.

This does not solve general nonstationary learning. The transition probability is known, symmetric, and constant; the horizon is one calibration plus one exploitation step; the channel reliabilities are known under each hidden regime; and the learner does not choose the calibration action adaptively over a longer horizon. Unknown or changing rho, asymmetric transitions, and costly recalibration over many episodes remain open.

**Decision:** GO on exact decision models where the transition structure is explicit; NARROW the formula to this symmetric two-state setting. Do not generalize the absolute-correlation formula to arbitrary regime processes without a separate proof.
