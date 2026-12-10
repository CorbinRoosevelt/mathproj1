# The physical-prime map lands on edges of the dual genus-five quotient \(K_4\)

**Date:** 2026-12-10  
**Claim:** M-31  
**Status:** exact combinatorial reformulation of M-28 through M-30. The map is bijective on the six physical support strata that can produce a nonzero sum-parity bit. It is not a new cuboid obstruction.

## 1. The dual graph of quotient faces

The four elliptic quotient halves are the four triangular faces of the sum-\(K_4\) on vertices \(\{B,E,G,D\}\):
\[
F_{UV}=\{BE,BG,EG\},\quad
F_{UW}=\{BE,BD,ED\},
\]
\[
F_{VW}=\{BG,BD,GD\},\quad
F_\Sigma=\{EG,ED,GD\}.
\]
Form the dual graph whose four vertices are \(Q_{UV},Q_{UW},Q_{VW},Q_\Sigma\), with one dual edge joining the two quotient vertices whose faces share a sum edge. The dual graph is again \(K_4\).

The six sum edges correspond to its six dual edges:
\[
\begin{array}{c|c}
\text{sum edge}&\text{dual edge between quotient halves}\\ \hline
BE&Q_{UV}Q_{UW}\\
BG&Q_{UV}Q_{VW}\\
BD&Q_{UW}Q_{VW}\\
EG&Q_{UV}Q_\Sigma\\
ED&Q_{UW}Q_\Sigma\\
GD&Q_{VW}Q_\Sigma
\end{array}
\]

## 2. Physical support strata identify the dual edge

M-28 and M-30 give the following map for odd \(p\mid N\) in the all-odd rank-two Kummer-\(T\) branch, whenever the local parity bit is nonzero:
\[
\begin{array}{c|c|c}
\text{physical support}&\text{odd sum edge}&\text{dual edge}\\ \hline
v=(A,B)&BE&Q_{UV}Q_{UW}\\
e=(B,C)&BG&Q_{UV}Q_{VW}\\
q_A=(A,D)&GD&Q_{VW}Q_\Sigma\\
q_B=(B,D)&BD&Q_{UW}Q_{VW}\\
q_C=(C,D)&ED&Q_{UW}Q_\Sigma\\
\text{only }B&EG&Q_{UV}Q_\Sigma
\end{array}
\]
Thus the five physical gcd atoms \(v,e,q_A,q_B,q_C\) and the singleton-B support stratum map bijectively to the six edges of the dual quotient \(K_4\).

The remaining strata \(u=(A,C)\), singleton \(A\), and singleton \(C\) give the zero sum-parity vector; singleton \(D\) is excluded by M-25. If the relevant minimum-valuation parity \(\epsilon\), or the exceptional bit \(\eta_B\), vanishes, the corresponding support stratum also produces the zero dual edge state.

## 3. Interpretation

For each odd prime \(p\mid N\), the four half-point Kummer vectors are locally either:
- all zero; or
- nonzero at exactly the two quotient vertices joined by one dual edge.

The physical support stratum selects that dual edge. This is a more compact way to record the M-30 two-face law: the local Kummer support is a single edge in the dual \(K_4\), not an arbitrary subset of the four elliptic quotients.

The dual graph is not the original physical gcd \(K_4\), nor is it the sum-\(K_4\) itself. It is the dual of the latter's four quotient faces. The physical-to-dual map is a prime-local incidence correspondence, not a global graph isomorphism.

## 4. Scope

M-31 adds no arithmetic beyond M-28 through M-30. It does not force the local parity bit to be nonzero, determine the common square-class twist, or establish local Selmer incompatibility. Its value is organizational: it turns the physical support table into a six-edge labeling of the dual quotient graph, which is the natural object for the next simultaneous local-image analysis.


## M-32 weighted refinement

M-31 records the support-to-dual-edge map only when the corresponding sum-parity bit is nonzero. M-32 adds the independent torsion weight: the unique t-index is fixed by M-23–M-25 and its valuation magnitude is the physical endpoint gap, endpoint sum, or singleton valuation according to the support stratum. The sign remains unresolved.

## M-34 combined prime fingerprint
The dual-edge map is now displayed together with the torsion index and exact valuation magnitude in `UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md`. The six potentially nonzero support strata form a permutation onto the six sum edges, while `u` and singleton `A/C` have no sum-edge state despite their nontrivial torsion valuation.

## Divisor-pullback method from explicit 2-cover descent

Hast's genus-two 2-cover descent paper (arXiv:2009.10313v4) gives explicit divisor pullbacks on genus-five Kummer hyperplane sections, e.g. pullbacks of Weierstrass divisors as divisors of evaluation functions divided by a coordinate function. This suggests a geometric way to construct the physical-atom-to-Kummer incidence matrix: first produce a rational map from a suitable genus-two quotient to the cuboid master fibre, then pull back the six atom/sum functions and compute their divisor orders. No such genus-two map has been established, so this is a concrete method lead rather than an existing dependency.
