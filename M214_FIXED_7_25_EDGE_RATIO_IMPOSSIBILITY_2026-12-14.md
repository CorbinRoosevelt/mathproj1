# M-214 — fixed edge/body-diagonal ratio \(7/25\)

## Status and scope

This is a fixed-ratio result only; it does not address arbitrary ratios or the unrestricted perfect-cuboid problem.

**Status: proved impossible for the fixed ratio \(7/25\), without Magma.** The
full Mordell–Weil basis is certified by SageMath 10.10's mwrank library with
database lookup disabled; an explicit 2-Selmer calculation proves the rank
bound independently; and the height reduction and finite search use exact
rational arithmetic. The successful reproducible run is
[GitHub Actions job 50130650189](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50130650189).
This excludes only the fixed ratio \(7/25\), not arbitrary ratios or the
unrestricted perfect-cuboid problem. The older Magma transcript is retained
as historical material and is not used below.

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

## 4. Exact 2-Selmer descent: rank one without Magma

The rank of \(E\) is exactly one by an explicit 2-descent. A complete
squareclass calculation, including local tests at \(2,5,7,337\), is given in
[the standalone 2-Selmer proof](research/7_25_TWO_SELMER_DESCENT.md) and
implemented by the standard-library script
**research/scripts/7_25_two_selmer_exact.py**.

In brief, the three squareclass parameters are supported on
\(\{2,5,7,337\}\). There are 64 signed squarefree triples with square product.
A primitive-solubility sieve modulo \(2^6,5^2,7^2,337\) leaves exactly eight;
explicit rational covering points show all eight are globally soluble. Every
other candidate is ruled out at one of these four primes. Hence the 2-Selmer
group has exactly eight elements. Since \(E(\mathbb Q)[2]\) has order four, the 2-Selmer inequality
gives rank at most one. The point \(P=(-175,4200)\) is non-torsion, so
\[
\operatorname{rank}E(\mathbb Q)=1.
\]
This rank argument is independent of Magma and of any curve database.

## 5. Full Mordell–Weil basis and torsion: SageMath/mwrank certificate

The original model is isomorphic to the reduced minimal model
\[
\widetilde E:\quad y^2=x^3-141217x+20035776
\]
by
\[
(X,Y)\longmapsto (Z,W)=(X+192,Y).
\]
The image of \(P=(-175,4200)\) is \((17,4200)\); the generator returned by
mwrank is its negative \(\widetilde P=(17,-4200)\).

The SageMath 10.10 certificate
**research/scripts/7_25_sage_certificate.sage** was run in the repository's
GitHub Actions job [50130650189](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50130650189),
which completed successfully. It sets **use_database=False**, requests
**gens(proof=True, algorithm="mwrank_lib")**, checks **gens_certain()**, and
records the full mwrank transcript with saturation bound \(-1\). The transcript
states that the points were already saturated and that “the rank and full
Mordell–Weil basis have been determined unconditionally.” Its generator is
\([17:-4200:1]\). Sage documents that gens returns generators modulo
torsion, that proof mode certifies them, and that its implementation uses the
mwrank C++ library; see the
[Sage elliptic-curve gens and mwrank documentation](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_rational_field.html).

The torsion subgroup is also independently determined. Good reduction gives
\[
\#E(\mathbb F_3)=4,\quad
\#E(\mathbb F_{11})=16,\quad
\#E(\mathbb F_{13})=16,\quad
\#E(\mathbb F_{17})=24.
\]
For the 2-primary subgroup, reduction at \(3\) bounds its order by four.
For the 3-primary subgroup use reduction at \(11\); for any other odd
prime-primary subgroup use reduction at \(3\). Thus the full rational
torsion has order at most four. The four points
\[
E(\mathbb Q)[2]=\{O,(0,0),(49,0),(-625,0)\}
\]
show equality. Combining this with the certified mwrank basis gives
\[
\boxed{E(\mathbb Q)=\mathbb ZP\oplus(\mathbb Z/2\mathbb Z)^2,\qquad
P=(-175,4200).} \tag{5.1}
\]

## 6. Height bound and finite index range

For a rational number \(z=a/b\) in lowest terms, set
\(h(z)=\log\max(|a|,b)\). For the minimal model \(\widetilde E\), SageMath's
Silverman bound is
\[
|h(x(Q))-\widehat h(Q)|\le B,\qquad
B=13.372366912947014\ldots<13.373
\]
for every \(Q\in\widetilde E(\mathbb Q)\). This is the absolute height
difference bound (not the one-sided CPS bound); its definition is documented
in the [Sage height-bound reference](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_rational_field.html).

Exact rational group-law arithmetic on \(\widetilde E\) shows that
\[
\max\bigl(|\operatorname{num}x(256\widetilde P)|,
          \operatorname{den}x(256\widetilde P)\bigr)
\]
has \(45\,729\) decimal digits. Thus
\[
h(x(256\widetilde P))>45\,728\log 10
>45\,728(2.302).
\]
The inequality \(\log 10>2.302\) is proved with an exact rational Taylor
upper bound for \(e^{2.302}\). Since
\(\widehat h(256\widetilde P)=65\,536\widehat h(\widetilde P)\), the absolute
Silverman bound \(B<13.373\) yields
\[
\widehat h(P)>
\frac{45\,728(2.302)-13.373}{65\,536}
>1.606. \tag{6.1}
\]
The last inequality is checked with rational arithmetic.

In minimal-model coordinates \(Z=x_{\widetilde E}(Q)\), the relation (3.2)
becomes
\[
Z(S)=F(Z(R)),\qquad
F(Z)=\frac{17Z-67489}{Z-367}. \tag{6.2}
\]
The integer matrix
\[
A=\begin{pmatrix}17&-67489\\1&-367\end{pmatrix}
\]
and its adjugate have maximum absolute row sums \(67506\) and \(67856\),
respectively. For a primitive integer column \(v\), write \(Av=g w\) with
\(w\) primitive. Then \(g\mid\det A\), since \(v\) extends to a unimodular
integer basis. The bounds for \(A\) and \(\operatorname{adj}(A)\) give
\[
h([Av])\le h([v])+\log 67506,\qquad
h([v])\le h([Av])+\log 67856.
\]
Thus the standard projective-height estimate gives
\[
|h(F(z))-h(z)|\le\log(67856)<11.126. \tag{6.3}
\]
The final logarithmic inequality is certified by an exact rational Taylor
lower bound for \(e^{11.126}\).

Write \(R=n\widetilde P+T_1\) and \(S=m\widetilde P+T_2\), with
\(T_i\in\widetilde E(\mathbb Q)[2]\). By (5.1),
\[
|\widehat h(R)-\widehat h(S)|
=|n^2-m^2|\widehat h(P).
\]
Using (6.3) and the absolute height bound on both points,
\[
|n^2-m^2|\widehat h(P)
<11.126+2(13.373)=37.872.
\]
Together with (6.1), this gives
\[
|n^2-m^2|<\frac{37.872}{1.606}<24.
\]
The left side is an integer, so it is at most \(23\). If
\(|n|\ne|m|\) and \(k=\max(|n|,|m|)\), then
\[
|n^2-m^2|\ge k^2-(k-1)^2=2k-1,
\]
hence
\[
|n|\ne|m|\quad\Longrightarrow\quad |n|,|m|\le12. \tag{6.4}
\]

## 7. Equal-absolute-index case

If \(|n|=|m|\), then \(R,S\) differ, up to sign, by a rational 2-torsion
point. Translation by the four points in (5.1) gives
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
for the other two translations. The first equation has no rational root.
The latter discriminants are
\[
175^2\cdot337,\qquad4\cdot175^2\cdot337,
\]
not rational squares. Thus \(|n|=|m|\) is impossible.

## 8. Exact finite search

By (6.4) and §7, it remains to check
\[
-12\le n,m\le12,\qquad |n|\ne|m|,
\]
and the 16 ordered pairs of rational 2-torsion translations. There are
\[
(25^2-49)\cdot16=9\,216
\]
configurations.

The standard-library script
**research/scripts/7_25_no_magma_exact_audit.py** performs all group operations
and all comparisons using fractions.Fraction. In minimal-model coordinates
the real branch is \(Z(R)>4528/9\), and the exact comparison is
\[
x(S)\stackrel{?}{=}\frac{17Z(R)-67489}{Z(R)-367}.
\]
The script checks all 9,216 configurations, performs 1,820 comparisons after
the real-arc and finite-point filters, and finds zero matches. It also checks
the 45,729-digit height calculation, the two rational exponential estimates,
and the strict index bound. The full run is the successful
[GitHub Actions certificate](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50130650189).

## 9. Conclusion

Every rational cuboid configuration with edge/body-diagonal ratio \(7/25\)
would give linked points \(R,S\) satisfying (3.1)–(3.2). Sections 4–8 prove
that no such pair exists. Therefore
\[
\boxed{\text{The fixed ratio }7/25\text{ is impossible.}}
\]

This proof uses no Magma. Its global arithmetic inputs are certified by
SageMath 10.10's mwrank library with database lookup disabled; the 2-Selmer
rank bound, local covering sieve, height arithmetic, and finite search are
independently recorded in the accompanying exact scripts. The earlier
Magma-based transcript is retained only as historical material and is not
used in this proof.

This is a fixed-ratio exclusion only. It does not solve the unrestricted
perfect-cuboid problem.
