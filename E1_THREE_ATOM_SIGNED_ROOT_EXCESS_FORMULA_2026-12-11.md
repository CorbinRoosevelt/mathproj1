# E1 three-atom signed root-excess formula

**Date:** 2026-12-11  
**Status:** exact primewise synthesis of M-141 and M-147. This closes the earlier \(q_A\) valuation-accounting gap, but is a necessary-condition identity, not an E1 obstruction or a proof of perfect-cuboid nonexistence.

## 1. Setup

Assume the hypothetical primitive perfect-cuboid / E1-square setting. Retain
\[
Q=q_Aq_Bq_C,\qquad T=D/Q,\qquad
R=W_1W_2+V_1V_2,\quad L=W_1W_2-V_1V_2,
\]
\[
R/(q_Bq_C)=r_+^2,\qquad
L/(q_Bq_C)=r_-^2,\qquad \gcd(r_+,r_-)=1.
\]
The master gcd is \(g=\gcd(U_1,U_2)\), with
\[
g=d_{++}d_{--}d_{+-}d_{-+},\qquad
r_+r_-=gq_AT.
\tag{1}
\]
The physical atoms \(q_A,q_B,q_C\) are pairwise coprime.

For each \(X\in\{A,B,C\}\), let \(p\mid q_X\), \(x=v_p(q_X)\), \(d=v_p(D)\), and \(t=v_p(T)=d-x\). (The other two physical atoms are p-units.)

Define the root containing p by \(r_{\epsilon(p)}\); the other root is p-adically a unit. Its *root excess beyond the physical atom* is
\[
\mathcal E_X(p):=v_p(r_{\epsilon(p)})-v_p(\gcd(q_X,r_{\epsilon(p)})).
\]
This definition remains meaningful when the root contains less than the full atom exponent.

## 2. Theorem: exact three-atom formula

For every odd prime p dividing one of the three physical atoms:

### A-atom
If \(p\mid q_A\), then \(p\) divides exactly one of \(d_{++},d_{+-},d_{-+}\); it does not divide \(d_{--}\). Let \(d_p\) be that unique signed channel and put
\[
\gamma_p=v_p(g)=v_p(d_p).
\]
M-147 gives the side assignment:
- \(p\mid d_{++}\) places the full \(q_A\)-part on \(r_-\);
- \(p\mid d_{+-}d_{-+}\) places it on \(r_+\).

Moreover, the exact excess is
\[
\boxed{\mathcal E_A(p)=\gamma_p+t
=v_p(g)+v_p(T).}
\tag{2}
\]
Equivalently,
\[
\boxed{v_p(r_{\epsilon(p)})=
v_p(g)+x+v_p(T)=v_p(g)+d.}
\tag{3}
\]

### B- and C-atoms
If \(p\mid q_X\) for \(X=B\) or \(C\), then \(p\nmid g\), and M-141 gives
\[
v_p(r_{\epsilon(p)})=v_p(T)=t,
\qquad
v_p(\gcd(q_X,r_{\epsilon(p)}))=\min(x,t).
\]
Consequently
\[
\boxed{\mathcal E_X(p)=\max(t-x,0)
=\max(d-2x,0)
=v_p(T/\gcd(q_X,T)).}
\tag{4}
\]
The local side is the M-54 residual selector side: in the equal-valuation cancellation convention, \(\lambda_p=+1\) selects \(r_-\) (the L-side), and \(\lambda_p=-1\) selects \(r_+\) (the R-side).

Thus (2) and (4) are the exact three-atom root-excess law. The A-atom excess has two separately visible sources—master-gcd content \(v_p(g)\) and residual-body content \(v_p(T)\)—whereas the B/C excess is precisely the part of T left after overlap with the physical atom is removed.

## 3. Proof

Fix \(p\mid q_A\). The signed-channel factorization of g and the q_A trident show that p lies in exactly one of the four signed channels; the perfect-cuboid product-only gcd exclusion rules out \(d_{--}\). Therefore the unique channel valuation is the full \(v_p(g)=\gamma_p\). M-147's Gaussian gcd square-divisibility argument assigns the entire p-primary q_A component to the root prescribed above. In particular \(v_p(\gcd(q_A,r_{\epsilon}))=x\).

Since \(p\nmid q_Bq_C\), equation (1) gives
\[
v_p(r_+r_-)=v_p(g)+v_p(q_A)+v_p(T)
=\gamma_p+x+t.
\]
The roots are coprime, so the entire exponent lies on the selected root. Subtracting the gcd exponent x proves (2) and (3).

Now fix \(p\mid q_B\) or \(q_C\). Pairwise coprimality of the physical atoms and the master gcd gives \(p\nmid g\). Also p divides exactly one of \(q_B,q_C\), so (1) gives
\[
v_p(r_+r_-)=v_p(T)=d-x.
\]
Coprimality of \(r_+,r_-\) puts this full exponent on exactly one root. Its gcd with \(q_X\) has exponent \(\min(x,t)\), hence the excess is
\[
t-\min(x,t)=\max(t-x,0)=\max(d-2x,0).
\]
Finally \(v_p(T/\gcd(q_X,T))=t-\min(x,t)\), proving (4). The side selector is the normalized Brahmagupta cancellation rule already established in M-54. \(\square\)

## 4. What was closed—and what was not

The previous q_A crosswalk correctly observed that M-147 determines *which* root receives q_A but appeared to leave the \(g\)-contribution unseparated. The signed channel resolves this: because the four d-channels are pairwise coprime and multiply to g, the unique channel containing p carries the full p-adic valuation of g. The total root valuation then splits exactly as
\[
\underbrace{v_p(g)}_{\text{master-gcd contribution}}
+
\underbrace{x}_{\text{physical }q_A\text{ atom}}
+
\underbrace{v_p(T)}_{\text{residual-body contribution}}.
\]
After subtracting the physical atom, the q_A root excess is \(v_p(g)+v_p(T)\), not merely \(v_p(T/\gcd(q_A,T))\). This distinction matters when \(p\) also divides T: the overlap quotient \(T/\gcd(q_A,T)\) discards the part of T absorbed by q_A, while the E1 root still contains it in addition to the full master-gcd factor.

This closes the valuation-accounting gap and gives one formula for all three physical atoms. It does **not** force any of these excesses to vanish, be even, or have incompatible signs. The signed channel selects a root but does not contradict the simultaneous square conditions. E1 and perfect-cuboid nonexistence remain open.

## 5. Literature / novelty boundary

A targeted search for the exact combination of signed master-gcd channels, \(q_A\)-root placement, and the three-atom root-excess formula did not locate a matching published statement. The closest inspected sources are Peschmann's master-tuple / Brahmagupta-factorization work and the E1 blocker paper; they supply the underlying Gaussian gcd and E1 square framework, not this explicit M-141/M-147 composition. This is a candidate-new synthesis relative to the inspected sources, not an absolute priority claim or exhaustive literature review.

Relevant primary references:
- Peschmann, *A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers*, arXiv:2604.28072.
- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573.
- Repository dependencies: M-141, M-147, M-41, M-44, and M-54.
