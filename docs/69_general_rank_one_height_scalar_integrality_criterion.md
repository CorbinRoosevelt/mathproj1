# 69. Uniform p-integrality inputs across all eight rank-one height/Kummer fibers

Date: 2026-12-12

## Scope and correction

This note records a reusable local/global integrality criterion and the exact arithmetic checks for all eight rank-one rows in Cipollini's Table (14).

**Correction to the earlier version:** the checks prove that the p-adic elliptic logarithms and the standard global p-adic heights lie in \(p\mathbb Z_p\). They do **not** prove a lower bound for
\[
\alpha_p(G)=h_p(G)/\log_p(G)^2,
\]
because the valuation of \(\log_p(G)\) may be arbitrarily deeper than 1 absent a separate upper bound. Therefore the previous claim \(v_p(\alpha_p)\ge-1\), and the claimed automatic closure of the \(-4\) scalar budget, are withdrawn. The exact scalar valuations remain unresolved.

## 1. Valid integrality criterion

Let \(E/\mathbb Q\) have good ordinary reduction at an odd prime \(p\), with
\[
p\nmid\#E(\mathbb F_p).
\]
Assume that at every bad prime \(q\ne p\), the denominator of the rational component correction in the global p-adic height is a p-adic unit (it suffices that p not divide the rational component-group exponent). Then, under the standard global height normalization,
\[
\log_p(E(\mathbb Q))\subset p\mathbb Z_p,
\qquad
h_p(E(\mathbb Q))\subset p\mathbb Z_p.
\tag{1}
\]

For the logarithm, multiply a point by the order \(m\) of its reduction. This order divides \(\#E(\mathbb F_p)\), hence is a p-adic unit. The multiple lies in the formal group, and its formal logarithm has coefficients \(a_n/n\), \(a_n\in\mathbb Z_p\), so it lies in \(p\mathbb Z_p\).

For the local height at p, Bianchi's residue-disk sigma/division-polynomial identity expresses it as the logarithm of a cancelled p-adic unit on every nonzero residue disk; on the disk of \(O\), the formal sigma expression gives the same p-integrality using \(\log_p(p)=0\). At every bad prime \(q\ne p\), the local correction is p-integral by the component-group denominator hypothesis, while \(\log_p(q)\in p\mathbb Z_p\). Summing the local contributions gives (1).

**What (1) does not imply:** it supplies lower bounds on both valuations, not an upper bound on \(v_p(\log_p(G))\). Hence it does not bound \(v_p(h_p(G)/\log_p(G)^2)\) from below.

## 2. Exact verification for the eight rank-one rows

The eight quotient pairs and sieve-prime lists are those of Table (14). We checked all 38 curve/prime combinations by direct finite-field point counts and exact discriminant arithmetic.

Each entry below is \(\#E(\mathbb F_p)/a_p\), where \(a_p=p+1-\#E(\mathbb F_p)\). Every entry has \(p\nmid\#E(\mathbb F_p)\) and \(a_p\not\equiv0\pmod p\), so the reduction is good ordinary and the reduction-point order is prime to p.

| Fiber | p | Quotient data: \(E:\#E/a_p\) |
|---|---:|---|
| (38,29) | 11 | UV: 8/4; UW: 16/−4 |
| (38,29) | 13 | UV: 16/−2; UW: 16/−2 |
| (41,18) | 11 | UW: 8/4; VW: 16/−4 |
| (41,18) | 13 | UW: 16/−2; VW: 16/−2 |
| (64,49) | 11 | UV: 8/4; VW: 8/4 |
| (64,55) | 13 | UV: 16/−2; A: 16/−2 |
| (64,55) | 19 | UV: 16/4; A: 24/−4 |
| (73,64) | 11 | UV: 8/4; A: 16/−4 |
| (73,64) | 17 | UV: 24/−6; A: 24/−6 |
| (73,64) | 19 | UV: 24/−4; A: 16/4 |
| (73,64) | 37 | UV: 48/−10; A: 48/−10 |
| (73,64) | 41 | UV: 40/2; A: 40/2 |
| (73,64) | 43 | UV: 40/4; A: 48/−4 |
| (74,3) | 13 | UV: 16/−2; VW: 16/−2 |
| (92,13) | 11 | UW: 8/4; VW: 16/−4 |
| (92,13) | 17 | UW: 16/2; VW: 16/2 |
| (92,13) | 19 | UW: 24/−4; VW: 16/4 |
| (100,59) | 11 | UW: 16/−4; VW: 8/4 |
| (100,59) | 19 | UW: 16/4; VW: 24/−4 |

The 19 source-curve/fiber-prime combinations also satisfy
\[
p\nmid UVW,\qquad U^2,V^2,W^2\text{ pairwise distinct modulo }p.
\]
Thus the genus-five source curves have good reduction at all these primes.

## 3. Component-correction denominator check

For \(E_{AB}:y^2=x(x+A^2)(x+B^2)\), the discriminant is
\[
\Delta=16A^4B^4(A^2-B^2)^2.
\]
At odd bad primes the multiplicative indices are
\[
4v_q(A),\quad 4v_q(B),\quad 2v_q(A^2-B^2).
\]
For the two \(E_A\) rows, the odd bad primes divide only one of the three pairwise root differences; their multiplicative indices are twice the valuations of those differences.

Across all eight rows and all quotient curves, the odd-prime indices are only
\[
\{2,4,8\}.
\]
No sieve prime divides one of these indices.

At 2, the direct invariant calculations for every quotient give
\[
v_2(c_4)=4,\qquad v_2(\Delta)\in\{12,16,32\}.
\]
If \(v_2(j)\ge0\), reduction is potentially good and the geometric component group has order at most 4. If \(v_2(j)<0\), reduction is potentially multiplicative. The possible positive minimal discriminant valuations are:
- raw valuation 16: \(16,4\);
- raw valuation 32: \(32,20,8\).

If reduction is actually multiplicative, its component-group order divides the corresponding minimal discriminant valuation; if it is additive potentially multiplicative (type \(I_n^*\)), its component group is 2-primary of order at most 4. None of these values is divisible by a sieve prime \(11,13,17,19,37,41,43\).

Consequently the component-correction denominators are p-adic units in all 38 curve/prime applications. This verifies the bad-prime hypothesis in (1).

## 4. What remains for the scalar

The scalar valuation is
\[
v_p(\alpha_p(G))
=v_p(h_p(G))-2v_p(\log_p(G)).
\]
The arithmetic above establishes \(v_p(h_p(G))\ge1\) and \(v_p(\log_p(G))\ge1\), but it does not bound the second valuation above. A rational non-torsion point can have a logarithm unusually close to zero p-adically. Rank one does not prevent that.

The point-independence result in [doc 67](67_integral_sigma_unit_and_scalar_invariance.md) still helps: on a rank-one curve, any rational non-torsion point gives the same ratio \(\alpha_p\). But one must know or bound its logarithm valuation. The four values for (38,29), and the corresponding values for the other seven rows, remain unresolved.

## 5. Reproducibility

- [scripts/check_rank1_height_scalar_integrality.py](../scripts/check_rank1_height_scalar_integrality.py) checks all 38 point-count, ordinarity/good-reduction, odd-component-index, and 2-adic-index assertions using exact integer arithmetic.
- The script also checks good reduction of the genus-five source model at all 19 fiber/prime pairs.
- The script does not evaluate p-adic heights or elliptic logarithms and therefore does not certify any \(\alpha_p\) valuation.
