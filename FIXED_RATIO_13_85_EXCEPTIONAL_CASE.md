# Fixed ratio 13/85: exceptional-case reduction and corrected factor gcds

**Status: exact reduction and necessary local conditions; no impossibility proof.**

This note concerns the numerator-13 exceptional ratio \(13/85\), not the separate \(5/13\) fixed-ratio problem and not the \(11/61\) case.

## 1. Canonical primitive system

The opposite-face square gap gives
\[
(n-m)(n+m)=13^2.
\]
The only nondegenerate positive factor pair is \((n-m,n+m)=(1,169)\), hence \((n,m)=(85,84)\). Thus \(85\) is the unique exceptional denominator. The remaining question is whether the ratio \(13/85\) itself is realizable.

The primitive reduction to be studied is
\[
a^2+b^2=H^2,\quad
M^2=85^2a^2+13^2b^2,\quad
N^2=13^2a^2+85^2b^2,
\tag{1}
\]
where \(a,b,H,M,N\) are positive integers and \(\gcd(a,b)=1\). Since the Pythagorean triple is primitive, \(H\) is odd and every prime divisor of \(H\) is \(1\bmod4\). In particular,
\[
\gcd(H,2\cdot3\cdot7)=1,\qquad \gcd(H,42)=1.
\tag{2}
\]

## 2. Factor-gcd decomposition: a stronger bound

Set
\[
X_\pm=\frac{85H\pm M}{2},\qquad
Y_\pm=\frac{85H\pm N}{2}.
\]
These are positive integers, and direct expansion of (1) gives
\[
X_-X_+=(42b)^2,\quad X_-+X_+=85H,
\tag{3}
\]
\[
Y_-Y_+=(42a)^2,\quad Y_-+Y_+=85H.
\tag{4}
\]

Let \(g=\gcd(X_-,X_+)\). Then \(g^2\mid(42b)^2\), so \(g\mid42b\); also \(g\mid85H\). By (2) and \(\gcd(a,b)=1\),
\[
g\mid\gcd(42b,85H)=\gcd(b,85).
\]
Likewise, for \(h=\gcd(Y_-,Y_+)\),
\[
h\mid\gcd(42a,85H)=\gcd(a,85).
\]
In fact the divisibilities are equalities. If \(p\in\{5,17\}\) divides \(b\), then \(p\mid X_-X_+\) and \(p\mid X_-+X_+=85H\); hence \(p\) divides both factors and so divides \(g\). Since 85 is squarefree, this and the preceding divisibility give
\[
\boxed{g=\gcd(b,85),\qquad h=\gcd(a,85),\qquad gh=\gcd(ab,85).}
\tag{5}
\]
In particular \(gh\mid85\), and \(g,h\) cannot share either prime.

This sharpens the preliminary, weaker support claim \(\{3,5,7,17\}\): the factors \(3\) and \(7\) do **not** occur in either gcd. The key point is to use both \(g^2\mid(42b)^2\) and \(g\mid85H\), together with \(\gcd(H,42)=1\).

Since the quotients \(X_-/g\) and \(X_+/g\) are coprime and their product is a square, there are coprime positive integers \(u,v\) with
\[
X_-=gu^2,\quad X_+=gv^2,\quad guv=42b,
\quad g(u^2+v^2)=85H.
\tag{6}
\]
Similarly there are coprime positive integers \(r,s\) with
\[
Y_-=hr^2,\quad Y_+=hs^2,\quad hrs=42a,
\quad h(r^2+s^2)=85H.
\tag{7}
\]
Because \(85H\) is odd and \(g,h\) are odd, \(u,v\) and \(r,s\) have opposite parity.

The entire factor-gcd reduction is therefore
\[
\boxed{
\begin{aligned}
g(u^2+v^2)&=h(r^2+s^2)=85H,\\
guv&=42b,\qquad hrs=42a,\\
\gcd(u,v)&=\gcd(r,s)=1,\quad
u\not\equiv v\pmod2,\quad r\not\equiv s\pmod2,\\
g&\mid\gcd(b,85),\quad h\mid\gcd(a,85),\quad gh\mid85.
\end{aligned}}
\tag{8}
\]

There are only nine possible ordered gcd pairs:
\[
(g,h)\in\{(1,1),(1,5),(1,17),(1,85),(5,1),(17,1),(85,1),(5,17),(17,5)\}.
\tag{9}
\]

The 5- and 17-adic orientations are exact. For either \(q\in\{5,17\}\):
- If \(q\mid b\), then \(q\mid g\), \(q\nmid h\), and \(q\nmid H\). Equations (6)–(7) force
  \[
  v_q(uv)=v_q(b)-1,\quad q\nmid(u^2+v^2),\quad
  v_q(r^2+s^2)=1,\quad q\nmid rs.
  \]
- If \(q\mid a\), the symmetric conclusion is
  \[
  v_q(rs)=v_q(a)-1,\quad q\nmid(r^2+s^2),\quad
  v_q(u^2+v^2)=1,\quad q\nmid uv.
  \]

For example, in the first case \(v_q(g)=1\), while \(v_q(85H)=1\), so (6) gives \(q\nmid u^2+v^2\); (7) gives \(v_q(r^2+s^2)=1\). These conditions are compatible with \(q\equiv1\pmod4\), so they do not yet eliminate a gcd case.

## 3. Local residue obstruction

For \(p\in\{3,11,19,23\}\), suppose \(p\nmid ab\) and put \(t=(a/b)^2\bmod p\). Then \(t\) is a nonzero square and (1) forces all three residues
\[
1+t,\qquad 7225t+169,\qquad169t+7225
\tag{10}
\]
to be quadratic residues (zero allowed). An exhaustive check of the nonzero square classes modulo each of these four primes finds no such \(t\). Hence
\[
\boxed{3\cdot11\cdot19\cdot23\mid ab.}
\tag{11}
\]
Because \(\gcd(a,b)=1\), each of these primes divides exactly one of \(a,b\).

For \(p=11,19,23\), the prime is coprime to \(42\cdot85\). If \(p\mid b\), (6) implies \(p\mid uv\), and coprimality of \(u,v\) puts the full \(p\)-power in exactly one of them. If \(p\mid a\), the analogous statement holds for exactly one of \(r,s\). For \(p=3\), the fixed factor \(42\) contributes one additional factor of \(3\): e.g. if \(3\mid b\), then \(v_3(uv)=1+v_3(b)\), since \(3\nmid g\).

The residue calculation is independently checked by scripts/fixed_ratio_13_85_local_sieve.py.

## 4. A second Pythagorean parametrization

Put
\[
\alpha=\frac{uv}{u^2+v^2},\qquad
\beta=\frac{rs}{r^2+s^2}.
\]
Equations (6)–(8) give
\[
\frac bH=\frac{85}{42}\alpha,\qquad
\frac aH=\frac{85}{42}\beta.
\]
Using \(a^2+b^2=H^2\),
\[
\boxed{\alpha^2+\beta^2=(42/85)^2.}
\tag{12}
\]
Equivalently, \((2\alpha,2\beta,84/85)\) is a rational Pythagorean triple. Independently,
\[
\left(\frac{u^2-v^2}{u^2+v^2}\right)^2+(2\alpha)^2=1,
\]
and the analogous identity holds for \(r,s,\beta\).

This is a potentially useful second-level parametrization, but by itself it is not a contradiction: rational points on the circle in (12) exist.

## 5. The second Pythagorean constraint gives a genus-five cover of a positive-rank elliptic curve

Write
\[
X=2\alpha,\qquad Y=2\beta.
\]
Then \(X^2+Y^2=(84/85)^2\), while the two coprime-square parametrizations give rational \(A,B\) with
\[
A^2+X^2=1,\qquad B^2+Y^2=1.
\]
Parametrize the first circle by \(t\in\mathbb Q\):
\[
X=\frac{84}{85}\frac{1-t^2}{1+t^2},\qquad
Y=\frac{84}{85}\frac{2t}{1+t^2}.
\]
For the positive solution range one may take \(0<t<1\). Put \(x=t^2\), \(Z=85A(1+x)\), \(W=85B(1+x)\). The remaining square conditions become
\[
Z^2=169x^2+28562x+169,\qquad
W^2=7225x^2-13774x+7225,\qquad x=t^2.
\tag{13}
\]
Equivalently, the required rational parameter \(t\) lies on the explicit genus-five curve
\[
C:\quad
Z^2=169t^4+28562t^2+169,\qquad
W^2=7225t^4-13774t^2+7225,
\tag{14}
\]
with \(0<t<1\). This is a \((\mathbb Z/2\mathbb Z)^2\)-cover of the \(t\)-line, branched at the eight distinct roots of the two quartics, hence has genus five.

The first two equations of (13), before imposing \(x=t^2\), define a smooth genus-one intersection of quadrics in \(\mathbb P^3\); smoothness follows from the four distinct roots of the determinant of the quadric pencil. With homogeneous coordinates \([x:q:Z:W]\), the quadrics are
\[
Z^2=169x^2+28562xq+169q^2,\quad
W^2=7225x^2-13774xq+7225q^2.
\]
For their symmetric matrices \(Q_1,Q_2\), direct determinant calculation gives
\[
\det(Q_1+\lambda Q_2)
=28224\,\lambda(\lambda-1)(169\lambda+7225).
\]
Since \(28224=168^2\), the Jacobian is
\[
E:\quad y^2=x(x-169)(x+7225).
\tag{15}
\]
The genus-one intersection has a rational point \([0:1:13:85]\), so it is isomorphic to its Jacobian after choosing that point.

The Jacobian is **not** rank zero: it contains
\[
P=(1105,92820),
\]
which lies on (15). Modulo 31 the curve has good reduction and \(P\) reduces to \((20,6)\), of order 20. Mazur's theorem bounds the order of rational torsion on an elliptic curve over \(\mathbb Q\) by 16, and reduction at 31 is injective on this torsion. Thus \(P\) is non-torsion and \(\operatorname{rank}E(\mathbb Q)\ge1\).

The original problem is not merely the rational-point problem on this elliptic curve: it also requires the \(x\)-coordinate in (13) to be a rational square. Adjoining \(t=\sqrt{x}\) gives a double cover of the genus-one curve. The function \(x\) has four simple zeros above \(x=0\) and four simple poles above \(q=0\), so this cover is branched at eight points and has genus five by Riemann–Hurwitz. This identifies a concrete higher-genus obstruction, but does not classify its rational points.

## 6. The genus-five equations factor, and the parameter is the Pythagorean half-angle

The quartics in (14) factor over \(\mathbb Q\) as
\[
\begin{aligned}
169t^4+28562t^2+169
  &=(t^2+169)(169t^2+1),\\
7225t^4-13774t^2+7225
  &=(85t^2-168t+85)(85t^2+168t+85).
\end{aligned}
\tag{16}
\]
Both factorizations are positive definite over \(\mathbb R\); the second pair has discriminant \(-676\).

More importantly, \(t\) is not an auxiliary free parameter. From (12) and the parametrization
\[
2\alpha=\frac{84}{85}\frac{1-t^2}{1+t^2},\qquad
2\beta=\frac{84}{85}\frac{2t}{1+t^2},
\]
together with \(b/H=(85/42)\alpha\) and \(a/H=(85/42)\beta\), one gets
\[
\frac aH=\frac{2t}{1+t^2},\qquad
\frac bH=\frac{1-t^2}{1+t^2},\qquad
\boxed{t=\frac{a}{H+b}}.
\tag{17}
\]
Thus \(0<t<1\). Writing the primitive Pythagorean triple as
\[
a=2mn,\quad b=m^2-n^2,\quad H=m^2+n^2,
\quad m>n>0,\quad\gcd(m,n)=1,\quad m\not\equiv n\pmod2,
\]
gives \(t=n/m\).

For each \(p\in\{3,11,19,23\}\), direct enumeration of \(\mathbb P^1(\mathbb F_p)\) in (14) shows that simultaneous quadratic-residue values of the two quartics occur only at
\[
t\in\{0,1,-1,\infty\}.
\tag{18}
\]
The values at these four classes are indeed squares: the two quartics take values \(169,7225\) at \(0,\infty\), and \(170^2,26^2\) at \(\pm1\). Consequently each such prime divides exactly one of
\[
m,\quad n,\quad m-n,\quad m+n,
\]
and hence
\[
\boxed{3\cdot11\cdot19\cdot23\mid mn(m-n)(m+n).}
\tag{19}
\]
This is the Pythagorean-parameter form of (11), since \(a=2mn\) and \(b=(m-n)(m+n)\). It makes the four prime allocations explicit but does not by itself rule them out.

The reciprocal symmetry \(t\mapsto1/t\) and sign symmetry \(t\mapsto-t\) of both quartics in (16) are additional automorphisms of the genus-five model. They identify useful quotient maps, but the positive interval \(0<t<1\) is still the part relevant to the cuboid problem.

## 7. Two elliptic maps from the genus-five curve give an explicit correspondence on one elliptic curve

The two quartic projections of (14) are themselves elliptic curves:
\[
E_f:\ z^2=169t^4+28562t^2+169,\qquad
E_g:\ w^2=7225t^4-13774t^2+7225.
\]
They are \(\mathbb Q\)-isomorphic. Explicitly, the first maps to
\[
E:\quad y^2=(x+28562)(x-338)(x+338)
\tag{20}
\]
by
\[
X_f=\frac{z+13}{t^2},\qquad
x_f=26X_f,\qquad
y_f=26t(X_f^2-169),
\]
with inverse \(t=26(x_f+28562)/y_f\). The second maps to the same model by
\[
X_g=\frac{w+85}{t^2},\qquad
x_g=170X_g-14112,\qquad
y_g=170t(X_g^2-7225),
\]
with inverse \(t=170(x_g+338)/y_g\). These identities follow by direct substitution in the quartics; the shift \(x_g=170X_g-14112\) is essential.

Thus a rational point \((t,z,w)\) on (14) determines two rational points
\(P=(x_P,y_P)\), \(Q=(x_Q,y_Q)\) on the *same* elliptic curve (20), satisfying
\[
\boxed{13(x_P+28562)y_Q=85(x_Q+338)y_P.}
\tag{21}
\]
Conversely, a rational pair on (20) satisfying (21), with the inverse parameters equal and lying in the required positive interval, gives a rational point on (14). This reframes the genus-five rational-point problem as an explicit equal-value correspondence on one elliptic curve. It is a concrete target for a Mordell–Weil sieve, but no finite-point classification has yet been proved.

The common elliptic curve (20) has positive rank. For example, the point
\[
P=(75478,24345360)
\]
comes from \(t=1/9\), \(z=1850/81\) on \(E_f\). Its reductions have
\[
\#E(\mathbb F_{11})=16,\quad
\#E(\mathbb F_{19})=24,\quad
\#E(\mathbb F_{31})=40,
\]
while \(P\bmod31=(24,6)\) has exact order 10. Mazur's bound \(\#E(\mathbb Q)_{\rm tors}\le16\) excludes 19- and 31-primary torsion. Reduction at 19 and 31 is therefore injective on rational torsion, whose order divides \(\gcd(24,40)=8\). In particular reduction at 31 is injective, and the order-10 reduction proves that \(P\) is non-torsion. Hence \(\operatorname{rank}E(\mathbb Q)\ge1\). The finite-field arithmetic is checked by [the point audit](scripts/fixed_ratio_13_85_elliptic_point_audit.py).

## 8. A full elliptic decomposition of the genus-five Jacobian

Let
\[
D:\quad V^2=f(t)g(t),
\]
where \(f,g\) are the two quartics in (14). The involution
\((Z,W)\mapsto(-Z,-W)\) gives a degree-two map \(C\to D\). The two other nontrivial sign involutions on \(C\) have elliptic quotients \(E_f\) and \(E_g\) from §7. The standard \(V_4\) quotient decomposition therefore gives
\[
J(C)\ \sim_{\mathbb Q}\ E_f\times E_g\times J(D).
\tag{22}
\]

The genus-three curve \(D\) has a further Klein-four action generated by
\[
t\mapsto-t,\qquad t\mapsto1/t,\qquad V\mapsto V/t^4
\]
(with the reciprocal lift on \(V\)). Its three nontrivial involution quotients are genus one:
\[
\begin{aligned}
D_\sigma:\quad
Y^2&=(169x^2+28562x+169)(7225x^2-13774x+7225),
&x&=t^2,\\
D_\tau:\quad
Y^2&=(169u^2+28224)(7225u^2-28224),
&u&=t+1/t,\\
D_{\sigma\tau}:\quad
Y^2&=(169u^2+28900)(7225u^2+676),
&u&=t-1/t.
\end{aligned}
\tag{23}
\]
For the reciprocal quotients the invariant ordinate is \(V/t^2\). The full Klein-four quotient is genus zero. Applying the same quotient decomposition to \(D\) yields
\[
\boxed{
J(C)\ \sim_{\mathbb Q}\
E_f\times E_g\times J(D_\sigma)\times J(D_\tau)\times J(D_{\sigma\tau}).
}
\tag{24}
\]
All five factors in (24) are elliptic curves. In particular, the genus-five Jacobian is completely split up to \(\mathbb Q\)-isogeny. The PARI/GP audit script computes rank bounds and torsion for these factors; until its output is independently checked, no total Jacobian rank or Chabauty conclusion is asserted.

Since \(E_f\cong E_g\), the Mordell–Weil rank is
\[
\operatorname{rank}J(C)(\mathbb Q)
=2\operatorname{rank}E_f(\mathbb Q)
+\operatorname{rank}J(D_\sigma)(\mathbb Q)
+\operatorname{rank}J(D_\tau)(\mathbb Q)
+\operatorname{rank}J(D_{\sigma\tau})(\mathbb Q).
\tag{25}
\]
The extra model \(E_0:y^2=x(x-169)(x+7225)\) in the PARI script is a cross-check: it is 2-isogenous to \(J(D_\sigma)\), via the degree-two quotient from the intersection-of-quadrics model.

The first PARI/GP rank audit completed successfully in [GitHub Actions run 50532644480](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50532644480). It returned:
[
egin{array}{c|c|c}
	ext{curve}&	ext{conductor}&	ext{rank bounds}\
E_fcong E_g&371280&[1,1]\
E_0&130725920&[2,2]\
J(D_\sigma)&130725920&[2,2]\
J(D_\tau)&130725920&[2,2]\
J(D_{\sigma\tau})&1372622160&[0,2].
end{array}
]
The (E_0) line is only a cross-check of (J(D_\sigma)), not an additional factor. Thus (25) gives the unconditional lower bound
[
\boxed{\operatorname{rank}J(C)(\mathbb Q)\ge 1+1+2+2=6.}
]
Consequently ordinary Chabauty on the genus-five curve is **not** available from this decomposition. The last factor still has rank interval ([0,2]) at effort 10. The covering/elliptic-Chabauty method in §10 is now the more promising route, because it works with auxiliary genus-one twists over a quadratic field rather than requiring \(\operatorname{rank}J(C)<5\).

## 9. Explicit canonical model in \(\mathbb P^4\)

The five holomorphic differentials on \(C\) can be taken as
\[
\frac{dt}{z},\quad \frac{dt}{w},\quad
\frac{dt}{zw},\quad \frac{t\,dt}{zw},\quad
\frac{t^2dt}{zw}.
\]
They are the pullbacks of the differentials on the two elliptic quotients and the genus-three quotient \(D\), and are linearly independent by their sign characters. Multiplying the corresponding projective coordinates by \(zw/dt\), the canonical map is
\[
(t,z,w)\longmapsto [U:V:S:T:R]=[w:z:1:t:t^2].
\]
Its image is the complete intersection of the three quadrics
\[
\boxed{
\begin{aligned}
T^2&=SR,\\
U^2&=7225R^2-13774RS+7225S^2,\\
V^2&=169R^2+28562RS+169S^2.
\end{aligned}}
\tag{26}
\]
The affine chart \(S=1\) recovers \(t=T\), \(w=U\), and \(z=V\); the four points at \(t=\infty\) are separated by the signs \(U=\pm85R\), \(V=\pm13R\). At a simple zero of \(z\) or \(w\), that coordinate supplies the local parameter, so the canonical map is an embedding. The complete intersection has degree \(8=2g-2\) and genus \(5\), confirming that (26) is the canonical model of \(C\).

This gives a direct projective input for a general-curve Chabauty computation, once the rank of \(J(C)\) from (25) is certified below five. No Chabauty rational-point computation has yet been run.

## 10. The curve is a diagonal genus-five curve; the González-Jiménez covering method applies

Set
\[
X_0=S+R,\quad X_1=S-R,\quad X_2=2T,\quad X_3=U,\quad X_4=V
\]
in the canonical model (26). The three quadrics become the diagonal system
\[
\boxed{
\begin{aligned}
X_0^2-X_1^2&=X_2^2,\\
169X_0^2+7056X_1^2&=X_3^2,\\
7225X_0^2-7056X_1^2&=X_4^2.
\end{aligned}}
\tag{27}
\]
Thus this is exactly a diagonal genus-five curve of the form studied by González-Jiménez, *Covering Techniques and Rational Points on Some Genus 5 Curves*, Contemp. Math. 649 (2015), §2. The method uses degree-two isogeny coverings of the two quartic elliptic quotients, a finite collection of twists determined by their Selmer groups, and elliptic-curve Chabauty over a quadratic field.

For (27), the coefficient matrix is
\[
(a,b;c,d;e,f)=(1,-1;169,7056;7225,-7056).
\]
For the row pair defining the second and third quadrics, the three possible factorization fields of the first quartic are
\[
\mathbb Q(\sqrt{-cd})=\mathbb Q(i),\quad
\mathbb Q(\sqrt{-c(ad-bc)})=\mathbb Q(i),\quad
\mathbb Q(\sqrt{d(ad-bc)})=\mathbb Q,
\]
since \(ad-bc=7225=85^2\). For the row pair defining the first and third quadrics, the corresponding fields for the second quartic are
\[
\mathbb Q(\sqrt{-ef})=\mathbb Q,\quad
\mathbb Q(\sqrt{-e(af-be)})=\mathbb Q(i),\quad
\mathbb Q(\sqrt{f(af-be)})=\mathbb Q(i),
\]
since \(af-be=169=13^2\). Hence there are choices with common field \(L=\mathbb Q(i)\), as well as the rational-factorization choice \(L=\mathbb Q\).

In the half-angle model the two quartics and their rational quadratic factorizations are
\[
\begin{aligned}
f(t)&=(t^2+169)(169t^2+1),\\
g(t)&=(85t^2+168t+85)(85t^2-168t+85).
\end{aligned}
\tag{28}
\]

These half-angle quartics describe the original curve directly; they are **not** the (p_3,p_4) parametrization quartics used in the covering method below. Those depend on the selected rational base points on the two genus-one intersections and are computed separately in (29).
For the rational factorization choice \(j_3=3,j_4=1\), take the rational base points
\[
P_{03}=[1:0:1:13],\qquad P_{04}=[1:0:1:85]
\]
on the corresponding genus-one intersections. Substitution in the quartic parametrization formula (A.2) of the cited paper gives
\[
\begin{aligned}
p_3(t)&=t^4+4826978t^2+13^8
=(t^2+169)(t^2+13^6),\\
p_4(t)&=t^4-99517150t^2+85^8\\
&=(t^2+14280t+85^4)(t^2-14280t+85^4).
\end{aligned}
\tag{29}
\]
Both factor pairs are defined over \(\mathbb Q\), so the covering field is \(L=\mathbb Q\). Write the factors as \(p_{3+},p_{3-},p_{4+},p_{4-}\) in the displayed order.

The twists have the form
\[
\delta_3Y_{3+}^2=p_{3+}(t),\quad
\delta_3Y_{3-}^2=p_{3-}(t),\qquad
\delta_4Y_{4+}^2=p_{4+}(t),\quad
\delta_4Y_{4-}^2=p_{4-}(t).
\]
All four quadratic factors are positive definite over \(\mathbb R\), so \(\delta_i>0\). The primes that can support a squareclass \(\delta_i\) are contained in
\[
\{2,3,5,7,13,17\},
\]
the primes in the discriminants and pairwise resultants of the factors. More explicitly, for the \(p_3\) pair the discriminants are
\(-2^2 13^2\) and \(-2^2 13^6\), while the resultant is
\(2^8 3^2 5^2 7^2 13^4 17^2\). For the \(p_4\) pair both discriminants are
\(-2^2 5^2 13^2 17^2\), and the resultant is
\(2^8 3^2 5^6 7^2 17^6\). Thus the union of these prime supports is exactly
\(\{2,3,5,7,13,17\}\), not merely a guessed cutoff. The covering audit derives and asserts this set from the quadratic discriminants and resultants. The projective local sieve checks every positive squarefree divisor of \(2\cdot3\cdot5\cdot7\cdot13\cdot17\), testing both projective patches modulo \(p^k\) for \(k\le4\). Every other supported squareclass has an explicit local obstruction. For each of the four survivors, the audit also exhibits a parameter giving two \(p\)-adic squares at every bad prime. At primes outside this set the covering has good reduction, and the Hasse bound gives a point over the residue field. Thus the two Selmer sets are exactly
\[
\boxed{\mathcal S_3=\mathcal S_4=\{1,10,17,170\}.}
\tag{30}
\]
The trivial-point quotient in the covering construction does not change the product set, so
\[
\boxed{\mathfrak G=\{1,10,17,170\}.}
\]
The full local witness certificate is in [the projective covering-Selmer audit](scripts/fixed_ratio_13_85_covering_selmer_audit.py).

The four auxiliary curves are
\[
H_{s_3,s_4}^{\delta}:\quad
\delta Y^2=p_{3s_3}(t)p_{4s_4}(t).
\tag{31}
\]
The change \(t\mapsto-t\) interchanges \(p_{4+}\) and \(p_{4-}\), so there are only two base isomorphism classes:
\[
H_1:\ Y^2=(t^2+169)(t^2+14280t+85^4),
\]
\[
H_2:\ Y^2=(t^2+13^6)(t^2+14280t+85^4).
\]
Their binary-quartic Jacobians have short Weierstrass models
\[
\begin{aligned}
E_{H_1}:&\ y^2=x^3-73572985002666672x
+7681108547667309709470336,\\
E_{H_2}:&\ y^2=x^3-89717006217646512x
+9361490125634515887359616.
\end{aligned}
\tag{32}
\]
The PARI/GP audit computes the ranks and torsion of the eight twists \(E_{H_1}^{\delta},E_{H_2}^{\delta}\) for \(\delta\in\{1,10,17,170\}\). Because \(L=\mathbb Q\), the covering method requires rank zero for every twist actually retained by the Selmer computation. If that fails, the \(L=\mathbb Q(i)\) factorizations must be tested instead, for which the rank threshold is below two.

The PARI/GP computation in [Actions run 50533963189](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50533963189) gives the following unconditional rank bounds:
\[
\begin{array}{c|rrrr}
&\delta=1&10&17&170\\ \hline
E_{H_1}^{\delta}&[2,2]&[0,0]&[2,2]&[2,2]\\
E_{H_2}^{\delta}&[2,2]&[2,2]&[0,2]&[0,0]
\end{array}
\]
Since all four classes occur in \(\mathfrak G\), the rational-factorization choice \(L=\mathbb Q\) **fails** the rank-zero requirement. This is not a failure of the overall covering method: the alternative common field \(L=\mathbb Q(i)\) is now being tested.

For the first \(L=\mathbb Q(i)\) pairing choice \(j_3=1,j_4=2\), the two auxiliary Jacobians descend to rational elliptic curves \(E_A,E_B\). For a rational twist \(d\), the rank over \(\mathbb Q(i)\) is
\[
r(E^d/\mathbb Q(i))=r(E^d/\mathbb Q)+r(E^{-d}/\mathbb Q).
\]
The PARI audit in [Actions run 50534208321](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50534208321) gives the rank sums:
\[
\begin{array}{c|rrrr}
&d=1&10&17&170\\ \hline
E_A&4&2&2&2\\
E_B&[7,9]&3&1&1
\end{array}
\]
(The interval for \(E_B,d=1\) comes from a \([1,3]\) bound on one rational twist; it is already enough to rule out the required \(<2\).) Hence this first \(L=\mathbb Q(i)\) pairing also fails: neither auxiliary curve has rank below two for all four required twists. The second pairing \((j_3=2,j_4=2)\) has a [Magma audit script](scripts/fixed_ratio_13_85_qi_magma.m) for the actual \(\mathbb Q(i)\)-Selmer group. However, the PARI rank audit already rules out this pairing: the two auxiliary Jacobians descend to rational curves \(E_C,E_D\), and for rational \(d\) the \(\mathbb Q(i)\)-rank is the sum of the \(d\) and \(-d\) ranks over \(\mathbb Q\). [Actions run 50534473145](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50534473145) gives
\[
\begin{array}{c|rrrr}
&d=1&10&17&170\\ \hline
E_C&6&1&2&1\\
E_D&[4,6]&1&2&3
\end{array}
\]
In particular the trivial twist \(d=1\), which is necessarily present, already has rank at least four for both auxiliary curves. Thus this \(j_3=j_4=2\) pairing also fails the required rank-\(<2\) condition. The Magma script remains useful as an independent Selmer audit, but it cannot change this rank obstruction.

The third common-field choice `j_3=3,j_4=2` has now also been audited. Here
\[
p_{3+}=t^2+169,\quad p_{3-}=t^2+13^6,\quad
p_{4\pm}=t^2\mp2210it-85^4.
\]
The two distinct auxiliary Jacobians descend to \(\mathbb Q\), with models
\[
\begin{aligned}
E_{H_3}:&\ y^2=x^3-73569173939436672x-7681854569464036473329664,\\
E_{H_4}:&\ y^2=x^3+19130770694383488x-28402913005235712391440384.
\end{aligned}
\]
For rational twist classes, the \(\mathbb Q(i)\)-rank is the sum of the ranks of the \(d\) and \(-d\) twists over \(\mathbb Q\). The [PARI rank audit](scripts/fixed_ratio_13_85_qi_j32_ranks.gp), completed successfully in [Actions run 50535421030](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50535421030), gives:
\[
\begin{array}{c|rrrr}
&d=1&10&17&170\\ \hline
E_{H_3}&[4,6]&[3,5]&[2,2]&[3,3]\\
E_{H_4}&[2,6]&[1,1]&[2,2]&[3,5]
\end{array}
\]
The necessary rank-\(<2\) condition already fails at the trivial twist \(d=1\) for both curves. Therefore this third \(\mathbb Q(i)\) pairing is obstructed as well. The [Magma Selmer/rank audit](scripts/fixed_ratio_13_85_qi_magma_j3_3_j4_2.m) remains an independent check of the full number-field Selmer product, but cannot remove this unconditional rank obstruction.

## 11. Exact status and next bottleneck

What is proved in this note:
- the exceptional denominator is \(85\);
- the primitive simultaneous-square system (1);
- the factor identities (3)–(4);
- the exact gcd equalities (5), the square-pair representation (8), and the nine cases (9);
- the local necessary condition (11);
- the second Pythagorean relation (12);
- the explicit genus-five curve (14), whose quotient by \(t\mapsto-t\) is the positive-rank genus-one curve defined by (13);
- the factorization (16), the exact Pythagorean parameter (17), and the projective local restrictions (18)–(19);
- the two maps to the common elliptic curve (20) and the equal-value correspondence (21);
- the complete elliptic isogeny decomposition (22)–(24) of the genus-five Jacobian;
- the canonical complete-intersection model (26) in \(\mathbb P^4\);
- the diagonal model (27) and the explicit covering/elliptic-Chabauty setup (29)–(32).

What is **not** proved: that any of the nine gcd cases is impossible. The exact Selmer twist set is now known. The tested rational-factorization choice and all three audited common-field \\(\\mathbb Q(i)\\) pairings fail the required auxiliary rank threshold. The covering route is therefore not presently closing the problem; it must not be described as merely awaiting one more routine rank run. The next serious routes are (i) prove that the remaining factorization choices are conjugate/equivalent to the audited pairings, then pursue a different descent; (ii) build an explicit Mordell–Weil sieve on the equal-value correspondence (21), using certified generators and reductions at several good primes; and (iii) combine the four prime allocations in (19) with the exact gcd cases (9), rather than discard those arithmetic restrictions when passing to the genus-five curve. No nonexistence conclusion is claimed.
