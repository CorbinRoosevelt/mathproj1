# Balanced-overlap correction: exact squareclass parity audit

**Date:** 2026-12-11  
**Type:** cross-theorem audit / local obstruction check; no new M-number.  
**Status:** the correction factor in M-171 can be nonsquare at a balanced prime. The local Master/space-diagonal square conditions do not force it to be square. Whether the global perfect-cuboid equations force the total correction factor to be square remains open.

## 1. Pattern and question

The main-branch scan connects four results that were developed for different purposes:

- M-153 identifies a balanced ordinary-edge prime: a prime dividing an ordinary physical atom and its corresponding normalized face hypotenuse.
- M-154 proves that the Master and space-diagonal square radicands are both automatically soluble over the relevant odd \(\mathbb Z_p\), with an exact signed-root congruence.
- M-164 records the same prime's valuation \(u=v_p(U_2)>0\) on the ordinary atom and \(w=v_p(W_1)>0\) on the normalized face hypotenuse, with \(p\nmid N_{\rm odd}\).
- M-171 repairs the earlier 81-entry area–hypotenuse gcd product by a correction factor \(\mathcal B\), whose local exponent at this prime is
  \[
  b_p=12\min(u,w)+3\min(2u,w).
  \]

This suggests the question:

> **Question.** Does the simultaneous Master-square and space-diagonal-square condition force the M-171 balanced-overlap correction factor \(\mathcal B\) to be a square, making its squareclass contribution disappear?

**Answer:** not by any one-prime local argument. The exact parity criterion below shows when a balanced prime contributes nontrivially, and M-154 shows that the simultaneous square conditions are locally transparent at that prime. An actual Euler brick / Master-Hit realizes an odd correction exponent, although it is not a perfect cuboid. The global perfect-cuboid question remains unresolved.

## 2. Exact parity of the M-171 correction

For a balanced prime \(p\mid v,x_E\), put
\[
u=v_p(v)>0,\qquad w=v_p(x_E)>0.
\]
The cyclic cases \(p\mid u,x_F\) and \(p\mid e,x_G\) are identical. M-171 gives
\[
v_p(\mathcal B)=12\min(u,w)+3\min(2u,w).
\]
The first summand is even, and multiplication by 3 does not change parity. Hence
\[
\boxed{v_p(\mathcal B)\equiv\min(2u,w)\pmod2.}
\]
Equivalently,
\[
\boxed{p\text{ contributes to }\operatorname{sf}(\mathcal B)
\iff w<2u\text{ and }w\text{ is odd}.}
\]
In the complementary range \(w\ge2u\), the correction exponent is even. This is a precise threshold: the balanced prime is not automatically harmless, but only the shallow side \(w<2u\) can contribute an odd exponent.

The base \(Z^3\) in M-171's full cross-gcd product is separate from this correction. The formula above concerns only the additional factor \(\mathcal B\), not the total local cross-energy valuation.

## 3. The odd case occurs on a genuine Euler brick

M-153 supplies the primitive Euler brick
\[
(A,B,C)=(85,720,132),\qquad (E,F,G)=(725,157,732).
\]
At \(p=5\),
\[
v_5(v)=1,\qquad v_5(x_E)=1,
\]
so \(u=w=1\). The correction exponent prescribed by the M-171 local formula is
\[
12\min(1,1)+3\min(2,1)=15,
\]
which is odd. The total local 81-gcd energy exponent is \(15+3w=18\), with the extra \(3w\) supplied by the baseline \(Z^3\) term.

This is a real Euler brick and a Master-Hit, but its space-diagonal square condition fails: M-153 records
\[
D^2=543049,
\]
which lies strictly between \(736^2\) and \(737^2\). Thus it is **not** a counterexample to M-171, whose scope is a hypothetical perfect cuboid. It does show that the correction factor is not forced to be a square by the Euler-brick/master-hit equations alone.

## 4. Why the second square condition does not fix the prime locally

M-154 considers an odd prime
\[
p\mid U_2W_1,\qquad p\nmid U_1V_1V_2,
\]
and writes
\[
u=v_p(U_2)>0,\qquad w=v_p(W_1)>0.
\]
With \(X=U_1V_2\), \(Y=V_1U_2\), and \(Z_0=W_1U_2\), the two relevant radicands are
\[
X^2+Y^2,\qquad X^2+Z_0^2.
\]
Both are squares in \(\mathbb Z_p\) automatically by Hensel lifting at the unit square \(X^2\). If their global integer roots exist, M-154 gives the exact signed valuations
\[
v_p(t-\epsilon X)=2u,\qquad
v_p(s-\delta X)=2(u+w),\qquad
v_p(s-\epsilon\delta t)=2u.
\]
These congruences couple the two roots, but do not force \(w\) to be even or \(w\ge2u\). In particular, they do not eliminate the \(u=w=1\) parity profile at a single prime.

M-164 further shows that this prime is invisible to \(N_{\rm odd}\), while it appears in one ordinary atom and one normalized face hypotenuse. It also routes the full \(p^u\) into exactly one secondary Euclid factor \(r'-s'\) or \(r'+s'\), according to the M-154 sign. That routing is useful structure, but it is not an exclusion.

## 5. Literature check

The targeted search asked whether the perfect-cuboid literature proves that a prime shared by an ordinary edge gcd and its normalized face hypotenuse must have even \(w=v_p(x_E)\), or must satisfy \(w\ge2u\), under the simultaneous Master and space-diagonal square conditions.

No such theorem was located in the inspected sources:

- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks* (2026), studies the master-tuple square norm and reports the exponent-one blocker phenomenon on 151,575 fully factored Master-Hits. The inspected abstract and source material do not state the balanced-overlap parity restriction above. https://arxiv.org/abs/2605.00573
- Korec, *Lower bounds for perfect rational cuboids* (1992), develops body-diagonal prime restrictions and lower bounds, but the inspected results do not address this normalized ordinary-edge/face-hypotenuse overlap. https://dml.cz/handle/10338.dmlcz/132903
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), gives a Gaussian-integer parametrization, not this correction-factor valuation condition. https://www.fq.math.ca/Scanned/32-3/colman.pdf
- The AMRAL 2026 body-diagonal factorization programme studies prime support and conjugate Gaussian states for body-diagonal factorizations; the inspected summary does not give this balanced ordinary-atom threshold. https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

The search was targeted, not exhaustive. No absolute priority claim is made.

## 6. Conclusion and proof boundary

The apparent pattern is **real locally but not a global square theorem**:

1. M-171's correction exponent has the exact parity \(\min(2u,w)\).
2. The odd case occurs on an actual primitive Euler brick / Master-Hit (M-153).
3. M-154 proves that the two square conditions are locally soluble at the balanced prime and do not force the correction parity to vanish.
4. No literature answer was found for the stronger global perfect-cuboid question.

Therefore \(\mathcal B\) must not be silently dropped from M-171's universal formula or assumed square. Conversely, the Euler-brick example is not a perfect cuboid, and local solubility is not global existence. Whether the full global square conditions force the product of all balanced-prime corrections to have trivial squareclass remains open. A proof would need a genuinely global coupling—likely across the master-hit blocker, the secondary Euclid sign channel, and the remaining space-diagonal square root—not another one-prime congruence.

**Cross-links:** M-153, M-154, M-164, M-171; M153_BALANCED_ORDINARY_EDGE_Z_SUPPORT_AUDIT_2026-12-11.md, BALANCED_ORDINARY_EDGE_SIMULTANEOUS_SQUARE_LOCAL_COMPATIBILITY_THEOREM_2026-12-11.md, BALANCED_PRIME_SECONDARY_EUCLID_SIGN_TRANSFER_THEOREM_2026-12-11.md.
