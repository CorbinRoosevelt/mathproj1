# Four-star product valuation constraint and decoder

**Date:** 2026-12-10  
**Claim:** M-114  
**Status:** exact global necessary condition for every hypothetical primitive perfect cuboid with integral body diagonal. This is a four-coordinate compression of the six-leg weighted valuation-leader theorem. It is not a nonexistence theorem and does not assume a Kummer branch.

## 1. Setup

Let \(A,B,C,D\) be the four positive integer vertices (the three edges and the space diagonal) of a hypothetical primitive perfect cuboid. Let the six normalized legs of its three matching-derived primitive Pythagorean triangles be
\[
L_{AD},L_{BC},L_{BD},L_{AC},L_{CD},L_{AB},
\]
with the normalizers and ordering used in M-83/M-112. For each vertex \(X\), define its incident-star product
\[
Q_X=\prod_{Y\ne X}L_{XY}.
\]
Explicitly,
\[
\begin{aligned}
Q_A&=L_{AD}L_{AC}L_{AB},&
Q_B&=L_{BD}L_{BC}L_{AB},\\
Q_C&=L_{CD}L_{BC}L_{AC},&
Q_D&=L_{AD}L_{BD}L_{CD}.
\end{aligned}
\]

For an odd prime \(p\mid N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2))\), write \(r_X=v_p(X)\). The six-atom support theorem says the support of \((r_A,r_B,r_C,r_D)\) is either a singleton or one physical edge of \(K_4\). Its total is odd, so the positive valuations in the two-vertex case are unequal.

## 2. Theorem (M-114): exact four-star valuation profile

For every odd \(p\mid N_{\rm odd}\), the four integers
\[
\big(v_p(Q_A),v_p(Q_B),v_p(Q_C),v_p(Q_D)\big)
\]
have one of exactly two forms.

**Singleton support.** If the only nonzero vertex valuation is \(r_X=r>0\), then \(r\) is odd and
\[
v_p(Q_X)=3r,\qquad v_p(Q_Y)=r\quad(Y\ne X).
\tag{1}
\]

**Two-vertex support.** If the support is the physical edge \(\{X,Y\}\), with \(r_X=r>r_Y=s>0\), and \(Z,W\) are the other two vertices, then \(r+s\) is odd and
\[
\begin{aligned}
v_p(Q_X)&=3r-s,\\
v_p(Q_Y)&=r+s,\\
v_p(Q_Z)&=v_p(Q_W)=r-s.
\end{aligned}
\tag{2}
\]
If \(Y\) is the larger endpoint, interchange \(X,Y\).

In particular, the largest of the four valuations is always unique and identifies the valuation-leading vertex \(X\). Among the other three coordinates:
- equality of all three identifies singleton support at \(X\);
- otherwise the unique larger coordinate identifies the other endpoint \(Y\) of the supporting physical gcd atom, while the two equal smaller coordinates correspond to \(Z,W\).

In the two-vertex case, the endpoint valuations are recovered from the three levels:
\[
r=\frac{h+g}{2},\qquad s=\frac{h-g}{2},
\]
where \(h=v_p(Q_Y)\) and \(g=v_p(Q_Z)=v_p(Q_W)\). In the singleton case, \(r\) is the common value of the three non-leading coordinates. Thus the four star products alone recover, prime by prime, the support type, the supporting physical atom, the valuation leader, and all nonzero vertex valuations.

### Global divisibility corollary

Every one of the four valuations in (1) or (2) is a positive odd integer. Therefore every odd prime dividing \(N_{\rm odd}\) divides **each** of the four star products, not merely their total product:
\[
\boxed{N_{\rm odd}\mid\gcd(Q_A,Q_B,Q_C,Q_D).}
\tag{3}
\]
More precisely, for every \(p\mid N_{\rm odd}\), all four \(v_p(Q_X)\) are odd; their minimum is \(r\) in the singleton case and \(r-s\) in the two-vertex case. Thus the common divisor in (3) carries the full odd squarefree area class, while its four valuation exponents retain the decoder pattern above.

## 3. Proof

The M-83 weighted star theorem says that the only normalized legs divisible by \(p\) are the three edges incident to the unique valuation-leading vertex. In singleton support at \(X\), each of these three legs has valuation \(r\); every other normalized leg is a \(p\)-unit. Therefore \(Q_X\), which contains all three incident legs, has valuation \(3r\). For each \(Y\ne X\), the product \(Q_Y\) contains exactly one of the three star legs, namely \(L_{XY}\), and its other two factors are units. Hence \(v_p(Q_Y)=r\). Since \(p\mid N_{\rm odd}\), \(r\) is odd.

For two-vertex support \(\{X,Y\}\), let \(r_X=r>r_Y=s\). The weighted star theorem gives
\[
v_p(L_{XY})=r+s,\quad
v_p(L_{XZ})=v_p(L_{XW})=r-s,
\]
and all other normalized-leg valuations are zero. Multiplying the three incident legs at each vertex gives (2): \(Q_X\) contains all three positive legs; \(Q_Y\) contains only \(L_{XY}\); and each of \(Q_Z,Q_W\) contains exactly one of \(L_{XZ},L_{XW}\), respectively. The oddness of \(r+s\) makes \(r-s\) odd as well.

Finally,
\[
(3r-s)-(r+s)=2(r-s)>0,\qquad
(r+s)-(r-s)=2s>0.
\]
So \(Q_X\) is the unique maximum; \(Q_Y\) is the unique second level; and \(Q_Z,Q_W\) are equal. The displayed recovery formulas follow by adding and subtracting \(h=r+s\) and \(g=r-s\). This proves the theorem. \(\square\)

## 4. Why this is a useful new global constraint

M-83 records six individual normalized-leg valuations as a three-edge star. M-112 records their total product exponent. M-114 instead compresses the six leg valuations into four integer products, one at each physical vertex, and proves that this compression is still injective on every admissible odd-prime valuation state.

It is therefore a second decoder, not a restatement of the six-leg support code:
- it uses four aggregate valuations rather than six individual leg valuations;
- it distinguishes singleton support from atom support;
- it identifies both endpoints and their exact valuation magnitudes;
- it works for all odd \(p\mid N_{\rm odd}\), including singleton support at \(D\), and does not require the all-odd rank-two Kummer-\(T\) branch.

The theorem is a necessary condition on the four explicit integers \(Q_A,Q_B,Q_C,Q_D\) attached to any hypothetical cuboid. It can be checked without first factoring the six physical gcd atoms: for each \(p\mid N_{\rm odd}\), factor the four star products and read the four valuation levels.

## 5. Relation to prior repository results

- **M-75:** supplies the pairwise-coprime six-atom support theorem.
- **M-83:** supplies the exact weighted three-edge star profile from which the theorem is proved.
- **M-107/M-112:** give the total six-leg valuation and its cubic/fifth-power divisibility; M-114 retains the distribution of those valuations among the four vertices.
- **Global star-divisor theorem:** identifies the squarefree \(N\)-part of each individual leg. M-114 gives a complementary valuation-magnitude decoder after aggregating incident legs.
- **M-113:** its conditional five-prime concentration can now be read in the four-product coordinates: the prime labels assigned to a leader vertex are precisely those for which that vertex is the unique maximum coordinate.

## 6. Scope and limitations

- Exact for every hypothetical primitive perfect cuboid with integral body diagonal, for every odd \(p\mid N_{\rm odd}\).
- No condition is asserted at \(p=2\) or for primes outside \(N_{\rm odd}\).
- This is a necessary condition and a decoding theorem, not a contradiction.
- It does not prove that arbitrary four-tuples of valuations of \(Q_X\) are realizable by cuboids.
- No absolute literature-priority claim is made. A targeted search found no exact prior formulation of this four-star-product decoder; the underlying valuation-star mechanism is already M-83 and is not claimed as new.

## 7. Reproducibility

Run four_star_product_valuation_audit.py. It enumerates every singleton and two-vertex support with positive endpoint valuations up to the chosen bound and odd total valuation, computes the six normalized-leg valuations and four incident-star sums, and verifies the exact profiles and inverse decoder. The script is a finite regression audit; the proof above is universal.


## M-115 five-prime common-core consequence

M-110 proves \(\omega(N_{\rm odd})\ge5\) under its stated external hypotheses. Since this theorem proves \(N_{\rm odd}\mid\gcd(Q_A,Q_B,Q_C,Q_D)\) for every hypothetical primitive cuboid, the same five-or-more odd primes divide each of the four star products. See [FIVE_PRIME_COMMON_CORE_FOUR_STAR_CONSTRAINT_2026-12-10.md](FIVE_PRIME_COMMON_CORE_FOUR_STAR_CONSTRAINT_2026-12-10.md). The combined statement remains conditional on M-110's external input.
