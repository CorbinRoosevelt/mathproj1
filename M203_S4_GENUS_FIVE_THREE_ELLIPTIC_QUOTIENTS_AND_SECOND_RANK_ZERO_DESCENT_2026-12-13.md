# M-203 — a second rank-zero elliptic quotient of the s=4 genus-five fibre

**Date:** 2026-12-13  
**Status:** exact algebraic quotient and 2-isogeny; independent rational-point classification route, conditional only on the already proved rank-zero input for \(E_A''\), not on BSD.

## Theorem

Let
\[
C:\quad \alpha^2=h^4+2ch^2+1,\qquad
\beta^2=h^4-2ch^2+1,\qquad c=\frac{161}{289},
\]
be the smooth projective genus-five curve from M-191. Define the involution
\[
\iota(h,\alpha,\beta)=
\left(-\frac1h,-\frac{\alpha}{h^2},-\frac{\beta}{h^2}\right).
\]
Its quotient \(D=C/\langle\iota\rangle\) is the genus-one quartic
\[
\boxed{D:\quad y^2=q^4-8q^2+16c^2.}
\tag{1}
\]
The Jacobian of \(D\) is the elliptic curve
\[
E_D:\quad Y^2=X(X+1024)(X+3600),
\tag{2}
\]
which is 2-isogenous to Peschmann's \(E_A''\) factor
\[
E_A'':\quad y^2=x(x-49)(x-529).
\]
Consequently \(D(\mathbb Q)\) has exactly eight points. Every one of these eight points has exactly two rational preimages on \(C\). Thus this gives a second proof of the M-191 classification:
\[
\boxed{\#C(\mathbb Q)=16.}
\]

This route uses the rank-zero result for \(E_A''\), rather than the separate minus-quartic rank-zero curve used in the original M-191 proof.

## 1. The quotient map

The involution \(\iota\) has fixed points precisely above \(h=\pm i\). At these values
\[
\alpha^2=2-2c=(16/17)^2,\qquad
\beta^2=2+2c=(30/17)^2,
\]
so there are eight geometric fixed points. Riemann–Hurwitz gives
\[
2g(C)-2=2(2g(D)-2)+8,
\]
hence \(g(D)=1\).

The following functions are invariant under \(\iota\):
\[
u=h-h^{-1},\qquad a=\alpha/h,\qquad b=\beta/h.
\]
They satisfy
\[
a^2=u^2+2+2c,\qquad b^2=u^2+2-2c.
\]
Put \(q=a+b\) and \(r=a-b\). Then
\[
qr=a^2-b^2=4c,\qquad
q^2+r^2=2(a^2+b^2)=4u^2+8.
\]
Eliminating \(r\) gives
\[
4q^2u^2=q^4-8q^2+16c^2.
\]
With \(y=2qu\), this is exactly (1). The function field of (1) is the fixed field of \(\iota\), so \(C\to D\) has degree two.

## 2. The Jacobian and its 2-isogeny

For the quartic (1), on the dense open set \(q\ne0\), set
\[
Z=\frac{y+4c}{q^2},\qquad W=q(Z^2-1).
\]
Substitution gives
\[
W^2=8(cZ-1)(Z^2-1).
\]
Now put \(x=8cZ\), \(Y=8cW\). The resulting Weierstrass model is
\[
Y^2=x^3-8x^2-64c^2x+512c^2
=(x-8)(x-8c)(x+8c).
\]
Since \(c=161/289\), the change
\[
X=289(x-8),\qquad Y_D=4913Y
\]
takes this curve to (2). Thus (2) is a model of \(\operatorname{Jac}(D)\); \(D\) has rational points, so it is also isomorphic to its Jacobian over \(\mathbb Q\).

For \(E_A'':y^2=x^3-578x^2+25921x\), the standard 2-isogeny with kernel \((0,0)\) has target
\[
y^2=x^3+1156x^2+230400x
=x(x+256)(x+900).
\]
The scaling \(X=4x,\ Y_D=8y\) gives exactly (2). Hence \(E_D\) is 2-isogenous to \(E_A''\), and has rank zero by the independently established rank-zero result for \(E_A''\).

## 3. Exactly eight rational points on \(D\)

The four roots of the quartic are
\[
q=\pm\frac{14}{17},\qquad q=\pm\frac{46}{17},
\]
because
\[
q^4-8q^2+16c^2
=\left(q^2-\frac{196}{289}\right)
 \left(q^2-\frac{2116}{289}\right).
\]
There are also the two rational points \(q=0,\ y=\pm4c\), and the two rational points at infinity. Thus \(D\) has at least eight rational points.

Equivalently, on (2) the points
\[
O,\ (0,0),\ (-1024,0),\ (-3600,0),\
(1920,\pm176640),\ (-1920,\pm53760)
\]
give the expected order-eight torsion subgroup; in particular
\[
2(1920,176640)=(0,0)
\]
in the elliptic-curve group law, so there is rational 4-torsion. More directly, the full 2-torsion together with this point generates eight distinct points.

The discriminant of (2) is supported only at \(2,3,5,7,23\), so 11 and 13 are good primes. Exact finite-field counts give
\[
\#E_D(\mathbb F_{11})=8,\qquad
\#E_D(\mathbb F_{13})=16.
\]
Since the rank is zero, reduction bounds the rational torsion subgroup by 8: for primes other than 11 and 13 its primary part divides \(\gcd(8,16)=8\), while the 11- and 13-primary parts are ruled out by the other reduction. Therefore
\[
D(\mathbb Q)\simeq E_D(\mathbb Q)\simeq
\mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z
\]
and \(\#D(\mathbb Q)=8\).

## 4. All eight points lift twice

The degree-two map \(C\to D\) is
\[
q=\frac{\alpha+\beta}{h},\qquad
y=2q\left(h-\frac1h\right).
\]
The eight rational points on \(D\) are all in its image on rational points:

- The four points \((q,y)=(\pm14/17,0),(\pm46/17,0)\) are images of points above \(h=1\) and \(h=-1\). For \(h=1\), \(\alpha=\pm30/17\), \(\beta=\pm16/17\); the sign choices give the four values of \(q\). Applying \(\iota\) gives the second rational point in each fibre above \(h=-1\).
- The two points \((0,\pm4c)\) and the two points at infinity are the images of the four points above \(h=0\) and the four points above \(h=\infty\). When the two signs of \(\alpha,\beta\) are opposite, the limiting image is \((0,\pm4c)\); when they agree, it is one of the two points at infinity. The involution pairs the \(h=0\) and \(h=\infty\) preimages.

The branch points of \(C\to D\) lie above \(h=\pm i\), so none is rational. Each of the eight rational points of \(D\) has the two rational preimages just described. There can be no other rational point of \(C\), since every rational point maps to \(D(\mathbb Q)\). Hence \(\#C(\mathbb Q)=16\), independently recovering M-191.

## 5. Relation to Peschmann's genus-five covering strategy

Peschmann's Paper 1, §10, constructs a genus-five double cover \(C_{T_4}\to E_A\) using the rational 4-torsion translation function \(f(P+T_4)/f(P)\). M-203 does **not** identify \(C\) with that \(C_{T_4}\): its quotient \(D\) is 2-isogenous to \(E_A''\), and the displayed quotient map is not the \(C_{T_4}\to E_A\) map. What M-203 adds is a further explicit genus-one quotient of the M-191 fibre product, directly linked by a 2-isogeny to the \(E_A''\) factor in Peschmann's genus-three decomposition. This may be useful when comparing Prym and covering constructions, but no abstract isomorphism with \(C_{T_4}\) is claimed.

## Reproducibility

The exact quotient identities, quartic factorization, Weierstrass transformation, 2-isogeny coefficients, good-reduction counts, and order-four point are checked in scripts/m191_s4_rank_zero_quartic_audit.py. The exact-arithmetic audit passed in [GitHub Actions run 49183703427](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49183703427). The underlying rank-zero input for \(E_A''\) is checked in scripts/peschmann_s4_eadoubleprime_pari.gp.

Scope: this is an independent proof of the same fixed-fibre rational-point classification, not a global perfect-cuboid result.


## 6. The full three-quotient pattern

The same genus-five curve has two further involutions with genus-one quotients. This is the useful structural point: at the specialization \(c=161/289\), there are three degree-two maps from \(C\) to genus-one curves \(D_\sigma,D_\tau,D_\iota\), and each quotient is itself 2-isogenous to one of Peschmann's three elliptic quotients \(E_A,E_A',E_A''\).

### Quotient by \(\sigma:(h,\alpha,\beta)\mapsto(-h,\alpha,\beta)\)

The fixed points lie above \(h=0,\infty\), eight in total. Put
\[
t=h^2,\quad q=\alpha+\beta,\quad r=\alpha-\beta.
\]
Then \(qr=4ct\) and \(q^2+r^2=4(t^2+1)\). Eliminating \(t,r\), with \(y_\sigma=r(q^2-4c^2)/(2c)\), gives
\[
D_\sigma:\quad y_\sigma^2=(q^2-4)(q^2-4c^2).
\]
The map
\[
D_\sigma\longrightarrow E_A:\quad
t=\frac{qr}{4c},\qquad w=\alpha\beta=\frac{q^2-r^2}{4}
\]
has degree two, where \(E_A:w^2=t^4+A t^2+1\), \(A=2-4c^2\). Since both curves have rational points, this is a rational 2-isogeny after choosing origins.

### Quotient by \(\tau:(h,\alpha,\beta)\mapsto(1/h,\alpha/h^2,\beta/h^2)\)

The fixed points lie above \(h=\pm1\), eight in total. Put
\[
u=h+h^{-1},\quad a=\alpha/h,\quad b=\beta/h,\quad q=a+b,\quad r=a-b.
\]
Then \(a^2=u^2+2c-2\), \(b^2=u^2-2c-2\), \(qr=4c\), and \(q^2+r^2=4u^2-8\). With \(y_\tau=2qu\),
\[
D_\tau:\quad y_\tau^2=q^4+8q^2+16c^2.
\]
The degree-two map to Peschmann's
\[
E_A':\quad w^2=u^4-4u^2+(A+2)
\]
is \(u=y_\tau/(2q)\), \(w=ab=(q^2-r^2)/4\).

### Quotient by \(\iota\)

This is the quotient already used in the theorem. Its model is
\[
D_\iota:\quad y_\iota^2=q^4-8q^2+16c^2,
\]
and its degree-two map to
\[
E_A'':\quad w^2=u^4+4u^2+(A+2)
\]
is \(u=y_\iota/(2q)\), \(w=ab=(q^2-r^2)/4\).

The exact quartic \(j\)-invariants are
\[
j(D_\sigma)=
\frac{13350979617415439280823624321}{363628103290905600000000},
\]
\[
j(D_\tau)=j(D_\iota)=
\frac{65553197996161}{20996010000}.
\]
These values are independently checked in the M-191 exact-arithmetic audit. In particular, the three quotient maps are not guesses based on matching \(j\)-invariants: the maps themselves have degree two, and their rational points make them 2-isogenies. The \(j\)-invariants are a consistency check against the explicit 2-isogenous targets.

Thus the M-191 genus-five fibre product carries three explicit degree-two elliptic quotients, each sitting one 2-isogeny away from one of Peschmann's three elliptic factors. This gives a concrete bridge between the genus-five fibre-product model and the elliptic quotient decomposition of the genus-three Peschmann curve. It still does not identify this curve with the separate \(C_{T_4}\to E_A\) cover of Paper 1, §10.
