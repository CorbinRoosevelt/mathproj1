# The legacy twist triple meets the B-star in one atom per opposite-edge matching

**Claim:** M-98  
**Date:** 2026-12-10  
**Status:** exact combinatorial support corollary of M-92 and M-97. It is a localization of possible prime overlap, not a valuation equality or obstruction.

## 1. The three twist support windows

M-97 gives
\[
c_1=2^\epsilon[e q_A],\qquad
c_2=[v q_C],\qquad
c_3=[u q_B].
\]
Thus the physical atom support windows of the three legacy twist coordinates are
\[
\operatorname{Supp}(c_1)\subseteq\{e,q_A\},\quad
\operatorname{Supp}(c_2)\subseteq\{v,q_C\},\quad
\operatorname{Supp}(c_3)\subseteq\{u,q_B\}.
\]

M-92 says that if \(p=3\) or \(5\) divides either fifth-factor weighted sum \(VE+UG\) or \(VE-UG\), then \(p\mid B\). The B-edge incidence is
\[
B\supseteq v e q_B,
\]
so the possible physical support window for such a prime is the B-star
\[
\mathcal S_B=\{v,e,q_B\}.
\]

Intersecting each legacy twist window with the B-star gives
\[
\boxed{
\begin{aligned}
\operatorname{Supp}(c_1)\cap\mathcal S_B&=\{e\},\\
\operatorname{Supp}(c_2)\cap\mathcal S_B&=\{v\},\\
\operatorname{Supp}(c_3)\cap\mathcal S_B&=\{q_B\}.
\end{aligned}}
\tag{1}
\]
The B-star is therefore a transversal of the three physical opposite-edge matchings: it selects exactly one atom from each matching, and that selected atom is the only possible overlap of the corresponding legacy twist coordinate with the fifth-factor weighted-sum support.

## 2. The 5-adic state table

M-75 says exactly one of the six pairwise-coprime atoms contains \(5\). Combining M-75, M-92, and M-97 gives:

| Unique atom containing 5 | Legacy twist coordinate whose window contains it | In B-star? | Possible shared channel |
|---|---|---:|---|
| \(u\) | \(c_3\) | no | none |
| \(v\) | \(c_2\) | yes | \(c_2\leftrightarrow v\) |
| \(e\) | \(c_1\) | yes | \(c_1\leftrightarrow e\) |
| \(q_A\) | \(c_1\) | no | none |
| \(q_B\) | \(c_3\) | yes | \(c_3\leftrightarrow q_B\) |
| \(q_C\) | \(c_2\) | no | none |

“Possible” is deliberate: the atom may contain 5 while the exponent in the twist squareclass is even, and the M-92 theorem does not force 5 to divide a weighted sum merely because it divides \(B\).

## 3. The 3-adic specialization

All prime divisors of \(q_A,q_B,q_C\) are \(1\bmod4\), so 3 divides none of them. Therefore:
- if 3 occurs in \(c_1\), it must occur through \(e\);
- if 3 occurs in \(c_2\), it must occur through \(v\);
- if 3 occurs in \(c_3\), it must occur through \(u\), which is outside the B-star and hence cannot divide either weighted sum by M-92.

Thus the only possible shared 3-channels are \(c_1\leftrightarrow e\) and \(c_2\leftrightarrow v\). The \(c_3\) channel is excluded from the weighted sums at 3.

## 4. Why the transversal matters

The three twist coordinates are products of opposite atom pairs:
\[
c_1\sim(e,q_A),\qquad c_2\sim(v,q_C),\qquad c_3\sim(u,q_B).
\]
The B-star \((v,e,q_B)\) chooses one endpoint from each pair. M-92's weighted sums are therefore localized to one representative in each of the three twist pairings. This gives a natural three-channel organization for any future valuation comparison between the legacy \(Q(i)\)-twist model and the genus-five fifth quotient.

No equality between the valuations of \(c_i\) and \(VE\pm UG\) is proved. No torsion sign, Kummer index, Selmer condition, or E1 obstruction follows.

## 5. Crosslinks

- M-75 — pairwise-coprime atoms and unique 5-atom theorem.
- M-92 — fifth-factor weighted-sum support in the B-star.
- M-97 — full legacy twist dictionary \((c_1,c_2,c_3)=(2^\epsilon Z,Y,X)\).
- M-83 — weighted K4-star valuation profile.
- M-94 — opposite-edge compression and shared triangle-incidence code.
- research/claims.json — machine-readable claim M-98.
