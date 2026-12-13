# M-198 — a rank-two 2-primary Sha subgroup of exponent-four lifts

**Date:** 2026-12-13

## Theorem

For the M-196 Jacobian
\[
J:\quad Y^2=X^3+3448X^2+4477456X,
\]
the Tate–Shafarevich group contains a subgroup isomorphic to
\[
(\mathbb Z/4\mathbb Z)^2.
\]
In particular, it has at least two independent elements of exact order four.

This is stronger than the existence of one order-four element in M-197. It does not determine the full 2-primary subgroup of Sha, nor give explicit quartic models for the two order-four classes.

## Proof

1. **The 2-Selmer dimension is three.** The committed PARI/GP computation `ell2cover(J)` returns three pairs [R,P]. The official PARI documentation specifies that `ell2cover` returns a *basis* of the set of everywhere locally soluble 2-covers of J. These are the 2-Selmer classes. Thus
\[
\dim_{\mathbb F_2}\operatorname{Sel}^{(2)}(J/\mathbb Q)=3.
\]
The exact three quartic representatives are recorded in M-197 and printed by the audit script. See the [official PARI/GP `ell2cover` documentation](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ell2cover).

2. **The rational 2-torsion has dimension one.** The cubic defining J factors as
\[
X(X^2+3448X+4477456).
\]
The quadratic discriminant is
\[
3448^2-4\cdot4477456=-6021120<0.
\]
Hence the only rational root is X=0, and
\[
\dim_{\mathbb F_2}J(\mathbb Q)[2]=1.
\]

3. **The Mordell–Weil rank is zero.** This is not inferred from the rank interval [0,2] in the J-specific `ellrank` output. M-191 proves rank zero for the Q-isogenous curve \(E_A'':y^2=x(x-49)(x-529)\); J is in that isogeny class. Therefore
\[
\dim_{\mathbb F_2}J(\mathbb Q)/2J(\mathbb Q)=\operatorname{rank}J(\mathbb Q)+\dim_{\mathbb F_2}J(\mathbb Q)[2]=1.
\]

4. **The 2-torsion in Sha has dimension two.** The standard 2-Selmer exact sequence
\[
0\longrightarrow J(\mathbb Q)/2J(\mathbb Q)\longrightarrow\operatorname{Sel}^{(2)}(J/\mathbb Q)\longrightarrow G[2]\longrightarrow0
\]
now gives
\[
\dim_{\mathbb F_2}G[2]=3-1=2.
\]

5. **Every element of G[2] is twice an element of G[4].** The J-specific PARI calls `ellrank(J)` and `ellrank(J,10)` both return `[0,2,0,[]]`. As documented in the [official PARI/GP `ellrank` documentation](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank), the third entry is the \(\mathbb F_2\)-dimension of \(G[2]/2G[4]\). Its vanishing gives
\[
G[2]=2G[4].
\]
Choose an \(\mathbb F_2\)-basis \(\alpha_1,\alpha_2\) of G[2]. There exist \(\beta_1,\beta_2\in G[4]\) with \(2\beta_i=\alpha_i\). The two lifts generate a subgroup isomorphic to \((\mathbb Z/4\mathbb Z)^2\): if \(m\beta_1+n\beta_2=0\) with m,n modulo 4, doubling first shows m,n are even by independence of the alpha_i; writing m=2r,n=2s then gives \(r\alpha_1+s\alpha_2=0\), so r,s are even as well. Thus m=n=0 modulo 4.

This proves the theorem.

## Reproducibility and limitations

The exact PARI computation is in `scripts/peschmann_s4_eadoubleprime_pari.gp`. It checks that `#ell2cover(J) == 3`, prints all three basis quartics, and records `ellrank(J)=[0,2,0,[]]` at efforts 0 and 10. The strengthened workflow fails on PARI interpreter diagnostics.

- PARI audit run: https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49164212760
- M-191 rank-zero proof: [M-191](M191_S4_RANK_ZERO_QUARTIC_QUOTIENT_COMPLETE_RATIONAL_POINT_CLASSIFICATION_2026-12-13.md)
- M-196 explicit nonzero Sha[2] torsor: [M-196](M196_D2_EVERYWHERE_LOCAL_TORSOR_SHA2_2026-12-13.md)
- M-197 order-four consequence: [M-197](M197_D2_ORDER_FOUR_SHA_FROM_PARIS_DESCENT_2026-12-13.md)

M-196 supplies one explicit nonzero element of G[2]. M-198 proves there is a second independent element and that both admit order-four lifts, but does not identify a concrete quartic for the second class or either lift. The M-196 class's coordinates in the three-element 2-Selmer basis, and explicit 4-covering models for the lifts, remain open. None of this resolves the perfect-cuboid conjecture globally.


## M-199 cross-reference

M-199 gives a shorter independent derivation of \(\dim_{\mathbb F_2}\Sha(J)[2]=2\) directly from the ellrank(J)=[0,2,0,[]] output, the exact rank-zero isogeny result, and \(\dim J(\mathbb Q)[2]=1\). It also proves the stronger identity \(2\Sha(J)[4]=\Sha(J)[2]\) and compares this filtration with the 2-isogenous curve \(E:y^2=x(x-49)(x-529)\), whose entire 2-primary Sha subgroup is \((\mathbb Z/2\mathbb Z)^2\). See [M-199](M199_ISOGENOUS_SHA_2_DIVISIBILITY_PROFILES_2026-12-13.md).
