# Audit of the fixed-N real-coset lemma in Asiryan's finiteness paper

**Date:** 2026-12-09  
**Scope:** independent line-by-line check of the real abelian-coset obstruction and its use in the one-point-per-coset lemma.  
**Status:** the suspected three-projection counting gap is not present in the v2 argument. This is an audit of these steps, not an independent verification of every cited input in the paper.

Primary text: Asiryan, arXiv:2609.38650v2, §§2–4:
https://arxiv.org/html/2609.38650v2

## 1. The angle identity

On the identity component (E_N(mathbb R)^0), put
[
t(P)=\frac{x(P)-N}{x(P)+N}\in[0,1],qquad
\theta(P)=2\arctan t(P).
]
The endpoint values are (t(T_+) =0), (t(O)=1), where (T_+=(N,0)). On the compatibility surface,
[
t_1t_2+t_1t_3+t_2t_3=1.
]
Writing (alpha_i=\arctan t_i\in[0,\pi/4]),
[
\cos(\alpha_1+\alpha_2+\alpha_3)
=\prod_i\cos\alpha_i\,(1-\sum_{i<j}t_it_j)=0.
]
The sum lies in ([0,3\pi/4]), so it equals (\pi/2). Therefore
[
\boxed{\theta(P_1)+\theta(P_2)+\theta(P_3)=\pi.}
]
The endpoint cases are included.

## 2. One constant projection

Let (C\simeq S^1) be a circle subgroup of the positive-dimensional real torus (B(\mathbb R)^0), and suppose a coordinate projection of (p+C) is constant. Its angle is a fixed (c\in(0,\pi/2)), because the base point has (x>N). At least one other projection is nonconstant and hence a finite covering of the target circle. It reaches (T_+), where its angle is zero. The third angle would then have to be (\pi-c>\pi/2), outside the allowed interval. Thus this case is impossible.

## 3. Three nonconstant projections: the set-counting step

Let the three circle projections have covering degrees (n_i\ge1). Define
[
A_i=\{z\in C:\ P_i(z)=T_+\},\qquad
Z_i=\{z\in C:\ P_i(z)=O\}.
]
Then (|A_i|=|Z_i|=n_i).

If (z\in A_i), then (	heta(P_i(z))=0). The angle sum is (\pi), and each of the other angles is at most (\pi/2), so both other angles must be (\pi/2). Hence
[
A_i\subseteq Z_j\cap Z_k.
]
Also the sets (A_i) are pairwise disjoint: a point in (A_i\cap A_j) would have two zero angles, leaving the third angle equal to (\pi), impossible.

Fix (j), and let (i,k) be the other two indices. Both (A_i) and (A_k) lie in (Z_j), and they are disjoint. Therefore
[
n_j=|Z_j|\ge |A_i|+|A_k|=n_i+n_k.
]
Cyclically,
[
n_1\ge n_2+n_3,quad
n_2\ge n_1+n_3,quad
n_3\ge n_1+n_2,
]
which is impossible for positive (n_i).

This resolves the apparent gap flagged in a third-party automated review: the crucial inequalities follow by partitioning each (Z_j) into the two disjoint subsets (A_i,A_k). The argument is valid as written in v2.

## 4. Descent from geometric cosets to rational cosets

The subsequent one-point-per-coset argument also survives the audit. If a geometric coset (p+B\subset S_N) contains a rational positive point (p), then
[
(p+B)\cap E_N(\mathbb Q)^3=p+(B\cap E_N(\mathbb Q)^3).
]
The Zariski closure (H) of (B\cap E_N(\mathbb Q)^3) is an algebraic subgroup defined over (\mathbb Q), since the set being closed is Galois invariant and consists of rational points. If this intersection were infinite, (H^0) would be a positive-dimensional abelian subvariety over (\mathbb Q), contained in (B). Then (p+H^0\subset S_N), contradicting the real-coset lemma. Thus the rational subgroup intersection is finite and consists of torsion points.

For (P=(x,y)) with (x>N,y>0), translation by the three nonzero rational 2-torsion points either sends (x) to a negative value or, for (T_+=(N,0)), preserves (x>N) but reverses the sign of (y). Hence no nonzero rational torsion translation preserves the positive region, and each geometric Mordell–Lang coset contributes at most one positive rational point.

## 5. Scope of this audit

The set-counting issue is resolved in favor of the paper's proof. The angle identity, the constant-projection case, and the rational-coset reduction have also been checked directly.

The quantitative Mordell–Lang input remains a cited theorem of David–Nakamaye–Philippon, Theorem 1.11; the paper applies it with (g=3), (dim S_N=2), (deg_{\mathcal L}S_N=108), and subgroup rank (3r_N). The cited exponent specializes to (60(3r_N+1)4^{38}), matching the paper's displayed bound. This audit does not independently reprove that general theorem or the weighted rank-statistics inputs in §§5–6.

Most importantly, the fixed-N theorem proves finiteness, not emptiness. It leaves a finite set of possible positive rational points for each (N); it does not settle whether that set is empty for every (N).
