# Corrected rank-two Kummer reduction in positive coordinates

**Date:** 2026-12-09  
**Branch:** \`research/internet-update-2026-12-09\`  
**Status:** exact necessary-condition reduction; no parity branch excluded.

## 1. Coordinate convention

Use the Paulsen–West/Asiryan parameterization
\[
N\eta_i^2=t_i(1-t_i^2),\qquad 0<t_i<1,\qquad
t_1t_2+t_1t_3+t_2t_3=1.
\]
The associated point \(P_i=(X_i,Y_i)\) on
\[
E_N:\quad Y^2=X^3-N^2X
\]
has
\[
X_i=N\frac{1+t_i}{1-t_i}>N,\qquad Y_i>0.
\]
This is the convention in Asiryan, arXiv:2609.38650, §2, equations (10)–(15). In particular, \(t_i=(X_i-N)/(X_i+N)\). The earlier version of \`RANK_TWO_PARITY_AUDIT_2026-12-09.md\` incorrectly used \(X_i=-Nt_i\); its branch translations and deductions based on that substitution are withdrawn. The correction notice at the top of that file records this.

## 2. Kummer coordinates

For \(P=(X,Y)\notin E_N[2]\), take
\[
\kappa(P)=([X],[X-N],[X+N])
\in(\mathbb Q^\*/\mathbb Q^{\*2})^3.
\]
Substitution gives
\[
\boxed{\kappa(P_i)=
\bigl([N(1-t_i^2)],[2Nt_i(1-t_i)],[2N(1-t_i)]\bigr).}
\]
All three displayed representatives are positive. Also their product is the trivial squareclass, as it must be because \(X_i(X_i-N)(X_i+N)=Y_i^2\).

The torsion classes, in the same coordinate order, are
\[
\begin{aligned}
\kappa(O)&=(1,1,1),\\
\kappa(S=(0,0))&=(-1,-N,N),\\
\kappa(T=(N,0))&=(N,2,2N),\\
\kappa(U=(-N,0))&=(-N,-2N,2).
\end{aligned}
\]

## 3. Consequence for a primitive rank-two relation

If the three points generate rank exactly two, their integral relation lattice has a primitive generator. Thus
\[
r_1P_1+r_2P_2+r_3P_3=T_0,\qquad T_0\in E_N[2],
\]
where not all \(r_i\) are even. Let \(I=\{i:r_i\text{ is odd}\}\), and \(k=|I|\in\{1,2,3\}\). Applying the Kummer homomorphism leaves the product of the Kummer classes for \(i\in I\).

Since every \(X_i>0\), the first coordinate of this product is positive. Hence
\[
\boxed{T_0\in\{O,T=(N,0)\}.}
\]
This is independent of \(k\). In particular, the previous sign split by odd-weight parity was wrong.

Writing \([q]\) for the class of \(q\in\mathbb Q^\*\), the full coordinate conditions are:

- \(T_0=O\):
\[
\begin{aligned}
[N^k\prod_{i\in I}(1-t_i^2)]&=1,\\
[(2N)^k\prod_{i\in I}t_i(1-t_i)]&=1,\\
[(2N)^k\prod_{i\in I}(1-t_i)]&=1.
\end{aligned}
\]

- \(T_0=T\):
\[
\begin{aligned}
[N^k\prod_{i\in I}(1-t_i^2)]&=[N],\\
[(2N)^k\prod_{i\in I}t_i(1-t_i)]&=[2],\\
[(2N)^k\prod_{i\in I}(1-t_i)]&=[2N].
\end{aligned}
\]

These three equations are not independent. Multiplying the second and third coordinates gives
\[
\boxed{[\prod_{i\in I}t_i]=
\begin{cases}
1,&T_0=O,\\
[N],&T_0=T.
\end{cases}}
\]
Conversely, the curve equations
\[
[t_i(1-t_i^2)]=[N]
\]
show that the first coordinate follows from this product condition and either of the last-coordinate conditions. Thus the entire Kummer condition is equivalent to the following two conditions:

\[
\boxed{
\begin{array}{c|c|c}
 & [\prod_{i\in I}t_i] & [\prod_{i\in I}(1-t_i)]\\ \hline
T_0=O & 1 & [(2N)^{-k}]\\
T_0=T & [N] & [2N(2N)^{-k}]
\end{array}}
\]
(The squareclass inverse equals itself, so \([(2N)^{-k}]=[(2N)^k]\).)

Equivalently, spelling out parity weight:

| \(k\) | \(T_0=O\) | \(T_0=T\) |
|---|---|---|
| 1 | \(t_i\) square; \([1-t_i]=[2N]\) | \([t_i]=[N]\); \(1-t_i\) square |
| 2 | \(t_it_j\) square; \((1-t_i)(1-t_j)\) square | \([t_it_j]=[N]\); \([(1-t_i)(1-t_j)]=[2N]\) |
| 3 | \(t_1t_2t_3\) square; \([\prod(1-t_i)]=[2N]\) | \([t_1t_2t_3]=[N]\); \(\prod(1-t_i)\) square |

## 4. Interaction with the compatibility surface

Put \(q=t_1t_2t_3\) and \(s=t_1+t_2+t_3\). The compatibility equation gives
\[
t_1t_2+t_1t_3+t_2t_3=1,
\]
so
\[
\prod_{i=1}^3(1-t_i)
=1-s+1-q
=\boxed{2-s-q}.
\]
Therefore the all-odd cases can be written compactly:

- \(T_0=O\): \(q\) is a square and \([2-s-q]=[2N]\).
- \(T_0=T\): \([q]=[N]\) and \(2-s-q\) is a square.

Positivity gives \(2-s-q=\prod(1-t_i)>0\), but this supplies no contradiction with either squareclass alternative. For a two-index odd set \(\{i,j\}\), the third parameter is
\[
t_k=\frac{1-t_it_j}{t_i+t_j}.
\]
The pair conditions must still be combined with \(N\eta_k^2=t_k(1-t_k^2)\); this is the remaining coupled Diophantine problem, not a consequence of the pair squareclasses alone.

## 5. What this does and does not establish

**Established algebraically in this note:** the correct Kummer coordinates, the torsion restriction \(T_0\in\{O,T\}\), and the exact two-squareclass reduction for each of the six (odd-set, torsion) alternatives.

**Not established:** that any of those six alternatives is impossible; any bound on the odd coefficients \(r_i\); a height bound; or a contradiction in generated rank two. The calculation does not address generated rank three.

This is a corrected normalization of the rank-two problem, not a new nonexistence theorem. The fixed-\(N\) finiteness theorem in arXiv:2609.38650 proves finiteness, not emptiness, and the perfect-cuboid existence question remains open.


## Cross-program links (second-generation)

CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md gives the physical total square class [t_1t_2t_3]=[N], which can be substituted into the parity table here; ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md details the surviving T-target local patterns; RANK_TWO_ALL_ODD_TORSION_T_BRANCH_REDUCTION_2026-12-09.md is the explicit split-cubic/elliptic continuation. These are branch dependencies, not independent global proofs.
