# Cross-era audit: the nine-area content and balanced cross-gcd correction are coprime

**Date:** 2026-12-11  
**Type:** exact cross-theorem valuation identity; early/late M-series synthesis.  
**Status:** hand proof from M-142 and M-171. No new M-number, E1 result, or perfect-cuboid obstruction.

## 1. The question

The early physical-support and area layer and the later area–hypotenuse cross-gcd layer both attach arithmetic to the three ordinary edge atoms
\[
u=\gcd(A,C),\qquad v=\gcd(A,B),\qquad e=\gcd(B,C).
\]

M-142 defines the common content \(\Gamma\) of all nine primitive triangle areas. Its odd-prime contribution on an ordinary atom is the overlap between the atom exponent and the *unequal-endpoint valuation gap*. M-171 defines the balanced correction \(\mathcal B\) to the 81 area–hypotenuse gcd product. Its primes divide an ordinary atom and the corresponding normalized face hypotenuse.

This suggests a question not stated explicitly in either theorem:

> **Question.** Can a prime contribute simultaneously to the nine-area common content \(\Gamma\) and to the balanced correction \(\mathcal B\)? Equivalently, are these two ordinary-edge contributions arithmetically disjoint?

**Answer: no prime can contribute to both. In fact**
\[
\boxed{\gcd(\Gamma,\mathcal B)=1.}
\]

## 2. Exact proof

Recall M-142:
\[
\Gamma=\frac{g_ug_vg_e}{2},
\]
where
\[
g_u=\gcd\!\left(u,\frac{AC}{u^2}\right),\quad
g_v=\gcd\!\left(v,\frac{AB}{v^2}\right),\quad
g_e=\gcd\!\left(e,\frac{BC}{e^2}\right).
\]
For an odd prime \(p\) on (say) \(v=\gcd(A,B)\), write
\[
r=v_p(A),\qquad s=v_p(B),\qquad
c=\min(r,s),\qquad \delta=|r-s|.
\]
The M-142 valuation formula is
\[
v_p(\Gamma)=v_p(g_v)=\min(c,\delta).
\tag{1}
\]
In particular, if \(p\mid\Gamma\), then \(\delta>0\), so \(r\ne s\).

Now suppose \(p\mid\mathcal B\). By the definition in M-171, for one of the three cyclic cases we have, for example,
\[
p\mid v\quad\text{and}\quad p\mid x_E=\frac{E}{v q_C}.
\]
Since the six physical atoms are pairwise coprime, \(p\nmid q_C\), so \(p\mid E/v\). The primitive face triangle
\[
(A/v)^2+(B/v)^2=(E/v)^2
\]
has coprime legs. A prime dividing its hypotenuse cannot divide either leg: if it divided one leg, the equation modulo \(p\) would force it to divide the other, contradicting primitivity. Thus
\[
p\nmid A/v,\qquad p\nmid B/v,
\]
and consequently
\[
v_p(A)=v_p(B)=v_p(v)=c.
\tag{2}
\]
So the balanced-overlap condition forces \(r=s\), whereas (1) says that a prime contributing to \(\Gamma\) forces \(r\ne s\). Contradiction.

The same argument applies cyclically to \((u,x_F)\) and \((e,x_G)\). The factor \(\mathcal B\) is supported only at odd primes, while the division by 2 in \(\Gamma\) can only introduce a 2-adic contribution. Therefore no prime divides both:
\[
\boxed{\gcd(\Gamma,\mathcal B)=1.}
\]
This proof uses only the primitive face-triangle property and the exact local support descriptions in M-142/M-171; it does not assume E1.

## 3. What the disjointness says

The two invariants separate two different ordinary-edge regimes:

| Local prime type | Endpoint valuations | M-142 area content \(\Gamma\) | M-171 correction \(\mathcal B\) |
|---|---|---|---|
| Unequal endpoints | \(r\ne s\) | May contribute, with exponent \(\min(\min(r,s),|r-s|)\) | Cannot contribute |
| Balanced overlap | \(r=s=c\), and prime also divides the matching normalized face hypotenuse | Cannot contribute | Contributes with exponent \(12\min(c,\alpha)+3\min(2c,\alpha)\) |
| Balanced without normalized-hypotenuse overlap | \(r=s=c\), but \(p\nmid x_E\) (cyclically) | Cannot contribute | Cannot contribute |

Here \(\alpha=v_p(x_E)\) in the first cyclic balanced case. In particular, the equality case is not merely a degenerate instance of the unequal-endpoint area-content formula: it is a separate support stratum, and it is exactly where M-171's correction can live.

Combining the two established product formulas gives a clean separation of the ordinary-edge factors:
- M-142: after removing \(\Gamma\) from each of the nine primitive areas, the product has squareclass \([2DEFG/\Gamma]\).
- M-171: the corrected 81-entry cross-gcd product has squareclass \([D\Omega Z\mathcal B]\).

The new coprimality statement says that the ordinary-edge contribution \(\Gamma\) in the area product and the balanced-overlap contribution \(\mathcal B\) in the cross-gcd product have disjoint prime support. It does **not** say either factor is trivial, nor does it determine the squareclass of either one.

## 4. Main-branch scan and false-positive boundary

The scan compared the early M-75 six-atom support theorem, M-83 weighted valuation-star data, and M-142's area-content formula with the later M-153/M-154 balanced-prime analysis and M-171's corrected 81-entry identity. It also checked the intervening M-139/M-140 nine-hypotenuse valuation and gcd-energy layer, and the M-164 balanced-prime visibility signature.

The repository already states the two valuation formulas separately, but the exact coprimality of their aggregate factors was not found in the scanned README, theorem notes, dependency map, or claim registry. This note records the cross-theorem deduction, not a new component theorem.

A tempting stronger conclusion would be that the ordinary-edge factors are absent from one another's *entire* networks. That is false: M-171's balanced prime still divides some primitive areas and exactly three primitive hypotenuses; it is only absent from the gcd of **all nine areas**. Likewise, M-142's unequal-endpoint prime may appear in several hypotenuses or cross-gcd entries. The proved statement is precisely \(\gcd(\Gamma,\mathcal B)=1\), not a disjointness assertion for every row, column, or individual area.

## 5. Literature check

A targeted search for the exact combination of (i) the gcd of all nine primitive cuboid-triangle areas and (ii) the balanced ordinary-edge correction to the 81 area–hypotenuse gcd product found no published statement of this coprimality relation.

The inspected literature gives adjacent foundations:
- Tim S. Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), develops prime-divisibility restrictions on the seven physical segment lengths: https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf
- Thomas A. Plick, *A New Constraint on Perfect Cuboids*, *Integers* 17 (2017), A3, gives modular divisibility restrictions among the seven segment lengths: https://math.colgate.edu/~integers/r3/r3.pdf
- John Leech, *A Remark on Rational Cuboids* (1981), treats rational-cuboid and common-Pythagorean structure: https://doi.org/10.4153/CMB-1981-058-1
- René Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (2026), develops the master-tuple norm and prime-blocker framework: https://arxiv.org/abs/2605.00573

These sources supply relevant cuboid, divisibility, and Pythagorean-triangle background, but the inspected material does not state the nine-area content factor \(\Gamma\), M-171's balanced correction \(\mathcal B\), or their coprimality. The literature search is targeted, not exhaustive; no absolute priority claim is made.

## 6. Disposition

- **True pattern:** \(\Gamma\) and \(\mathcal B\) are coprime.
- **Mechanism:** M-142 requires an unequal endpoint valuation gap; M-171's balanced overlap forces equal endpoint valuations.
- **Scope:** hand proof for every hypothetical primitive perfect cuboid in the stated M-142/M-171 setting; no E1 hypothesis.
- **Non-result:** this gives no contradiction, does not prove \(\Gamma=1\) or \(\mathcal B=1\), and proves neither E1 nor perfect-cuboid nonexistence.

\(\square\)
