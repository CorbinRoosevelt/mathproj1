# Later triangle networks do not recover the singleton cancellation bit

**Date:** 2026-12-11  
**Type:** cross-era false-positive audit; exact local non-detection result.  
**Scope:** odd-prime local data in the singleton-\(B\) stratum. This is not a global perfect-cuboid counterexample and does not assert that the exceptional local state is globally realizable.

## 1. The apparent pattern and question

The early Kummer/physical layer and the later triangle-network layer seem to offer two ways to see a prime:

- M-166 records that if an odd prime \(p\) divides \(B\) but none of \(A,C,D\), then all six physical gcd-atom valuations vanish, while the second K4 sum-form vector can have the exceptional coordinate
  \[
  \eta_B=v_p(E+G)\pmod 2.
  \]
- M-167 says every odd prime in \(N_{\rm odd}\) occurs in the product of the nine primitive triangle areas. M-163 says a prime in \(N_{\rm odd}\) is absent from all nine primitive hypotenuses exactly when it does not divide \(D\). M-171 builds the 81 area–hypotenuse gcd energy from those two networks.

This suggests the cross-era question:

> **Question.** Does the later nine-area/nine-hypotenuse data recover the exceptional singleton-\(B\) cancellation bit \(\eta_B\) that is invisible to the six physical gcd atoms? In particular, does the 81-entry area–hypotenuse gcd network retain it?

**Answer:** not at the level of prime-adic valuation data in those networks. The area network detects that \(p\mid B\); the hypotenuse network and its 81 cross-gcd energy do not see \(p\) at all. More strongly, the nine-area valuation vector and the nine-hypotenuse valuation vector can be held fixed while \(\eta_B\) changes.

## 2. What the later networks actually record

Let \(a=v_p(B)>0\), with \(p\nmid ACD\). All six physical gcd atoms are \(p\)-units. The M-167 singleton-edge formula, with the areas ordered as
\[
(\mathcal F_{AB},\mathcal F_{AC},\mathcal F_{BC};
\mathcal B_A,\mathcal B_B,\mathcal B_C;
\mathcal M_A,\mathcal M_B,\mathcal M_C),
\]
gives the full valuation vector
\[
\boxed{(a,0,a;\ 0,a,0;\ a,a,a).}
\]
Its sum is \(6a\), as M-167 states.

Since \(p\nmid D\), M-163 says every one of the nine primitive hypotenuses is a \(p\)-unit. Consequently every one of the 81 gcds between a primitive area and a primitive hypotenuse is a \(p\)-unit:
\[
\boxed{v_p(\mathscr C)=0.}
\]
This is also immediate from the defining valuation formula
\[
v_p(\mathscr C)=\sum_{U\in\mathcal A_9}\sum_{K\in\mathcal H_9}
\min\{v_p(U),v_p(K)\}.
\]
Thus the three later summaries carry only the following information at this stratum:
- the nine-area vector records \(a\), but no sum of face diagonals;
- the nine-hypotenuse vector is identically zero;
- the 81-entry cross-gcd energy is zero.

None of these valuation expressions contains \(v_p(E+G)\).

## 3. A local two-point witness: same network valuations, different \(\eta_B\)

The non-detection is not merely a visual observation. It is witnessed by two \(17\)-adic configurations satisfying all four cuboid quadratic equations locally.

Recall the equations
\[
E^2=A^2+B^2,\quad
F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad
D^2=A^2+B^2+C^2.
\]

**Configuration I (\(\eta_B=0\)).** Take
\[
(A,B,C)=(1,17,1).
\]
Then \(E^2=G^2=290\) and \(D^2=291\). Since \(290\equiv1\pmod {17}\) and \(291\equiv2\pmod {17}\), and \(2\) is a square modulo \(17\), Hensel's lemma supplies \(17\)-adic roots. Choose \(E\equiv G\equiv1\pmod {17}\). Then
\[
E+G\equiv2\pmod {17},\qquad \eta_B=0.
\]

**Configuration II (\(\eta_B=1\)).** Take
\[
(A,B,C)=(1,17,18).
\]
Then \(E^2=290\), \(G^2=613\), and \(D^2=614\). Modulo \(17\), these are respectively \(1,1,2\), so all three roots again lift \(17\)-adically. Choose
\[
E\equiv1\pmod {17},\qquad G\equiv-1\pmod {17}.
\]
The stronger congruences are
\[
E\equiv1\pmod {17^2},\qquad G\equiv-18\pmod {17^2},
\]
because \(18^2\equiv613\pmod {17^2}\) and \(1^2\equiv290\pmod {17^2}\). Hence
\[
E+G\equiv-17\pmod {17^2},
\]
so \(v_{17}(E+G)=1\) and \(\eta_B=1\).

In both configurations, \(v_{17}(B)=1\), while \(A,C,D,E,F,G\) are \(17\)-adic units. Therefore the physical atom valuation vector is zero in both cases, the nine-area valuation vector is
\[
(1,0,1;\ 0,1,0;\ 1,1,1),
\]
the nine-hypotenuse valuation vector is zero, and the 81-entry cross-gcd valuation is zero. Yet \(\eta_B\) differs.

These are **local \(17\)-adic points**, not integer cuboids. They establish that the listed local valuation data do not determine \(\eta_B\); they do not establish a global cuboid or a globally realizable exceptional state.

## 4. What is real, and what is the false positive?

**Real pattern:** the area network is support-complete for \(N_{\rm odd}\), while the hypotenuse network sees exactly its \(D\)-supported part. In singleton-\(B\) support, this means the area network sees \(p\), but the hypotenuse and cross-gcd networks erase it.

**False positive:** treating area visibility, or the later 81-entry gcd energy, as a replacement for the missing Kummer cancellation character. The area valuations measure products of lengths and diagonal coordinates; they do not retain the relative \(p\)-adic sign of the two unit roots \(E\) and \(G\). The 81 gcd energy loses still more information because every hypotenuse is a \(p\)-unit.

This is a precise information-loss statement at the valuation level. It does not rule out a richer bridge that uses unit residues, the actual Kummer point, or global constraints among the four Pythagorean equations.

## 5. Literature check

The targeted search asked whether the perfect-cuboid literature identifies the singleton-\(B\) cancellation valuation \(v_p(E+G)\bmod2\) from normalized triangle-area/hypotenuse valuation data, or gives an equivalent cross-network recovery map.

The inspected sources give adjacent frameworks, but not this specific map:

- Peschmann's genus-five/master-fiber work uses correlated elliptic Kummer images and height/Kummer constraints on the simultaneous square conditions; the inspected descriptions do not identify the six physical gcd atoms or the nine normalized triangle valuation networks with the particular sum-form character \(v_p(E+G)\bmod2\). See [arXiv:2605.00573](https://arxiv.org/abs/2605.00573) and [arXiv:2609.14526](https://arxiv.org/abs/2609.14526).
- Stoll–Testa's *The surface parametrizing cuboids* studies the geometric cuboid surface, its genus-five fibrations, and elliptic quotients. The geometric symmetry/Kummer framework is relevant background, but the inspected work does not give this arithmetic valuation decoder. [Paper](https://mathe2.uni-bayreuth.de/stoll/papers/Cuboidi.pdf).
- Plick's modular divisibility constraints concern the seven original segment lengths, not the normalized nine-area/nine-hypotenuse cross-gcd network or the singleton cancellation bit. [Paper](https://math.colgate.edu/~integers/r3/r3.pdf).

No equivalent recovery statement was located in this targeted search. This is not an absolute priority claim; the negative answer here is proved internally by the two local configurations above.

## 6. Research consequence

The early-to-late bridge has a definite boundary:
\[
\text{physical atom support}
\longrightarrow
\text{nine-area valuation profile}
\]
does recover the presence and endpoint exponent of \(p\), but
\[
\text{nine-area/hypotenuse valuation data}
\not\longrightarrow
\eta_B.
\]

Therefore M-167 and M-171 do not close M-166's atom-to-sum gap, and M-170's symmetry audit remains a separate obstruction to the proposed synchronization argument. Any successful bridge must retain at least one additional unit/orientation datum or impose a genuinely global Kummer condition. No new M-number is warranted: this is a cross-era non-detection audit, not a new cuboid restriction.

**Dependencies:** M-28/M-166 (exceptional sum bit); M-75 (physical atoms); M-163 (hypotenuse support); M-167 (area valuations); M-171 (81-entry cross-gcd energy); M-170 (symmetry false positive).
