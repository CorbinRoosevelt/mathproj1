# Apparent M-172 balanced-prime gap — false-positive audit

**Date:** 2026-12-11  
**Type:** main-branch scan / duplicate-result audit.  
**Status:** the mathematical pattern is real, but it was already explicitly accounted for in the main branch. This audit records the false positive in the claim that it was unaccounted for. No new theorem or obstruction is asserted.

## 1. The apparent gap

A scan of the early physical-support results (M-75, M-83, M-107) against M-139/M-142/M-167/M-172 suggests a possible omission: M-172 states
\[
v_p(\Pi_{18})=6\max(r,s)+\min(r,s)
\]
for two-coordinate physical atoms only when \(p\mid N_{\rm odd}\). Balanced ordinary-atom primes with endpoint valuations \((c,c)\) lie outside \(N_{\rm odd}\). M-153/M-171 show that such a prime may also divide its normalized face hypotenuse.

The natural question was:

> Does the eighteen-triangle valuation at a balanced prime equal \(7c\), or is there a correction when the prime also divides the corresponding normalized face hypotenuse?

## 2. Answer already present in the repository

This is **not an unaccounted-for pattern**. The existing file
[CROSS_GCD_ENERGY_EIGHTEEN_NETWORK_SQUARECLASS_CROSSWALK_2026-12-11.md](CROSS_GCD_ENERGY_EIGHTEEN_NETWORK_SQUARECLASS_CROSSWALK_2026-12-11.md)
already contains the exact answer in §4, equations (4)–(6), and the README already indexes it.

For \(p\mid v,x_E\), let
\[
c=v_p(v)=v_p(A)=v_p(B)>0,\qquad \alpha=v_p(x_E)>0.
\]
M-171's area vector is
\[
(0,c,c,c,c,c+\alpha,0,0,2c),
\]
so the nine-area product has valuation \(7c+\alpha\). Exactly three hypotenuses \(F_C,h_A,h_B\) have valuation \(\alpha\), so the nine-hypotenuse product has valuation \(3\alpha\). Consequently
\[
\boxed{v_p(\Pi_{18})=7c+4\alpha.}
\]
If \(\alpha=0\), the value is \(7c\). The same result holds cyclically for \((u,x_F)\) and \((e,x_G)\).

Thus the unchanged extension \(7c\) is a false positive when \(\alpha>0\), but the corrected formula is already established and cross-referenced by the existing 81-entry/eighteen-network squareclass crosswalk. The present audit adds no independent mathematical result.

## 3. Why the existing result is sound and scoped correctly

The correction follows directly by summing the M-171 area and hypotenuse valuation vectors. It does not contradict M-172: the balanced prime has valuation \(2c\) in the physical product \(ABCD\), so it is not in \(N_{\rm odd}\), the domain on which M-172 states its prime-local formula.

The M-171 correction to the 81-entry cross-gcd energy is a different exponent,
\[
12\min(c,\alpha)+3\min(2c,\alpha).
\]
It must not be confused with the \(4\alpha\) correction to the eighteen-object product.

M-153's explicit Euler brick realizes \(c=\alpha=1\), and M-154 shows local compatibility with the two square conditions. Neither establishes global occurrence in a perfect cuboid. No E1 or nonexistence conclusion follows.

## 4. Literature check

A fresh targeted search for the exact normalized nine-area/nine-hypotenuse aggregate and balanced-overlap correction found no matching statement in the returned sources. The relevant literature remains adjacent rather than identical:

- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), treats divisibility and prime restrictions on the seven physical lengths, not this eighteen-object aggregate: https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (2026), studies master-tuple norms and prime blockers, not this cross-network area/hypotenuse valuation: https://arxiv.org/abs/2605.00573
- Leech, *A Remark on Rational Cuboids* (1981), develops rational-cuboid and common-Pythagorean structure, not this exact aggregate: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/26C1C29173FCB3E94C343C4ED8669FB3/S0008439500063608a.pdf/div-class-title-a-remark-on-rational-cuboids-div.pdf

This search is targeted and is not an exhaustive priority review. More importantly, it does not create a novelty claim: the repository already records the result and its earlier targeted literature boundary in the crosswalk cited above.

## 5. Finding

- **Mathematical pattern:** real; the balanced-prime valuation is \(7c+4\alpha\).
- **Claim of omission:** false positive; the existing crosswalk already states and proves it.
- **New theorem:** none.
- **Repository action:** this audit is an explicit duplicate-detection record so future scans do not re-open the same question.
