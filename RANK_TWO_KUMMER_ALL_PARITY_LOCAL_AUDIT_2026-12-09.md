# Local Kummer parity audit across the rank-two patterns

**Date:** 2026-12-09  
**Scope:** all seven nonzero odd-index sets and both possible Kummer targets in a primitive rank-two relation.  
**Status:** local necessary conditions only; no complete rank-two or cuboid exclusion.

## 1. Setup and local lemmas

Use the positive-coordinate configuration
\[
N\eta_i^2=t_i(1-t_i^2),\quad 0<t_i<1,\quad
t_1t_2+t_1t_3+t_2t_3=1,
\]
with squarefree \(N\). Suppose a primitive rank-two relation has odd-index set \(I\subseteq\{1,2,3\}\) and Kummer target \(O\) or \(T=(N,0)\).

For \(p\mid N\), put \(e_i=v_p(t_i)\). From the individual curve equation:
- \(e_i\ne0\Rightarrow e_i\) is odd;
- \(e_i=0\Rightarrow v_p(1-t_i^2)\) is positive and odd.

The compatibility equation also gives:

**Two-nonzero lemma.** Exactly two of \(e_1,e_2,e_3\) cannot be nonzero. If, say, \(e_3=0\), the three summand valuations are \(e_1+e_2,e_1,e_2\); when both \(e_1,e_2\) are positive all are positive, and in the other sign patterns there is a unique least valuation.

A second useful fact when all three are nonzero: the only valuation patterns that can avoid a unique least pair-product are
\[
e_{\min}<e_{\mathrm{mid}}=e_{\max}
\quad\text{or}\quad e_1=e_2=e_3<0.
\]
In the strict pattern, the minimum must be negative and the two equal larger valuations may be positive or negative. Thus the number of negative valuations is either one or three.

For any index with \(e_i<0\), \(v_p(1-t_i)=e_i\); if \(e_i>0\), \(v_p(1-t_i)=0\).

## 2. Kummer conditions by odd-index set

The corrected Kummer calculation gives the following squareclasses:
\[
\begin{array}{c|c|c}
|I|&T_0=O&T_0=T\\ \hline
1&[t_i]=1,\ [1-t_i]=[2N]&[t_i]=[N],\ [1-t_i]=1\\
2&[t_it_j]=1,\ [(1-t_i)(1-t_j)]=1&
[t_it_j]=[N],\ [(1-t_i)(1-t_j)]=[2N]\\
3&[t_1t_2t_3]=1,\ [\prod(1-t_i)]=[2N]&
[t_1t_2t_3]=[N],\ \prod(1-t_i)\text{ square}.
\end{array}
\]
The all-odd \(O\) case is globally excluded in ALL_ODD_KUMMER_O_BRANCH_ELIMINATION_2026-12-09.md.

## 3. Local consequences

### One odd index, target T

For every \(p\mid N\), \([t_i]=[N]\) forces \(e_i\) odd and nonzero. Since \(1-t_i\) is a square, \(e_i\) cannot be negative; hence \(e_i>0\).

By the two-nonzero lemma, the other two valuations are either both zero or both nonzero. In the latter case all three are nonzero. The all-three valuation classification then forces the selected \(e_i\) to be one of the two equal positive valuations, and the remaining valuation is negative. Thus the exact alternatives are:
\[
(e_i>0,\ e_j=e_k=0),
\]
or, after relabeling \(j,k\),
\[
(e_i=e_j>0,\ e_k<0).
\]
In the second alternative, compatibility further gives
\[
v_p(t_i+t_j)=-e_k\ge e_i.
\]
This is a strong but not contradictory local signature.

### Two odd indices, target T

Here \([t_it_j]=[N]\), so \(e_i+e_j\) is odd. Since each nonzero \(e\) is odd, exactly one of \(e_i,e_j\) is nonzero. The third valuation must be zero by the two-nonzero lemma. Therefore
\[
\boxed{\text{for every }p\mid N,\text{ exactly one of all three }e_i
\text{ is nonzero, and its index lies in }I.}
\]
This is a clean extension of the all-odd T prime-support result to the two-odd T pattern. The additional class \([(1-t_i)(1-t_j)]=[2N]\) imposes a further parity condition on the valuations of those factors, but does not by itself contradict this allocation.

### Three odd indices, target T

The product class \([t_1t_2t_3]=[N]\) initially forces one or three nonzero valuations. The square condition \(\prod(1-t_i)\in\mathbb Q^{\times2}\), together with the all-three valuation classification, eliminates the three-nonzero case. Thus exactly one valuation is nonzero for every \(p\mid N\). This is the result previously proved in TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md; it was not first discovered in the immediately preceding turn. That earlier note also gives the reduced-denominator consequences.

### One odd index, target O

Here \([t_i]=1\), so \(e_i\) must be zero: any nonzero valuation would be odd. The other class \([1-t_i]=[2N]\) implies, for odd \(p\mid N\),
\[
v_p(1-t_i)\text{ is odd}.
\]
Since \(e_i=0\), the curve equation also gives \(v_p(1-t_i^2)\) positive odd. Hence \(v_p(1+t_i)=0\), and \(t_i\equiv1\pmod p\). The other two valuations cannot both be nonzero by the two-nonzero lemma; they may both be zero or exactly one may be nonzero. This does not yet eliminate the branch.

### Two odd indices, target O

The condition \([t_it_j]=1\) forces either both selected valuations zero or both selected valuations nonzero.

- If both are nonzero, the two-nonzero lemma forces the third valuation nonzero as well. The all-three valuation classification and the square condition \((1-t_i)(1-t_j)\in\mathbb Q^{\times2}\) leave two local possibilities: the selected pair are the two equal positive valuations and the unselected coordinate is negative; or all three valuations are equal and negative.
- If both selected valuations are zero, the unselected valuation may be zero or nonzero. The product square condition requires \(v_p(1-t_i)+v_p(1-t_j)\) even.

No contradiction follows from these local alternatives alone.

## 4. What this says about coverage

The all-odd T result is not a restriction on every possible cuboid. It is one parity/target case in the rank-two Kummer analysis. The two-odd T case now has the same exact-one prime allocation, while the one-odd T case has the two alternatives displayed above. The O-target one- and two-odd cases remain open locally, and rank three has no primitive relation of this kind at all.

This is an expansion of the method across rank-two parity cases, not a proof that every cuboid must satisfy one common prime-allocation law. A genuine all-cuboid theorem must also handle the remaining O-target cases and generated rank three, or use a method independent of rank.

## 5. Relation to existing literature and correction of novelty

The positive-coordinate model and the rank-at-least-two theorem are from Asiryan's work, not original to this project. His later paper Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids (arXiv:2609.38650) proves a much broader result: for every fixed squarefree invariant \(N\), only finitely many positive rational cuboids have that invariant, with an explicit theoretical bound depending exponentially on the rank. It also proves that the set of admissible squarefree invariants has relative density zero. Neither result proves that no cuboid exists.

The exact-one prime allocation for all-odd T was already present in this repository's earlier TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md. The present note's contribution is to organize the local deductions for the other rank-two parity/target cases, especially the two-odd T extension. No novelty claim is made for the underlying valuation arguments.
