# Local valuation signatures for the remaining all-odd Kummer target

**Date:** 2026-12-09  
**Scope:** the all-odd coefficient pattern in the corrected rank-two Kummer reduction.  
**Status:** exact local necessary conditions; no elimination of the remaining target.

## 1. Setup

Let \(N\) be squarefree and let
\[
N\eta_i^2=t_i(1-t_i^2),\qquad 0<t_i<1,
\]
with
\[
t_1t_2+t_1t_3+t_2t_3=1.
\]
For a prime \(p\mid N\), write \(e_i=v_p(t_i)\). Since \(v_p(N)=1\), the curve equations give
\[
e_i+v_p(1-t_i^2)-1=2v_p(\eta_i).
\tag{1}
\]
Thus:
- if \(e_i>0\), then \(v_p(1-t_i^2)=0\), and \(e_i\) is odd;
- if \(e_i<0\), then \(v_p(1-t_i^2)=2e_i\), and \(3e_i-1\) is even, so \(e_i\) is odd;
- if \(e_i=0\), then \(v_p(1-t_i^2)\) is a positive odd integer.

A valuation argument already established in the all-odd O-branch note shows that exactly two of \(e_1,e_2,e_3\) cannot be nonzero: if, say, \(e_3=0\), the three summands in the compatibility equation have valuations \(e_1+e_2,e_1,e_2\), and in every sign configuration with \(e_1,e_2\ne0\) there is a unique minimum (or all terms have positive valuation). The sum therefore cannot be 1.

## 2. New consequence for the all-odd T-target

In the corrected positive-coordinate Kummer convention, a primitive relation with all three coefficients odd has torsion target either \(O\) or \(T=(N,0)\). The O-target gives
\[
[t_1t_2t_3]=1,
\]
and was excluded in ALL_ODD_KUMMER_O_BRANCH_ELIMINATION_2026-12-09.md.

For target T, the exact Kummer conditions include
\[
[t_1t_2t_3]=[N].
\]
Consequently, for every prime \(p\mid N\),
\[
e_1+e_2+e_3\equiv1\pmod2.
\tag{2}
\]
Every nonzero \(e_i\) is odd by (1), so (2) says that the number of nonzero valuations is odd. Combining this with the exclusion of exactly two nonzero valuations gives the sharp alternative
\[
\boxed{\#\{i:e_i\ne0\}\in\{1,3\}\quad\text{for every }p\mid N.}
\]
In particular, unlike the O-target, the T-target cannot force all three \(t_i\) to be \(p\)-adic units. Every prime dividing N must occur in exactly one or in all three of the t_i-valuations.

## 3. Refined shape of the one-nonzero case

Suppose \(e_1\ne0\) and \(e_2=e_3=0\). Since \(t_2,t_3\) are p-adic units and \(v_p(1-t_j^2)>0\), for odd p they reduce to signs \(\epsilon_2,\epsilon_3\in\{\pm1\}\).

- If \(e_1>0\), the term \(t_2t_3\) is the unique unit-valuation term in the compatibility equation. Hence
  \[
  \epsilon_2\epsilon_3=1,\qquad \epsilon_2=\epsilon_3.
  \]
- If \(e_1<0\), the two terms \(t_1t_2,t_1t_3\) initially have valuation \(e_1\), while \(t_2t_3\) has valuation zero. They must cancel enough that
  \[
  v_p(t_2+t_3)\ge -e_1.
  \]
  In particular \(\epsilon_2+\epsilon_3=0\), so \(\epsilon_2=-\epsilon_3\). If equality holds in the valuation bound, the resulting unit from \(t_1(t_2+t_3)\) must add to the unit \(t_2t_3\) to give 1 modulo \(p\); if the inequality is strict, then \(t_2t_3\equiv1\pmod p\).

These are exact residue restrictions, not contradictions. For p=2, the residue signs coalesce; the compatibility equation instead gives the corresponding valuation condition on \(t_2+t_3\).

## 4. Refined shape of the three-nonzero case

Suppose all \(e_i\ne0\). Each is odd. Sort them as \(e_1\le e_2\le e_3\).

If \(e_1<e_2\), the pair-sum valuation \(e_1+e_2\) is uniquely minimal unless \(e_2=e_3\). Thus a necessary condition is
\[
\boxed{e_1<e_2=e_3,}
\]
or else
\[
\boxed{e_1=e_2=e_3.}
\]
The strict pattern \(e_1<e_2<e_3\) and the pattern \(e_1=e_2<e_3\) are impossible because \(t_1t_2\) would be the unique least-valuation summand.

In the \(e_1<e_2=e_3\) case, write \(t_j=p^{e_j}u_j\) with p-adic units \(u_j\). Then
\[
t_1t_2+t_1t_3=t_1(t_2+t_3),\qquad v_p(t_2t_3)=2e_2.
\]
Put \(a=e_1+v_p(t_2+t_3)\) and \(b=2e_2\). Since \(v_p(t_1(t_2+t_3)+t_2t_3)=0\), the exact alternatives are: (i) \(a=0<b\); (ii) \(a=b=0\) and the two unit residues do not sum to zero; or (iii) \(a=b<0\) and cancellation raises the valuation of their sum to zero. The case \(b<a\) is impossible because then the second summand is the unique least-valuation term; likewise \(a<b\) with \(a<0\) is impossible. In particular, if \(e_2>0\), then \(b>0\) and necessarily \(a=0\). If \(e_2<0\), then \(b<0\) and necessarily \(a=b<0\), with cancellation. If \(e_1+e_2>0\), the original pair products all have positive valuation and the equation is impossible; if \(e_1+e_2=0\), then the first two terms are units and their sum with the positive-valuation third term must be 1 modulo \(p\).

In the equal case \(e_1=e_2=e_3=e\), all three pair products have valuation \(2e\). If \(e>0\), their sum cannot equal 1. Thus \(e<0\), and the unit parts must satisfy
\[
u_1u_2+u_1u_3+u_2u_3=p^{-2e}.
\]
This is a genuine cancellation condition, not an immediate contradiction.

## 5. The prime 2 gives one additional exclusion

If \(2\mid N\), then \(e_i=v_2(t_i)\) obey the same parity conclusions from (1). In the three-nonzero equal-valuation case \(e_1=e_2=e_3=e\), each \(u_i\) is a 2-adic unit, hence odd. If \(e>0\), all three pair products are divisible by 4 and cannot sum to 1. If \(e<0\), then
\[
v_2(u_1u_2+u_1u_3+u_2u_3)=0,
\]
because the sum of three odd numbers is odd. Therefore the left side of the compatibility equation has valuation \(2e<0\), again impossible. So when \(2\mid N\), the equal three-nonzero valuation pattern is excluded:
\[
\boxed{e_1=e_2=e_3\ne0\text{ cannot occur at }p=2.}
\]

This leaves, at p=2, only the one-nonzero pattern or the strict two-level pattern \(e_1<e_2=e_3\).

## 6. What remains

For every p dividing N, the all-odd T-branch now has only:
1. exactly one nonzero e_i, with the residue-sign constraints above for odd p; or
2. all three nonzero with e_1<e_2=e_3, with a cancellation constraint; and at odd p possibly also the equal pattern e_1=e_2=e_3<0.

No case has been eliminated globally. In particular, it would be incorrect to infer that the T-branch is impossible from the parity count: unlike the O-branch, the odd valuation sum permits one or three nonzero entries.

The next meaningful target is to combine these valuation signatures at all primes dividing N with the second Kummer condition for target T,
\[
\prod_{i=1}^3(1-t_i)\in\mathbb Q^{\times2},
\]
and with the exact Euclidean square conditions \(N\eta_i^2=t_i(1-t_i)(1+t_i)\). A proof must rule out the one-nonzero and two-level patterns, not merely restate them.

## Audit note

The one-nonzero residue signs and the three-nonzero pair-sum ordering have been derived directly from the nonarchimedean triangle inequality. The special p=2 equal-pattern exclusion uses only oddness of the three unit parts. No finite prime scan is being substituted for the missing global argument.
