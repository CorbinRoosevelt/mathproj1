# M-214 — fixed edge/body-diagonal ratio \(7/25\)

## Status and scope

This is a fixed-ratio result only; it does not address arbitrary ratios or the unrestricted perfect-cuboid problem.

The user has replayed the Mordell–Weil and CPS commands in Magma V2.30-1 in this conversation; verbatim outputs are archived in `M214_FIXED_7_25_MAGMA_TRANSCRIPT_2026-12-14.md`. This is a user-run reproduction, not an independent maintainer run. It reports a certified full Mordell–Weil group for
\[
E:\quad Y^2=X(X-49)(X+625)
\]
with \(E(\mathbb Q)\cong\mathbb Z\oplus(\mathbb Z/2)^2\) and free generator \(P=(-175,4200)\). That output was supplied by the user and has not been independently rerun in this session. The exact rational height arithmetic and bounded point-pair search have been independently checked in the companion Python audit. The evidence status is **user-replayed; independent maintainer replay pending**. The Magma transcript records the user's actual run; this repository audit has checked the mathematics and exact-rational companion code but has not itself executed Magma.

## 1. Geometric reduction

Normalize the space diagonal to \(1\), and let the perpendicular lengths be \(7/25,b,c\), with nonzero rational \(b,c\). Put \(x=25b,\ y=25c\). Then
\[
x^2+y^2=576.
\]
The two face diagonals involving \(7/25\), after multiplication by \(25\), are rational exactly when
\[
p^2=x^2+49,\qquad q^2=y^2+49
\]
for rational \(p,q\). Adding gives
\[
p^2+q^2=674.
\]
Conversely these equations give all three rational face diagonals, the remaining one being \(24/25\) (its scaled value is \(24\)).

Choose signs \(p>0,q<0\). Since \(x,y\ne0\), \(p>7,q<-7\).

## 2. Circle parameter and quartics

Parametrize \(p^2+q^2=674\) by
\[
p=\frac{25t^2-14t-25}{1+t^2},\qquad
q=\frac{7-50t-7t^2}{1+t^2}.
\]
Since
\[
p-7=\frac{2(9t-16)(t+1)}{1+t^2},\qquad
q+7=\frac{2(7-25t)}{1+t^2},
\]
the chosen arc \(p>7,q<-7\) is exactly \(t>16/9\). Set
\[
r=t,\qquad u=\frac{y(1+r^2)}2,\qquad v=\frac{x(1+r^2)}2.
\]
Direct substitution gives
\[
u^2=r(25r-7)(7r+25), \tag{2.1}
\]
\[
v^2=(r^2-1)(16r+9)(9r-16), \tag{2.2}
\]
with \(r\in\mathbb Q,\ r>16/9\). These substitutions are reversible on the admissible arc.

## 3. Two linked points on an elliptic curve

From (2.1), set \(X=175r,\ Y=175u\). Then
\[
E:\quad Y^2=X(X-49)(X+625)=X^3+576X^2-30625X.
\]
Thus a solution gives \(R\in E(\mathbb Q)\) with
\[
X=x(R)>\frac{2800}{9}. \tag{3.1}
\]
From (2.2), set
\[
X_2=-175\frac{r+1}{r-1},\qquad
Y_2=\frac{350v}{(r-1)^2}.
\]
Direct substitution gives \(Y_2^2=X_2(X_2-49)(X_2+625)\). Since \(X=175r\),
\[
x(S)=f(X),\qquad f(X)=-175\frac{X+175}{X-175}. \tag{3.2}
\]
Every original configuration therefore yields \(R,S\in E(\mathbb Q)\) satisfying (3.1)–(3.2).

## 4. Full Mordell–Weil certificate

The submitted Magma V2.30-1 computation is
~~~magma
E := EllipticCurve([0, 576, 0, -30625, 0]);
P := E![-175, 4200, 1];
G, mp, rankKnown, groupKnown := MordellWeilGroup(E : Effort := 2);
G;
rankKnown;
groupKnown;
Generators(E);
L, U := CPSHeightBounds(E);
~~~

The user-reported output is
~~~text
Abelian Group isomorphic to Z/2 + Z/2 + Z
Relations: 2*G.1 = 0, 2*G.2 = 0
Rank is certified: true
Full Mordell-Weil group is certified: true
Generators: [(49 : 0 : 1), (0 : 0 : 1), (-175 : 4200 : 1)]
~~~
Thus, if reproduced,
\[
E(\mathbb Q)=\mathbb ZP\oplus E(\mathbb Q)[2],\quad P=(-175,4200),
\]
\[
E(\mathbb Q)[2]=\{O,(0,0),(49,0),(-625,0)\}. \tag{4.1}
\]
Magma documents the first Boolean as certification of the rank and the second as certification that the returned group is the full Mordell–Weil group ([Magma V2.30-1 handbook, Mordell–Weil groups](https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/mordell-weil.html)).

The reported CPS height bounds on this model are
\[
L=-6.88640306691676866640144668220,\quad
U=8.42140102937966757126792074795,
\]
so we use \(L>-6.887,\ U<8.422\). Magma defines these as bounds for \(h(x(Q))-\widehat h(Q)\); ([height-difference and CPS bounds documentation](https://magma.maths.usyd.edu.au/magma/handbook/text/1568)).

## 5. Height bound on the generator indices

For \(z=a/b\) in lowest terms let \(h(z)=\log\max(|a|,|b|)\). The fractional-linear map \(f\) in (3.2) is represented by
\[
M=\begin{pmatrix}-175&-30625\\1&-175\end{pmatrix},
\]
and its inverse, up to scale, by
\[
\begin{pmatrix}-175&30625\\-1&-175\end{pmatrix}.
\]
Both have maximum absolute row sum \(30800\), hence
\[
|h(f(z))-h(z)|\le\log(30800)<10.336. \tag{5.1}
\]
The last inequality is checked by an exact rational Taylor lower bound in the audit script.

Write \(R=nP+T_1,\ S=mP+T_2\), with \(T_i\in E(\mathbb Q)[2]\). Then
\[
\widehat h(R)=n^2\widehat h(P),\qquad
\widehat h(S)=m^2\widehat h(P).
\]
The CPS bounds and (5.1) give
\[
|n^2-m^2|\widehat h(P)
\le\log(30800)+(U-L)<10.336+8.422+6.887=25.645. \tag{5.2}
\]

For a rational lower bound on \(\widehat h(P)\), exact rational group-law arithmetic shows that the maximum of the numerator and denominator of \(x(256P)\) has \(45\,729\) decimal digits. Thus
\[
h(x(256P))>45\,728\log 10>45\,728(2.302).
\]
The inequality \(\log10>2.302\) is proved in the audit script by an exact rational upper bound on the exponential Taylor tail. Since \(U<8.422\) and \(\widehat h(256P)=65\,536\widehat h(P)\),
\[
\widehat h(P)>
\frac{45\,728(2.302)-8.422}{65\,536}
>1.606. \tag{5.3}
\]
The final rational inequality is checked exactly in the audit script.

Combining (5.2)–(5.3),
\[
|n^2-m^2|<\frac{25.645}{1.606}<16,
\]
so the integer \(|n^2-m^2|\le15\). If \(|n|\ne|m|\) and \(k=\max(|n|,|m|)\), then
\[
|n^2-m^2|\ge k^2-(k-1)^2=2k-1,
\]
hence
\[
|n|\ne|m|\ \Longrightarrow\ |n|,|m|\le8. \tag{5.4}
\]

## 6. Equal-absolute-index case

If \(|n|=|m|\), then \(R,S\) differ, up to sign, by a rational 2-torsion point. Translation by the four points in (4.1) gives
\[
\begin{array}{c|c}
T&x(R+T)\\ \hline
O&X\\
(0,0)&-30625/X\\
(49,0)&49(X+625)/(X-49)\\
(-625,0)&-625(X-49)/(X+625).
\end{array}
\]
Equating these with \(f(X)\) yields \(X^2+30625=0\) for \(T=O,(0,0)\), and
\[
8X^2+1575X-245000=0,\qquad
9X^2-5600X-275625=0
\]
for the other two translations. The first equation has no rational root. The latter discriminants are
\[
175^2\cdot337,\qquad4\cdot175^2\cdot337,
\]
not rational squares. Thus \(|n|=|m|\) is impossible.

## 7. Exact finite search

By (5.4) and §6, only \(-8\le n,m\le8,\ |n|\ne|m|\), and the 16 ordered torsion pairs remain: \(256\cdot16=4096\) bounded configurations.

The Magma companion script checks these with exact rational point arithmetic. The independent Python Fraction implementation scans all 4096 configurations, applies \(x(R)>2800/9\), performs 826 remaining finite-point \(x\)-coordinate comparisons, and finds no equality \(x(S)=f(x(R))\). It also checks the discriminants, exponential-series bounds, the 45,729-digit height computation, and the index bound. No floating-point arithmetic is used.

## 8. Conclusion and reproducibility boundary

Every rational configuration with lengths \(7/25,b,c\), rational \(b,c\ne0\), rational face diagonals, and space diagonal \(1\) would give \(R,S\) satisfying (3.1)–(3.2). Conditional on the reported full Mordell–Weil certificate being correct, §§5–7 rule out every such pair. This excludes the fixed ratio \(7/25\).

**Evidence boundary:** the rational reductions, exact height arithmetic after the reported CPS bounds, torsion algebra, and finite enumeration are independently checked in Python. The full Mordell–Weil flags and CPS outputs have now been replayed by the user in Magma V2.30-1 and archived verbatim; they have not been independently rerun by the repository maintainer. Do not remove this qualification until the Magma script has been run and its complete output archived.

This is a fixed-ratio exclusion only; it does not solve the unrestricted perfect-cuboid problem.
