# A rho-coordinate model of the full 5/13 genus-nine cover

This note records an exact birational identification that clarifies the status of the simultaneous square conditions. The pair of curves
\[
D:\quad z^2=(\rho^2-5184)^4+18720^2\rho^4,
\]
\[
D_0:\quad z_0^2=(\rho^2-1024)(\rho^2-26244)
\]
does not merely give two necessary tests on a smaller quotient. Their fiber product over the \(\rho\)-line is birational to the full genus-nine curve \(X_9\) already constructed in [the full-cover note](5_13_FULL_COVER_E0_AND_GENUS5.md).

## 1. The original X9 model

Recall
\[
X_9:\quad y^2=f(x),\qquad W^2=H(x),
\]
where
\[
f(x)=x(x+4225)(x+9409),
\]
\[
H(x)=((x+4225)^2+4680^2)^4+18720^2f(x)^2.
\]
Put \(c=6305^2=4225\cdot9409\) and
\[
\tau=x+\frac{c}{x}+13634.
\]
The elementary identities
\[
f(x)=x^2\tau,
\qquad
(x+4225)^2+4680^2=x(\tau-5184)
\]
give
\[
H(x)=x^4\big((\tau-5184)^4+18720^2\tau^2\big).
\]
Also
\[
\left(x-\frac c x\right)^2
=\left(x+\frac c x\right)^2-4c
=(\tau-1024)(\tau-26244).
\]

## 2. Map from X9 to the simultaneous D,D0 cover

On the dense open set \(x\ne0\), define
\[
\boxed{
\rho=-\frac yx,\qquad z=\frac W{x^2},\qquad z_0=x-\frac c x.
}
\]
Since \(y^2=f=x^2\tau\), we have \(\rho^2=\tau\). The identity for \(H\) gives
\[
z^2=\frac{W^2}{x^4}
=(\tau-5184)^4+18720^2\tau^2
=(\rho^2-5184)^4+18720^2\rho^4.
\]
The last displayed identity above gives
\[
z_0^2=(\rho^2-1024)(\rho^2-26244).
\]
Thus every point of \(X_9\) maps to the simultaneous D,D0 fiber product.

## 3. Inverse map

Conversely, suppose \((\rho,z,z_0)\) satisfies both quartics. Set
\[
\boxed{
x=\frac{\rho^2-13634+z_0}{2},\qquad
y=-x\rho,qquad W=x^2z.
}
\]
The D0 equation is exactly the discriminant identity ensuring
\[
x+\frac c x=\rho^2-13634.
\]
Consequently \(f(x)=x^2\rho^2=y^2\), and the identity
\(H(x)=x^4Q(\rho^2)\) gives \(H(x)=W^2\). The two maps are inverse on dense open sets, hence birational.

The genus is nine: D is a genus-three hyperelliptic curve, D0 is genus one, and their branch loci on the rho-line are disjoint. Equivalently this is the previously constructed genus-nine X9. The accompanying exact script checks the constant identities and both maps at boundary points.

## 4. The original real branch

For an original positive 5/13 solution, the known interval is
\[
-9409<x<-6305,\qquad y>0,\quad W>0.
\]
Under the map above this becomes
\[
\boxed{0<\rho<32,\qquad z>0,\qquad z_0<0.}
\]
Conversely, the inverse map with these signs selects the same real x-branch. The primitive gcd and forced-support condition
\[
11134893\mid UV
\]
must still be imposed; the birational equivalence does not by itself prove that every rational point in this real region comes from a primitive integer solution.

This corrects the earlier phrasing that one must first solve the simultaneous D,D0 problem and then separately test a lift to X9: **the simultaneous D,D0 fiber product already is X9 birationally.** The remaining arithmetic task is to determine its rational points in the specified sign/interval region and impose the original primitive/support constraints.

## 5. Why the D0 rank-one result is useful but insufficient

The D0 curve is birational to the rank-one elliptic curve
\[
G:\quad y^2=(x-6305)(x+3104)(x-2080),
\]
and the interval \(0<\rho<32\) corresponds to \(x>12610\). Since G has a non-torsion rational point, D0 has infinitely many rational points in the interval. The genus-three D condition is therefore essential; D0 alone cannot reduce the search to finitely many points.

The first explicit in-interval multiple of the non-torsion point found in the companion audit is rejected by the D condition modulo 43. That is a local sieve example, not a proof for all points.

Exact checks: [rho-model map script](scripts/5_13_X9_rho_fiber_product_map.py), [D0 group model and point audit](5_13_D0_EXPLICIT_NONTORSION_POINT.md).


## 6. Quotient decomposition of the rho-model

The curve D has two commuting involutions
\[
\alpha:(\rho,z)\mapsto(-\rho,z),\qquad
\beta:(\rho,z)\mapsto(-\rho,-z).
\]
Their quotient curves are
\[
D/\langle\alpha\rangle:\quad Z^2=Q(t),\quad t=\rho^2,
\]
a genus-one quartic with a rational point at \((t,Z)=(0,5184^2)\), and
\[
D/\langle\beta\rangle:\quad v^2=tQ(t),\quad t=\rho^2,\ v=\rho z,
\]
which is exactly the genus-two curve \(C_2\). The product \(\alpha\beta\) is the hyperelliptic involution, with quotient \(\mathbb P^1\). The V4 quotient decomposition therefore gives
\[
J(D)\sim E_Q\times J(C_2),\qquad E_Q:\ Z^2=Q(t).
\]
The quartic \(Q(t)=(t-5184)^4+18720^2t^2\) is squarefree; its discriminant is
\[
2^{68}3^{32}5^6 13^6 97^2.
\]
The exact 2-isogeny descent in [the rank-four note](5_13_D_GENUS3_JACOBIAN_RANK4.md) proves \(\operatorname{rank}E_Q(\mathbb Q)=1\). Together with the exact \(\operatorname{rank}J(C_2)(\mathbb Q)=3\), this gives
\[
\boxed{\operatorname{rank}J(D)(\mathbb Q)=4.}
\]
Since \(g(D)=3\), ordinary Chabauty on D is unavailable.

The sign changes of \(z,z_0\) on the full fiber product also give an alternative V4 quotient decomposition of \(X_9\). The third quotient is the genus-five curve
\[
C_{5,\rho}:\quad \eta^2=Q(\rho^2)(\rho^2-1024)(\rho^2-26244),
\qquad \eta=zz_0.
\]
Thus
\[
J(X_9)\sim J(D)\times J(D_0)\times J(C_{5,\rho}).
\]
The genus-five factor further splits. Its involution \((\rho,\eta)\mapsto(-\rho,\eta)\) has quotient
\[
G_2:\eta^2=Q(t)R(t),\qquad t=\rho^2,
\]
and the composition with the hyperelliptic involution has quotient
\[
G_3:v^2=tQ(t)R(t),\qquad v=\rho\eta.
\]
Thus \(J(C_{5,\rho})\sim J(G_2)\times J(G_3)\).

The reciprocal involutions give:
- \(J(G_2)\sim E_{130}\times E_-\), with \(\operatorname{rank}E_{130}=2\) by the corrected 2-isogeny descent and \(E_-\) equal to the rank-one \(E_+\) factor of \(C_2\). Hence \(\operatorname{rank}J(G_2)=3\).
- \(J(G_3)\sim E_3\times J(H)\), where \(E_3:y^2=x^3+33800x^2+636048400x\) has exact rank 1 and
\[
H:\omega^2=X(X+20736)(X-16900)(X^2+18720^2).
\]
The genus-two curve H has two elliptic quotient maps, both Q-isomorphic to \(E_H:y^2=x(x-25)(x+144)\). An exact 2-isogeny descent proves \(\operatorname{rank}E_H=0\), so \(J(H)\sim E_H^2\) has rank 0. Thus \(\operatorname{rank}J(G_3)=1\).

Consequently
\[
\operatorname{rank}J(C_{5,\rho})=3+1=4
\]
and, since \(\operatorname{rank}J(D)=4\) and \(\operatorname{rank}J(D_0)=1\),
\[
\boxed{\operatorname{rank}J(X_9)(\mathbb Q)=4+1+4=9.}
\]
This equals \(g(X_9)=9\), so ordinary Chabauty on \(X_9\) is unavailable. The exact rank decompositions are recorded in [the genus-five quotient note](5_13_GENUS5_QUOTIENT_RANK_FLOOR.md), [the corrected \(E_{130}\) descent](scripts/5_13_G2_elliptic_quotient_rank2.py), [the \(E_3\) descent](scripts/5_13_G3_elliptic_quotient.py), and [the \(H\) rank-zero descent](scripts/5_13_H2_rankzero_and_G3_points.py). The final 5/13 obstruction is in [FIXED_RATIO_5_13_IMPOSSIBILITY.md](../FIXED_RATIO_5_13_IMPOSSIBILITY.md). No identification of \(C_{5,\rho}\) with the previously displayed \(x\)-model \(C_5\) is asserted here.