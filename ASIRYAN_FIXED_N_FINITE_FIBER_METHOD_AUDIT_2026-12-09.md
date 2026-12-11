# Audit of Asiryan's fixed-invariant finiteness method and its scope

**Date:** 2026-12-09  
**Source:** Valery Asiryan, *Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids*, arXiv:2609.38650.  
**Status:** proof-architecture audit and independent reconstruction of the central real-geometric lemma; not a new theorem.

## 1. What the paper proves

For each positive squarefree invariant
\[
N=\operatorname{sf}(abcg/2),
\]
let \(M(N)\) be the number of ordered rational perfect-cuboid similarity classes with that invariant. Asiryan proves:
\[
M(N)<\infty\quad\text{for every fixed squarefree }N,
\]
with a theoretical bound \(M(N)\le C_0^{1+r_N}\), where \(r_N=\operatorname{rank}E_N(\mathbb Q)\) and \(E_N:y^2=x^3-N^2x\). He also proves weighted zero density of these multiplicities as \(N\) varies, and in particular the set of squarefree \(N\) admitting any cuboid has relative density zero.

This is substantially broader in cuboid coverage than the local all-odd Kummer-T calculation: it applies to every positive cuboid at each fixed \(N\), without selecting a rank-two relation or parity pattern. It still allows an exceptional infinite set of squarefree \(N\), and it does not prove \(M(N)=0\) for every \(N\). Thus it is not a proof of nonexistence or of finiteness of the total number of cuboids over all \(N\).

## 2. Positive-coordinate compatibility surface

The paper uses the Paulsen-West/Asiryan correspondence:
\[
N\eta_i^2=t_i(1-t_i^2),\quad 0<t_i<1,\quad
t_1t_2+t_1t_3+t_2t_3=1,
\]
and the positive Weierstrass coordinates
\[
X_i=N\frac{1+t_i}{1-t_i}>N,\quad Y_i>0
\]
on \(E_N\). The cuboid similarity class injects into the positive rational locus \(S_N^+(\mathbb Q)\) on a surface \(S_N\subset E_N^3\).

This is the key point of leverage: it replaces a direct integer search with rational points on a fixed surface inside a product of elliptic curves.

## 3. Independent reconstruction of the angle identity

On the identity component \(E_N(\mathbb R)^0\), the coordinate
\[
t=\frac{X-N}{X+N}
\]
runs through \([0,1]\), with \(t(T_+)=0\) for \(T_+=(N,0)\) and \(t(O)=1\).

Set \(\alpha_i=\arctan(t_i)\in[0,\pi/4]\). The compatibility equation says
\[
1-(t_1t_2+t_1t_3+t_2t_3)=0.
\]
But
\[
\cos(\alpha_1+\alpha_2+\alpha_3)
=\frac{1-\sum_{i<j}t_it_j}
{\prod_i\sqrt{1+t_i^2}}.
\]
Thus the cosine is zero. Since the angle sum lies in \([0,3\pi/4]\), it must be \(\pi/2\). Equivalently, for
\[
\theta_i=2\arctan t_i,
\]
the entire compactified real compatibility surface in the positive identity-component cube satisfies
\[
\boxed{\theta_1+\theta_2+\theta_3=\pi,\qquad
0\le\theta_i\le\pi/2.}
\]

This derivation is elementary and exact. It is the real-geometric input that excludes positive-dimensional abelian cosets.

## 4. Independent reconstruction of the no-coset argument

Suppose a translate \(p+B\) of a positive-dimensional real abelian subvariety lies in \(S_N\). Choose a circle subgroup \(C\subset B(\mathbb R)^0\). Each coordinate projection \(C\to E_N(\mathbb R)^0\) is either constant or a finite covering. At least one is nonconstant.

- If one coordinate is constant with angle \(c\in(0,\pi/2)\), choose a nonconstant projection and a point where it reaches \(T_+\), angle zero. The angle-sum identity forces the third angle to be \(\pi-c>\pi/2\), impossible.
- If all three projections are nonconstant with covering degrees \(n_1,n_2,n_3\), let \(A_i\) be the inverse image of \(T_+\) under the \(i\)-th projection and \(Z_i\) the inverse image of \(O\). Then \(|A_i|=|Z_i|=n_i\). At every point of \(A_i\), the other two coordinates must be \(O\), so
  \[
  A_i\subseteq Z_j\cap Z_k.
  \]
  The sets \(A_i\) are pairwise disjoint. For each fixed \(j\), the disjoint sets \(A_i,A_k\) lie in \(Z_j\), giving
  \[
  n_j\ge n_i+n_k.
  \]
  Summing the three inequalities gives
  \[
  n_1+n_2+n_3\ge2(n_1+n_2+n_3),
  \]
  impossible.

This independently reconstructs the central contradiction in the paper's Lemma 2. No parity or Kummer hypothesis enters.

## 5. From no-coset to finiteness

The paper then handles geometric cosets not defined over \(\mathbb R\). If a coset \(C=p+B\) contains a positive rational point \(p\), differences of rational points in \(C\) lie in \(B\cap E_N(\mathbb Q)^3\). The Zariski closure of that rational subgroup is defined over \(\mathbb Q\). If it were infinite, its identity component would be a positive-dimensional real abelian subvariety contained in \(B\), contradicting the no-coset lemma. Hence \(B\cap E_N(\mathbb Q)^3\) is finite torsion. The four rational 2-torsion translations do not preserve the positive region \(X>N,Y>0\), so each geometric coset contains at most one positive rational point.

Mordell-Lang decomposes the rational points on \(S_N\) into finitely many such cosets. Therefore \(S_N^+(\mathbb Q)\), and hence \(M(N)\), is finite. The quantitative bound uses David–Nakamaye–Philippon's uniform Mordell-Lang theorem and the paper's degree computation \(\deg S_N=108\).

## 6. Why this does not yet solve the total problem

The parameter \(N\) is not fixed in the original perfect-cuboid problem. The theorem proves finite fibers of the map
\[
\{\text{rational cuboid similarity classes}\}\longrightarrow
\{\text{positive squarefree }N\}.
\]
A countable union of finite fibers can still be infinite. The zero-density theorem says the set of nonempty fibers is sparse among squarefree integers; it does not say that the set is empty or finite.

To turn this into a global nonexistence proof one would need, for example, an argument that no fiber is nonempty, or a uniform height/parameter bound showing that only finitely many \(N\) can occur, followed by exact elimination of those \(N\). The stated fixed-\(N\) bound depends on the rank \(r_N\), and the paper does not give a global bound on \(N\) or on the cuboid height.

## 7. How this changes our research strategy

The literature already supplies an all-cuboid theorem at fixed \(N\). The rank-two Kummer work should therefore be viewed as a possible route to **emptiness of the fibers**, not as the only route to finiteness.

The real-coset argument is especially reusable: it is independent of the rank-two Kummer parity analysis and already covers generated rank two and rank three. The local Kummer prime-allocation results remain narrower auxiliary constraints.

For future work, do not spend effort reproving fixed-\(N\) finiteness. The productive questions are:
1. Can the no-coset geometry be strengthened using the special cuboid surface to rule out rational points altogether?
2. Can the family in \(N\) be controlled by a uniform height estimate or a global arithmetic surface?
3. Can the remaining Kummer parity patterns force a contradiction for each fixed \(N\), perhaps making the existing finiteness bound irrelevant?

## 8. Provenance and reuse

This project borrows, rather than re-derives from scratch:
- Paulsen–West's cuboid-to-congruent-number correspondence;
- Asiryan's corrected rank-at-least-two theorem;
- Asiryan's fixed-\(N\) compatibility-surface construction and real no-coset lemma;
- Mordell–Lang and its quantitative form (David–Nakamaye–Philippon);
- Smith's twist-family rank statistics used for the density theorem.

The new work here is limited to independently reconstructing the angle/no-coset argument for audit, mapping its exact scope onto the current Kummer project, and deriving the additional local parity consequences recorded separately. No priority or novelty claim is made for the borrowed machinery.
