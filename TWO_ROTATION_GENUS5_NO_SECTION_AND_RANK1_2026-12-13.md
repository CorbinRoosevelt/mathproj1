# Two-rotation genus-five fibration: no nondegenerate function-field sections and generic Jacobian rank

Date: 2026-12-13

Status: exact function-field result, with finite-field certificates; this is not a proof of the universal E1 obstruction.

## Executive result

Fix one rational Pythagorean rotation and let the second vary. The simultaneous Master-Hit and E1-square conditions define a genus-five curve \(C_r/\mathbb Q(r)\). It has a genus-two quotient \(D_r\), and \(D_r\) has a degree-two map to an elliptic curve
\[
E_r:\quad Y^2=X(X-1)(X-h^2),
\qquad
h=\frac{1+r^2}{1-r^2}.
\]
The elliptic surface \(E_r\to\mathbb P^1_r\) has six fibers of type \(I_4\). Shioda--Tate therefore gives
\[
\operatorname{rank} E_r(\overline{\mathbb Q}(r))=0.
\]
Its rational function-field torsion is exactly \(\mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z\). Pulling those eight torsion points back through \(D_r\to E_r\) gives exactly six rational points:
\[
D_r(\mathbb Q(r))=
\left\{
(0,\pm z/h),\;(\pm1,0),\;(\pm h/z,0)
\right\},
\qquad z=\frac{2r}{1-r^2}.
\]
Every one is degenerate in the original Pythagorean interpretation. Consequently **\(C_r\) has no nondegenerate \(\mathbb Q(r)\)-rational section**.

A separate five-elliptic-factor calculation gives
\[
\operatorname{rank}J(C_r)(\mathbb Q(r))=1,\qquad
\operatorname{rank}J(C_r)(\overline{\mathbb Q}(r))=4.
\]
The generic rank is below the genus. This is a useful input for a relative-Chabauty or specialization attack, but it does not rule out isolated rational points on special fibers.

## 1. The two-rotation model

Write the two primitive Pythagorean triples in normalized form:
\[
x^2+c^2=1,\qquad y^2+d^2=1,
\]
where \(x=V_1/W_1,\ c=U_1/W_1,\ y=V_2/W_2,\ d=U_2/W_2\).

The E1 square and the Master-Hit square are respectively
\[
A^2=d^2+c^2y^2=1-x^2y^2,
\qquad
B^2=x^2d^2+c^2y^2=x^2+y^2-2x^2y^2.
\]
The equality in the first expression uses \(c^2=1-x^2\) and \(d^2=1-y^2\). These are exactly the normalized forms of the E1 and master square conditions; no new square condition is being introduced.

Parametrize the first rotation by
\[
x=\frac{z}{h},\qquad c=\frac1h,\qquad
z=\frac{2r}{1-r^2},\qquad h=\frac{1+r^2}{1-r^2},
\]
so \(h^2=1+z^2\). Put \(\alpha=hA\), \(\beta=hB\). The simultaneous square conditions become
\[
C_r:\qquad
d^2=1-y^2,\quad
\alpha^2=h^2-z^2y^2,\quad
\beta^2=z^2+(1-z^2)y^2.
\tag{1}
\]
A perfect cuboid gives a rational point on a nondegenerate fiber of (1). Conversely, a nondegenerate rational point on (1) gives the corresponding Master-Hit plus E1 square data.

Over \(\overline{\mathbb Q}(r)\), the map \(C_r\to\mathbb P^1_y\) has degree eight. Its six branch points are
\[
y=\pm1,\qquad y=\pm h/z,\qquad
y^2=-z^2/(1-z^2).
\]
They are generically distinct, each with inertia two. Riemann--Hurwitz gives
\[
2g(C_r)-2=8(-2)+6\cdot4=8,
\]
hence \(g(C_r)=5\).

## 2. The genus-two quotient

Set
\[
q=x^2=\frac{z^2}{1+z^2}.
\]
The product
\[
w=\frac{d\alpha\beta}{h^2}
\]
is invariant under the four sign choices in the fiber of (1), and satisfies
\[
D_r:\qquad
w^2=(1-y^2)(1-qy^2)\bigl(q+(1-2q)y^2\bigr).
\tag{2}
\]
This is a genus-two curve. The map \(C_r\to D_r\) has degree four.

There is a degree-two map \(D_r\to E_r\). Put \(t=y^2,\ v=yw\), so
\[
v^2=t(1-t)(1-qt)\bigl(q+(1-2q)t\bigr).
\]
Then set
\[
X=\frac{(q-1)t}{(2q-1)t-q},\qquad
Y=\frac{qv}{\bigl((2q-1)t-q\bigr)^2}.
\]
A direct substitution gives
\[
Y^2=X(X-1)(X-\lambda),\qquad
\lambda=\frac1{1-q}=1+z^2=h^2.
\tag{3}
\]
Thus the genus-two rational-point problem maps to a very particular Legendre elliptic curve.

## 3. The elliptic quotient has function-field rank zero

In terms of \(r\),
\[
\lambda=\frac{(1+r^2)^2}{(1-r^2)^2}.
\]
For the Legendre model (3), the singular fibers occur at
\[
r=0,\ \infty,\ 1,\ -1,\ i,\ -i.
\]
At each place the minimal fiber is \(I_4\): the zeros of \(\lambda\) and \(\lambda-1\) have order two, and the poles of \(\lambda\) have order two. There are no other singular fibers. The elliptic surface has Euler number \(24\), hence is a K3 surface. Its reducible-fiber root lattice is \(A_3^6\), of rank \(18\). Shioda--Tate and \(\rho\le h^{1,1}=20\) give
\[
\operatorname{rank}E_r(\overline{\mathbb Q}(r))
=\rho-2-18\le0.
\]
Therefore the rank is exactly zero, and every point of \(E_r(\mathbb Q(r))\) is torsion.

### Exact torsion subgroup

The curve has full rational two-torsion. Since \(\lambda=h^2\) and \(\lambda-1=z^2\), the point
\[
T=\bigl(h(h+z),\,hz(h+z)\bigr)
\]
is rational and satisfies \(2T=(h^2,0)\). Together with \((0,0)\), it generates a subgroup \(\mathbb Z/4\mathbb Z\times\mathbb Z/2\mathbb Z\) of order eight.

For an upper bound, specialize at \(r=1/2\), where \(\lambda=25/9\). The reductions are good at \(p=7,11\), and direct point counts give
\[
\#E_{\lambda=25/9}(\mathbb F_7)=8,\qquad
\#E_{\lambda=25/9}(\mathbb F_{11})=16.
\]
Prime-to-\(p\) torsion injects under good reduction. The two bounds together force the generic torsion order to divide
\[
\gcd(8\cdot7^a,16\cdot11^b)=8.
\]
Consequently
\[
E_r(\mathbb Q(r))_{\rm tors}
\cong \mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z.
\]
The finite-field counts are reproduced by scripts/two_rotation_finite_field_audit.py.

## 4. Pulling back all torsion points

The map in (3) has
\[
t=\frac{qX}{(2q-1)X-(q-1)}.
\tag{4}
\]
The eight torsion points on \(E_r\) are the identity, the three nonzero two-torsion points, and four order-four points. We test their preimages under (4).

- \(X=0\) gives \(t=0\), hence \(y=0\) and \(w=\pm z/h\).
- \(X=1\) gives \(t=1\), hence \(y=\pm1,\ w=0\).
- \(X=h^2\) gives \(t=1/q\), hence \(y=\pm h/z,\ w=0\).
- The identity has preimages with \(t=q/(2q-1)=-4r^2/(r^4-6r^2+1)\). This is not a square in \(\mathbb Q(r)\): the denominator has simple roots.
- The order-four points have \(X=h(h\pm z)\). Their corresponding \(t\)-coordinates are
\[
t_+=-\frac{2r(1+r^2)}{r^4-2r^3-2r^2-2r+1},\qquad
t_-=\frac{2r(1+r^2)}{r^4+2r^3-2r^2+2r+1}.
\]
Each has valuation one at \(r=0\), so neither is a square in \(\mathbb Q(r)\).

A rational point on \(D_r\) must map to one of these torsion points, and its \(t=y^2\) must be a square. The list above is exhaustive, giving
\[
D_r(\mathbb Q(r))=
\{(0,\pm z/h),(\pm1,0),(\pm h/z,0)\}.
\]
In (1), these are all boundary/degenerate cases: \(y=0\), \(d=0\), or \(\alpha=0\). Since every rational point of \(C_r\) maps to a rational point of \(D_r\), there is no nondegenerate rational section of \(C_r\).

## 5. Five elliptic factors and the generic Jacobian rank

The same curve can be viewed over \(t=y^2\). The resulting \((\mathbb Z/2)^4\)-cover of \(\mathbb P^1_t\) has branch set
\[
\left\{0,1,\frac1q,\frac{q}{2q-1},\infty\right\}.
\]
The five genus-one character quotients give a Kani--Rosen isogeny over \(\mathbb Q(r)\). The branch-cross-ratio and twist calculation is:

| Omitted branch point | Legendre parameter \(\ell\) | Twist squareclass over \(\mathbb Q(z)\) | Over \(\mathbb Q(r)\) |
|---|---:|---:|---:|
| \(0\) | \(z^2\) | \(1\) | \(1\) |
| \(1\) | \(z^4\) | \(-1\) | \(-1\) |
| \(1/q\) | \(z^2\) | \(-1/(1+z^2)\) | \(-1\) |
| \(q/(2q-1)\) | \(1+z^2\) | \(-1/(1+z^2)\) | \(-1\) |
| \(\infty\) | \(1+z^2\) | \(1\) | \(1\) |

Here the final column uses \(1+z^2=h^2\). Thus
\[
J(C_r)\sim
E_{z^2}\times E_{z^2}^{(-1)}
\times E_{1+z^2}\times E_{1+z^2}^{(-1)}
\times E_{z^4}^{(-1)},
\tag{5}
\]
where \(E_\ell\) denotes \(Y^2=X(X-1)(X-\ell)\), and \((-1)\) denotes the constant quadratic twist.

The rank contributions are as follows.

1. \(E_{1+z^2}\) has six \(I_4\) fibers at \(r=0,\infty,\pm1,\pm i\), so its K3 surface has geometric rank zero. Its constant \(-1\) twist has the same geometric rank.
2. \(E_{z^4}\) over \(\overline{\mathbb Q}(z)\) has fibers \(I_8,I_8,I_2,I_2,I_2,I_2\), so its K3 surface has geometric rank zero. The quadratic extension \(\overline{\mathbb Q}(r)/\overline{\mathbb Q}(z)\) has discriminant \(1+z^2\). The twist by \(1+z^2\) has fibers \(I_8^2,I_2^2,(I_2^*)^2\); its Euler number is \(36\), \(h^{1,1}=30\), and its root lattice has rank \(28\). Shioda--Tate again gives rank zero. Hence \(E_{z^4}\) remains rank zero over \(\overline{\mathbb Q}(r)\).
3. \(E_{z^2}\) over \(\overline{\mathbb Q}(r)\) has fibers \(I_4^4 I_2^4\), so its K3 rank is at most two. It has two independent sections
\[
R=(1+z^2,zh),\qquad P=(-1,\sqrt{-2}\,h).
\]
At \(z=2\), choose reductions with \(h^2=5\). At \(p=11,41\), the reductions of \(P\) have orders \(8,12\), and those of \(R\) have orders \(4,3\), respectively. Prime-to-\(p\) torsion specialization shows both sections are nontorsion. The automorphism \(\sqrt{-2}\mapsto-\sqrt{-2}\) fixes \(R\) and sends \(P\) to \(-P\), so they are independent. Thus the geometric rank is exactly two, with Galois representation \(1\oplus\chi_{-2}\). It follows that \(E_{z^2}(\mathbb Q(r))\) has rank one and its constant \(-1\) twist has rank zero.

Combining these contributions in (5) gives
\[
\boxed{\operatorname{rank}J(C_r)(\mathbb Q(r))=1,\qquad
\operatorname{rank}J(C_r)(\overline{\mathbb Q}(r))=4.}
\]
The section and specialization checks are reproduced in the companion audit script. The rank-zero elliptic quotient used in Sections 3--4 is the main input to the no-section theorem; the full five-factor calculation is a structural strengthening.

## 6. Prior-art boundary and limitations

- The repository's docs/26_finite_length_routes.md studies a different genus-five family \(C_T\), with its own five elliptic factors and function-field rank calculation. The branch set and Legendre parameters above are not obtained from that model by the naive identification \(\kappa=2z/(1+z^2)\); their displayed \(j\)-functions differ.
- The AMRAL Radical-FDRS R4/R5--R7 line studies a fixed-\(n\) Twin-\(\Psi\) genus-five fiber and also has a five-elliptic decomposition. The quotient \(E_{1+z^2}\) is in fact the same \(E_f(n^2)\) elliptic family after \(z=2n/(1-n^2)\): the \(c_4,c_6\) ratios are \(d^2,d^3\) with \(d=1/[9(1-n^2)^2]\), a rational square. The other two displayed factor families do not match the R4 \(E_0,E_-\) factors by the same-parameter \(j\)-identification checked here. A complete birational/isogeny comparison remains open; in particular, \(D_r\) has not been identified with the canonical genus-two quotient \(G_n\) of R6/R7. R5--R7 explicitly state that they do not classify \(G_n(\mathbb Q)\). No priority claim is made for five-factor splitting as a phenomenon.
- Ando's genus-five/Prym fibration is another relevant prior route. No birational identification with (1) has been established.
- The result is about \(\mathbb Q(r)\)-rational sections. It does **not** show that every rational specialization \(r=r_0\) has only degenerate points. Specialized elliptic ranks can jump, and a perfect cuboid would give a point on one special fiber, not a section over the function field. The universal E1 obstruction remains open.


## 8. Exact specialization criterion on the elliptic quotient

The inverse of the degree-two map in Section 2 gives
[
t=y^2=rac{qX}{(2q-1)X+1-q}.
]
For a rational specialization (rinmathbb Qsetminus{0,pm1}), substitute
[
q=rac{4r^2}{(1+r^2)^2}
]
to obtain
[
t=rac{4r^2X}{(1-r^2)^2-(r^4-6r^2+1)X}.
]
The prefactor (4r^2) is a rational square. Therefore, away from the exceptional points where the displayed numerator or denominator vanishes, a rational point ((X,Y)) on
[
E_r:quad Y^2=X(X-1)(X-h^2)
]
lifts to a rational point of (D_r) precisely when
[
oxed{
Xigl((1-r^2)^2-(r^4-6r^2+1)Xigr)
	ext{ is a rational square.}
}
]
Indeed, this is equivalent to (t) being a square; once (y^2=t) is chosen, the inverse birational formula recovers (winmathbb Q). The branch/degenerate cases must be checked separately and are exactly the cases already listed in Section 4.

This turns the specialization problem into a concrete arithmetic filter on (E_r(mathbb Q)): non-torsion points are not automatically relevant; their (X)-coordinates must satisfy this additional square condition. It does not prove that no such point exists. A practical next step is to combine a rigorous Mordell--Weil computation for selected (r) with this square-class test, then determine whether the resulting pattern admits a uniform descent or sieve.


## 9. Next mathematical target

The new bottleneck is now sharply stated: control the exceptional rational specializations of the rank-zero elliptic quotient \(E_r\), or use the rank-one generic Jacobian and the explicit torsion-preimage description to build a relative Chabauty argument uniform in \(r\). First test whether a specialization can produce a nondegenerate point on \(D_{r_0}\); do not infer a uniform result from the generic rank calculation.


## 10. M-205: uniform specialization exclusion for the identity torsion point

The generic identity-preimage coordinate is
[
t=\frac{q}{2q-1}
=-\frac{4r^2}{r^4-6r^2+1}.
]
The fact that this is not a square in \(\mathbb Q(r)\) does not alone exclude square specializations. M-205 proves the stronger statement that it is not a rational square for **any** (r\in\mathbb Q\setminus\{0,\pm1\}). The proof reduces the exceptional-square condition to the quartic (S^2=T^4+6T^2+1), whose Jacobian is the rank-zero curve (Y^2=X(X-1)(X-2)), and then determines its rational points. See [M-205](M205_UNIFORM_IDENTITY_TORSION_SPECIALIZATION_EXCLUSION_2026-12-13.md).

M-205 closes the identity-torsion branch uniformly over all nondegenerate rational specializations. M-207 now closes the remaining torsion branches uniformly: the three nonzero 2-torsion points have only degenerate preimages, and neither order-four point has a rational preimage on any nondegenerate rational specialization. Thus every rational point on a nondegenerate specialized genus-two quotient, if one exists, must map to a non-torsion point of the specialized elliptic quotient. Non-torsion points on rank-jumping fibers remain open.
